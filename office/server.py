"""AI 타워 PC 서버 (Windows·Mac 공통) — 2026-11-20 사용자 요청 "7층 기획을 누르면 시작".

    python office/server.py          → 브라우저에 http://127.0.0.1:39871 이 열린다

- 7층 [기획 시작] → git pull → Claude Code(`claude -p`)가 office/PRODUCE.md 순서로 글 1편 제작
  → 끝나면 pc_uploader로 티스토리 비공개 발행(설정에서 끌 수 있음)
- 화면은 3초마다 office/status.json을 다시 읽어 층 불을 바꾼다.
- 하루 2편 제한, 다른 PC(Windows/Mac)가 제작 중이면 시작하지 않는다(저장소의 office/lock.json).
- 이 PC 밖에서는 접속할 수 없다(127.0.0.1만 연다).
"""
import json
import os
import platform
import shutil
import subprocess
import sys
import threading
import time
import webbrowser

try:   # Windows 검은 창에서 한글·기호가 깨지거나 멈추지 않게
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
except Exception:
    pass
CHILD_ENV = dict(os.environ, PYTHONIOENCODING='utf-8', PYTHONUTF8='1')
# Claude Code는 ANTHROPIC_API_KEY 등이 있으면 Pro 로그인보다 그걸 먼저 쓴다(쓴 만큼 요금·잘못된 키면 즉시 실패).
# 타워는 Pro 구독 로그인으로만 돌린다 → 제작용 환경에서는 빼고 실행.
CLAUDE_ENV = {k: v for k, v in CHILD_ENV.items()
              if k not in ('ANTHROPIC_API_KEY', 'ANTHROPIC_AUTH_TOKEN', 'CLAUDE_CODE_USE_BEDROCK', 'CLAUDE_CODE_USE_VERTEX')}
from datetime import datetime, timedelta, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from blog_automation import office  # noqa: E402

KST = timezone(timedelta(hours=9))
RUNS = ROOT / 'office' / 'runs'
LOCAL = ROOT / 'office' / 'local.json'      # 이 PC 설정(저장소에 안 올라감)
LOCK = ROOT / 'office' / 'lock.json'        # 여러 PC 공통 '제작 중' 표시(저장소에 올라감)
RESULT = ROOT / 'office' / 'result.json'
PACKS = ROOT / 'naver_packs'
NAVER_DONE = ROOT / 'office' / 'naver_done.json'   # 네이버에 올린 글(여러 PC 공통, 저장소에 올라감)
SCHEDULE = ROOT / 'office' / 'schedule.json'
RAW = 'https://raw.githubusercontent.com/leoleo0813/blog-automation/main/'
NAVER_WRITE = 'https://blog.naver.com/GoBlogWrite.naver'   # 로그인된 내 블로그 글쓰기로 이동
PORT = 39871
# 다른 프로그램(예: 부적합 일일보고 시스템)이 흔히 쓰는 8000·8080·8765 등은 피한다. local.json의 "port"로 바꿀 수 있다.
PORTS = [39871, 39881, 41871, 43871, 45871, 49871]
MACHINE = platform.node() or platform.system()
DEFAULTS = {'auto_upload': True, 'daily_limit': 0, 'upload_mode': 'private', 'claude': '', 'model': 'sonnet'}   # model: sonnet(빠르고 사용량 적게) / opus / '' (계정 기본)

job = {'proc': None, 'phase': 'idle', 'started': None, 'log': None, 'topic': ''}
lines = []   # 화면에 보여 줄 최근 진행 글


def cfg():
    c = dict(DEFAULTS)
    if LOCAL.exists():
        c.update(json.loads(LOCAL.read_text(encoding='utf-8')))
    return c


def now():
    return datetime.now(KST)


last_line = {'at': time.time()}


def say(msg):
    last_line['at'] = time.time()
    t = now().strftime('%H:%M:%S')
    lines.append(f'{t} {msg}')
    del lines[:-60]
    if job['log']:
        with open(job['log'], 'a', encoding='utf-8') as f:
            f.write(f'{t} {msg}\n')
    print(f'{t} {msg}', flush=True)


def kill_tree(p):
    """프로그램과 그 하위 프로그램(bash·python 등)을 함께 끈다."""
    try:
        if os.name == 'nt':
            subprocess.run(['taskkill', '/PID', str(p.pid), '/T', '/F'], capture_output=True)
        else:
            os.killpg(os.getpgid(p.pid), 15)
    except Exception:
        try:
            p.terminate()
        except Exception:
            pass


def popen_kw():
    """하위 프로그램을 한 묶음으로 띄워서 멈춤 때 한꺼번에 끌 수 있게."""
    return {'creationflags': subprocess.CREATE_NEW_PROCESS_GROUP} if os.name == 'nt' else {'start_new_session': True}


def git(*a):
    return subprocess.run(['git', '-C', str(ROOT), *a], capture_output=True, text=True, encoding='utf-8', errors='replace')


def claude_bin():
    c = cfg().get('claude') or shutil.which('claude')
    if not c:
        for p in [Path.home() / '.local/bin/claude', Path.home() / '.claude/local/claude',
                  Path(os.environ.get('USERPROFILE', '')) / '.local/bin/claude.exe', Path(os.environ.get('APPDATA', '')) / 'npm/claude.cmd']:
            if p.is_file():
                return str(p)
    return c


def today_count():
    """오늘 만든 편 수 — 시리즈 JSON의 made_at(모든 PC 공통)과 이 PC 기록 중 큰 값."""
    st = office.load()
    d = now().strftime('%Y-%m-%d')
    local = sum(1 for r in st.get('runs', []) if r.get('date') == d and r.get('ok'))
    return max(local, office.counts().get('made_today', 0))


def other_lock():
    git('pull', '--rebase', '--autostash', '-q')
    if not LOCK.exists():
        return None
    lk = json.loads(LOCK.read_text(encoding='utf-8'))
    if not lk or lk.get('machine') == MACHINE:
        return None
    try:
        if now() - datetime.fromisoformat(lk['at']) > timedelta(hours=2):   # 2시간 넘은 표시는 끊긴 것으로 본다
            return None
    except Exception:
        return None
    return lk


def set_lock(on):
    LOCK.write_text(json.dumps({'machine': MACHINE, 'at': now().isoformat(timespec='seconds')} if on else {}, ensure_ascii=False) + '\n',
                    encoding='utf-8')
    git('add', str(LOCK))
    git('commit', '-q', '-m', f'AI 타워: {"제작 시작" if on else "제작 끝"} ({MACHINE})')
    r = git('push', '-q')
    if r.returncode != 0:
        git('pull', '--rebase', '--autostash', '-q')
        r = git('push', '-q')
    return r.returncode == 0


def record_run(ok, note):
    st = office.load()
    st.setdefault('runs', []).insert(0, {'date': now().strftime('%Y-%m-%d'), 'at': now().isoformat(timespec='seconds'),
                                         'machine': MACHINE, 'ok': ok, 'note': note})
    st['runs'] = st['runs'][:40]
    office.save(st)
    office.build()


def stream(proc):
    """claude --output-format stream-json 의 줄을 읽어 사람이 읽을 진행 글로 바꾼다."""
    final = ''
    for raw in proc.stdout:
        raw = raw.strip()
        if not raw:
            continue
        try:
            ev = json.loads(raw)
        except Exception:
            say(raw[:200])
            continue
        if ev.get('type') == 'assistant':
            for c in ev.get('message', {}).get('content', []):
                if c.get('type') == 'text' and c.get('text', '').strip():
                    say('💬 ' + c['text'].strip().replace('\n', ' ')[:220])
                elif c.get('type') == 'tool_use':
                    inp = c.get('input', {})
                    what = inp.get('command') or inp.get('file_path') or inp.get('query') or inp.get('url') or inp.get('pattern') or ''
                    say(f'🔧 {c.get("name")}: {str(what)[:160]}')
        elif ev.get('type') == 'result':
            final = ev.get('result') or ''
            if ev.get('is_error') or ev.get('subtype', 'success') != 'success':
                say(f'⚠ Claude Code 오류: {ev.get("subtype", "")} {final[:300]}')
            say(f'결과: {"성공" if not ev.get("is_error") else "오류"} · {ev.get("num_turns", "?")}단계 · {round((ev.get("duration_ms") or 0) / 60000, 1)}분')
    return final


def save_local(**kw):
    c = {}
    if LOCAL.exists():
        c = json.loads(LOCAL.read_text(encoding='utf-8'))
    c.update(kw)
    LOCAL.write_text(json.dumps(c, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


def run_upload():
    job['phase'] = 'upload'
    mode = 'schedule' if cfg().get('upload_mode') == 'schedule' else 'private'
    office_set('uploader', 'working', '티스토리 예약 발행 중(다음 빈 시간)' if mode == 'schedule' else '티스토리 비공개 발행 중')
    at = cfg().get('schedule_at') if mode == 'schedule' else ''
    extra = ['--at', at] if at else []
    try:   # 시리즈 JSON에 새 글이 잘못 들어가 있으면(slug 빠짐 등) 업로더가 못 찾으므로 먼저 바로잡는다
        r = subprocess.run([sys.executable, '-m', 'blog_automation.series_fix'], cwd=str(ROOT), capture_output=True,
                           text=True, encoding='utf-8', errors='replace', env=CHILD_ENV)
        fixed = r.stdout.strip()
        if r.returncode == 0 and fixed and fixed != '고칠 것 없음':
            say('🧹 시리즈 목록 정리: ' + fixed.replace('\n', ' / ')[:300])
            git('add', 'stock_beginner_series.json')
            git('commit', '-q', '-m', f'시리즈 목록 자동 정리 ({MACHINE})')
            if git('push', '-q').returncode != 0:
                git('pull', '--rebase', '--autostash', '-q')
                git('push', '-q')
    except Exception as e:
        say(f'(시리즈 목록 정리 건너뜀: {e})')
    say(f'업로드 시작: pc_uploader/tistory_upload.py --mode {mode}' + (f' --at {at}' if at else ''))
    p = subprocess.Popen([sys.executable, str(ROOT / 'pc_uploader' / 'tistory_upload.py'), '--mode', mode, *extra],
                         cwd=str(ROOT / 'pc_uploader'), stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                         stdin=subprocess.DEVNULL, text=True, encoding='utf-8', errors='replace', env=CHILD_ENV, **popen_kw())
    job['proc'] = p
    for ln in p.stdout:
        if ln.strip():
            say('⬆ ' + ln.strip()[:200])
    p.wait()
    ok = p.returncode == 0
    if ok and at:
        save_local(schedule_at='')   # 지정한 시간은 한 번 쓰면 비운다(다음 글은 새로 고르거나 자동)
    fail_msg = ('예약이 안 되고 비공개로 저장됐어요 — 티스토리에서 수정→공개→예약으로 직접 예약해 주세요(logs/open-info.html 보내 주세요)'
                if p.returncode == 4 else f'업로드 멈춤(코드 {p.returncode}) — pc_uploader/logs 확인')
    office_set('uploader', 'done' if ok else 'blocked', ('예약 발행 완료(글 관리에서 예약 확인) — 예약 일정 칸에서 시간 확인' if mode == 'schedule' else '비공개 발행 완료 — 티스토리에서 확인 후 공개해 주세요') if ok else fail_msg)
    if ok:
        office_set('human', 'working', '비공개 글 확인 → 공개, 쓰레드 올리기, 네이버 직접 업로드')
    return ok


def office_set(role, state, task):
    st = office.load()
    st['members'][role] = {'state': state, 'task': task, 'at': now().isoformat(timespec='seconds')}
    st['log'].insert(0, {'at': now().isoformat(timespec='seconds'), 'who': role, 'msg': task})
    st['log'] = st['log'][:80]
    office.save(st)
    office.build()


def push_run_diag(code, final):
    """제작이 글 없이 끝나면 진행 글 끝부분을 office/diag/runs/에 올린다(원인을 원격에서 보기 위해).
    진행 글에는 비밀번호·쿠키가 없다. 메일 주소처럼 보이는 글자는 지운다."""
    try:
        import re as _re
        d = ROOT / 'office' / 'diag' / 'runs'
        d.mkdir(parents=True, exist_ok=True)
        f = d / f'{now():%Y%m%d-%H%M%S}-{MACHINE}.txt'
        body = '\n'.join([f'machine={MACHINE} code={code} claude={bool(claude_bin())} model={cfg().get("model")}',
                          'final=' + (final or '')[:1500], '---'] + lines[-60:])
        f.write_text(_re.sub(r'[\w.+-]+@[\w-]+\.[\w.]+', '<메일>', body), encoding='utf-8')
        for old in sorted(d.glob('*.txt'))[:-10]:   # 최근 10개만
            old.unlink()
        git('add', '-A', str(d))
        git('commit', '-q', '-m', f'제작 실패 기록 ({MACHINE})')
        r = git('push', '-q')
        if r.returncode != 0:
            git('pull', '--rebase', '--autostash', '-q')
            git('push', '-q')
        say('실패 기록을 저장소(office/diag/runs)에 올렸어요 — 원격에서 원인을 볼 수 있어요.')
    except Exception as e:
        say(f'(실패 기록 올리기 실패: {e})')


def produce(topic):
    RUNS.mkdir(parents=True, exist_ok=True)
    job.update(stopped=False, phase='produce', started=now().isoformat(timespec='seconds'), topic=topic,
               log=str(RUNS / f'{now():%Y%m%d-%H%M%S}.log'))
    lines.clear()
    ok = False
    try:
        say(f'시작 ({MACHINE}) · 주제: {topic or "기획이 고름"} · 서버판 2026-12-29')
        r = git('pull', '--rebase', '--autostash')
        say('git pull: ' + (r.stdout.strip().splitlines() or ['완료'])[-1][:120])
        if not set_lock(True):
            say('⚠ 제작 중 표시를 저장소에 올리지 못했어요(인터넷·로그인 확인). 그래도 계속해요.')
        st = office.load()
        st['production'] = 'running'
        st['production_note'] = f'{MACHINE}에서 제작 중'
        for r_ in ('planner', 'writer', 'designer', 'reviewer', 'uploader', 'auditor'):
            st['members'][r_] = {'state': 'idle', 'task': '차례 기다리는 중', 'at': now().isoformat(timespec='seconds')}
        st['members']['planner'] = {'state': 'working', 'task': '시작 — 차례·후보 정하는 중', 'at': now().isoformat(timespec='seconds')}
        office.save(st)
        office.build()
        RESULT.unlink(missing_ok=True)
        prompt = ('office/PRODUCE.md 를 읽고 그 순서대로 글 1편을 만들어 줘. '
                  f'이번 주제: {topic if topic else "(비어 있음 — 기획이 차례대로 고름)"}. '
                  f'이 PC의 파이썬은 "{sys.executable}" 이다(python 명령이 안 되면 이것을 쓴다). '
                  f'stock_beginner_series.json 새 항목에 "made_at": "{now():%Y-%m-%d}"를 넣는다.')
        cmd = [claude_bin(), '-p', prompt, '--output-format', 'stream-json', '--verbose'] + (['--model', cfg()['model']] if cfg().get('model') else []) + [
               '--allowedTools', 'Bash', 'Read', 'Write', 'Edit', 'MultiEdit', 'Glob', 'Grep', 'WebSearch', 'WebFetch', 'TodoWrite', 'Task', 'Agent']
        p = subprocess.Popen(cmd, cwd=str(ROOT), stdout=subprocess.PIPE, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL,
                             text=True, encoding='utf-8', errors='replace', env=CLAUDE_ENV if not cfg().get('keep_api_key') else CHILD_ENV, **popen_kw())
        job['proc'] = p
        final = stream(p)
        p.wait()
        git('pull', '--rebase', '--autostash', '-q')
        made = RESULT.exists()
        # 글이 저장소에 올라왔으면(result.json) 성공으로 본다 — Claude Code 종료 코드는 사소한 이유로 0이 아닐 때가 있다
        ok = made and not job.get('stopped')
        if made and p.returncode != 0:
            say(f'(Claude Code 종료 코드 {p.returncode} — 글은 만들어져서 업로드로 넘어가요)')
        if final:
            say('📋 ' + final.replace('\n', ' ')[:600])
        low = final.lower()
        if 'limit' in low and ('hit' in low or 'reset' in low):   # Pro 사용량 한도
            st_ = office.load()
            who = next((r_ for r_ in ('planner', 'writer', 'designer', 'reviewer', 'auditor')
                        if st_['members'].get(r_, {}).get('state') == 'working'), 'planner')
            office_set(who, 'blocked', f'Claude 사용량 한도에 걸렸어요 — {final.strip()[:80]}. 풀린 뒤 다시 시작해 주세요(업로드는 지금도 돼요)')
            say('⚠ Claude Pro 사용량 한도예요. 표시된 시각 이후에 다시 시작해 주세요. 업로드는 사용량과 상관없어서 지금도 돼요.')
        if 'login' in low or 'api key' in low or 'authenticate' in low:
            office_set('planner', 'blocked', 'Claude 로그인이 만료됐어요 — 새 명령 창에서 claude auth login 후 다시 시작')
            say('⚠ Claude Code 로그인이 만료됐어요. 새 명령 창(cmd)에서 claude auth login 을 입력하고, 브라우저에서 Pro 계정으로 승인한 뒤 다시 시작해 주세요.')
        if job.get('stopped'):
            say('멈춤으로 이번 편은 중단했어요. 다시 시작하면 처음부터 만들어요.')
        elif not made:
            say('⚠ 글이 만들어지지 않았어요(office/result.json 없음). 위 진행 글과 사용자_할일.md를 확인해 주세요.')
        record_run(ok, json.loads(RESULT.read_text(encoding='utf-8')).get('title', '') if made else '제작 실패/보류')
        if ok and cfg().get('auto_upload'):
            run_upload()
        elif ok:
            say('자동 업로드가 꺼져 있어요(office/local.json). [업로드만 다시]로 올려 주세요.')
    except FileNotFoundError as e:
        say(f'⚠ Claude Code(claude)를 찾지 못했어요({e}). 설치 안내(office/SETUP.md)를 따라 설치해 주세요.')
    except Exception as e:
        import traceback
        say(f'⚠ 오류: {e!r}')
        say(traceback.format_exc()[-900:].replace('\n', ' | '))
    finally:
        if not ok and not job.get('stopped'):
            push_run_diag(locals().get('p').returncode if locals().get('p') else None, locals().get('final', ''))
        st = office.load()
        for r_ in ('planner', 'writer', 'designer', 'reviewer', 'auditor'):   # 끝났는데 '일하는 중'으로 남은 층 정리
            if st['members'].get(r_, {}).get('state') == 'working':
                st['members'][r_] = {'state': 'done' if ok else 'blocked', 'task': '끝' if ok else '끝나지 않고 멈춤 — 조종석 기록 확인',
                                     'at': now().isoformat(timespec='seconds')}
        st['production'] = 'paused'
        st['production_note'] = '기획팀 방이나 [기획 시작]을 누르면 1편을 만들어요.'
        office.save(st)
        office.build()
        set_lock(False)
        job.update(proc=None, phase='idle')
        say('끝')


def naver_done():
    try:
        return json.loads(NAVER_DONE.read_text(encoding='utf-8'))
    except Exception:
        return {}


def naver_packs():
    """네이버에 아직 안 올린 묶음(최근 것 먼저). 2026-11-20 이후 만든 묶음만(예전 묶음은 이미 직접 올림)."""
    done, out = naver_done(), []
    if not PACKS.exists():
        return out
    try:   # AI 오피스가 만든 글(made_at 있음)만 — 예전 묶음은 이미 직접 올렸다
        items = json.loads((ROOT / 'stock_beginner_series.json').read_text(encoding='utf-8'))['items']
        order = {i['slug']: int(i.get('id') or 0) for i in items if i.get('made_at') and i.get('slug')}
    except Exception:
        order = {}
    for d in PACKS.iterdir():
        html = next(iter(sorted(d.glob('*-naver.html'))), None) if d.is_dir() else None
        if not html or d.name in done or d.name not in order:
            continue
        title = ''
        try:
            import re as _re
            m = _re.search(r'<title>(.*?)</title>', html.read_text(encoding='utf-8'), _re.S)
            title = m.group(1).strip() if m else d.name
        except Exception:
            title = d.name
        files = sorted(f.name for f in d.iterdir() if f.suffix.lower() in ('.png', '.jpg', '.mp4'))
        out.append({'slug': d.name, 'title': title, 'files': files, 'mtime': html.stat().st_mtime, 'id': order[d.name]})
    return sorted(out, key=lambda x: -x['id'])


def naver_page(slug):
    d = PACKS / slug
    html_f = next(iter(sorted(d.glob('*-naver.html'))), None) if d.is_dir() else None
    if not html_f:
        return None
    raw = html_f.read_text(encoding='utf-8')
    import re as _re
    title = (_re.search(r'<title>(.*?)</title>', raw, _re.S) or [None, slug])[1]
    body = raw.split('<body>', 1)[-1].rsplit('</body>', 1)[0]
    body = _re.sub(r'<div class="note">.*?</div>', '', body, count=1, flags=_re.S)
    body = _re.sub(r'<h1>.*?</h1>', '', body, count=1, flags=_re.S)
    # 노란 상자 자리에 실제 그림 미리보기
    def slot(m):
        name = _re.sub(r'<.*?>', '', m.group(1)).strip()
        f = d / name
        if f.suffix == '.png' and f.exists():   # 그림은 공개 주소로 → 본문 복사·붙여넣기 때 네이버가 같이 가져간다
            return f'<p style="text-align:center"><img src="{RAW}naver_packs/{slug}/{name}" alt="{name}" style="max-width:100%"></p>'
        return f'<div class="slot" contenteditable="false">{m.group(0)[18:-6]}</div>'
    body = _re.sub(r'<div class="slot">.*?<b>(.*?)</b>.*?</div>', slot, body, flags=_re.S)
    # 소제목에 색: 네이버 에디터는 붙여넣을 때 CSS를 버리고 글자 색·굵기만 남기므로 글자에 직접 색을 입힌다
    # 소제목 색: 원고가 이미 스타일을 가지고 있으면(네이버 주사위) 그대로, 예전 원고(<h2> 맨몸)만 기본 색
    body = _re.sub(r'<h2>(.*?)</h2>', lambda m: f'<h2 style="color:#03a94f;font-weight:700"><span style="color:#03a94f">▶ {m.group(1)}</span></h2>', body, flags=_re.S)
    body = _re.sub(r'<h3>(.*?)</h3>', lambda m: f'<h3 style="color:#1e7f4f;font-weight:700"><span style="color:#1e7f4f">· {m.group(1)}</span></h3>', body, flags=_re.S)
    files = sorted(f.name for f in d.iterdir() if f.suffix.lower() in ('.png', '.jpg', '.mp4'))
    style = raw.split('<style>', 1)[-1].split('</style>', 1)[0] if '<style>' in raw else ''
    esc = lambda t: str(t).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&quot;')
    thumbs = ''.join(f'<figure><img src="/pack/{slug}/{n}" alt=""><figcaption>{esc(n)}</figcaption></figure>' if n.endswith('.png')
                     else f'<figure><div class="vid">🎬</div><figcaption>{esc(n)}</figcaption></figure>' for n in files)
    return f'''<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>네이버실 · {esc(title)}</title><style>{style}
body{{max-width:820px;background:#f6faf7}}.bar{{position:sticky;top:0;z-index:5;background:#03c75a;color:#fff;margin:-16px -16px 18px;padding:12px 16px;display:flex;flex-wrap:wrap;gap:8px;align-items:center}}
.bar b{{flex:1 1 100%;font-size:15px}}.bar button,.bar a{{font:inherit;font-size:14px;font-weight:700;border:0;border-radius:8px;padding:8px 12px;background:#fff;color:#03873d;cursor:pointer;text-decoration:none}}
.bar .done{{background:#1b5e3a;color:#fff}}.steps{{background:#fff;border:1px solid #cfe8d8;border-radius:10px;padding:12px 16px;font-size:14.5px;line-height:1.7}}
.steps ol{{margin:6px 0 0;padding-left:20px}}#post{{background:#fff;border:1px solid #ddd;border-radius:10px;padding:8px 22px;margin-top:16px}}
.files{{display:grid;grid-template-columns:repeat(auto-fill,minmax(120px,1fr));gap:10px;margin-top:10px}}.files figure{{margin:0;font-size:11px;word-break:break-all}}
.files img{{width:100%;border-radius:6px;border:1px solid #ddd}}.vid{{height:90px;display:grid;place-items:center;background:#222;color:#fff;border-radius:6px;font-size:28px}}
.toast{{position:fixed;left:50%;bottom:24px;transform:translateX(-50%);background:#222;color:#fff;padding:10px 16px;border-radius:999px;font-size:14px;display:none}}</style></head><body>
<div class="bar"><b>네이버실 · {esc(title)}</b>
<button type="button" id="cTitle">① 제목 복사</button><a href="{NAVER_WRITE}" target="_blank" rel="noopener">② 네이버 글쓰기 열기</a>
<button type="button" id="cBody">③ 본문 복사</button><button type="button" id="openDir">④ 그림·영상 폴더 열기</button>
<button type="button" class="done" id="done">⑤ 올림 완료</button></div>
<div class="steps"><b>순서 (약 2분)</b><ol>
<li>① 제목 복사 → ② 네이버 글쓰기에서 제목 칸에 붙여넣기</li>
<li>③ 본문 복사 → 본문 칸에 붙여넣기(서식이 같이 들어가요)</li>
<li>그림은 본문과 같이 들어가요. 혹시 빠진 그림만 ④ 폴더에서 사진 버튼으로 올리기. 영상(노란 상자)은 [동영상] 버튼으로</li>
<li>발행 → 여기서 ⑤ 올림 완료(오피스 네이버실 미니미가 완료로 바뀌어요)</li></ol>
<div style="color:#666;font-size:13px;margin-top:6px">네이버 약관상 자동 게시는 하지 않아요. 붙여넣기와 발행은 직접 해 주세요.</div></div>
<h1 id="ttl" style="margin-top:18px">{esc(title)}</h1>
<div id="post">{body}</div>
<h2>파일 ({len(files)}개)</h2><div class="files">{thumbs}</div>
<div class="toast" id="toast"></div>
<script>
const toast=t=>{{const e=document.getElementById('toast');e.textContent=t;e.style.display='block';clearTimeout(window._t);window._t=setTimeout(()=>e.style.display='none',2200)}};
function copyEl(el,plain){{const r=document.createRange();r.selectNodeContents(el);const s=getSelection();s.removeAllRanges();s.addRange(r);
  let ok=false;try{{ok=document.execCommand('copy')}}catch(e){{}}s.removeAllRanges();
  if(!ok&&navigator.clipboard)navigator.clipboard.writeText(plain?el.innerText:el.innerText).then(()=>toast('복사했어요(글자만)'));else toast(ok?'복사했어요':'복사가 안 됐어요 — 직접 드래그해 주세요')}}
document.getElementById('cTitle').onclick=()=>copyEl(document.getElementById('ttl'),true);
document.getElementById('cBody').onclick=()=>copyEl(document.getElementById('post'));
const post=(u,b)=>fetch(u,{{method:'POST',headers:{{'Content-Type':'application/json'}},body:JSON.stringify(b||{{}})}}).then(r=>r.json());
document.getElementById('openDir').onclick=()=>post('/api/naver/folder',{{slug:'{slug}'}}).then(j=>toast(j.ok?'폴더를 열었어요':(j.error||'열지 못했어요')));
document.getElementById('done').onclick=()=>post('/api/naver/done',{{slug:'{slug}'}}).then(j=>toast(j.ok?'완료로 표시했어요':(j.error||'실패')));
</script></body></html>'''


UPLOADED = ROOT / 'office' / 'uploaded.json'


def _jload(p):
    try:
        return json.loads(p.read_text(encoding='utf-8'))
    except Exception:
        return {}


def board():
    """AI 오피스가 만든 글(made_at)의 발행 현황: 티스토리(업로드 전/비공개/예약/공개) + 네이버(대기/완료/없음)."""
    try:
        items = json.loads((ROOT / 'stock_beginner_series.json').read_text(encoding='utf-8'))['items']
    except Exception:
        return []
    up, sch, nd = _jload(UPLOADED), _jload(SCHEDULE), naver_done()
    t_now = now().strftime('%Y-%m-%d %H:%M')
    rows = []
    for i in items:
        if not i.get('made_at'):
            continue
        s_ = i.get('slug')
        if not s_:   # 작성 중(slug 아직 없음)
            continue
        if s_ in sch:
            at = sch[s_].get('at', '')
            tis = ('공개됨', at) if at <= t_now else ('예약', at)
        elif up.get(s_, {}).get('mode') == 'public':
            tis = ('공개됨', up[s_].get('public_at', ''))
        elif s_ in up:
            tis = ('비공개', up[s_].get('at', '')[:16].replace('T', ' '))
        else:
            tis = ('업로드 전', '')
        nav = '완료' if s_ in nd else ('대기' if (PACKS / s_).is_dir() else '없음')
        rows.append({'id': i.get('id'), 'slug': s_, 'title': i.get('title', ''), 'track': i.get('track', ''),
                     'tistory': tis[0], 'tistory_at': tis[1], 'naver': nav})
    return sorted(rows, key=lambda r: -int(r['id'] or 0))


def status_payload():
    st = office.load()
    st['counts'] = office.counts()
    st['live'] = {'phase': job['phase'], 'started': job['started'], 'topic': job['topic'], 'lines': lines[-25:],
                  'machine': MACHINE, 'today': today_count(), 'limit': cfg()['daily_limit'],
                  'claude': bool(claude_bin()), 'auto_upload': cfg()['auto_upload'],
                  'upload_mode': cfg().get('upload_mode', 'private'), 'schedule_at': cfg().get('schedule_at', ''),
                  'schedule': sorted(((k, v.get('at', '')) for k, v in (json.loads(SCHEDULE.read_text(encoding='utf-8')) if SCHEDULE.exists() else {}).items()
                                      if v.get('at', '') >= now().strftime('%Y-%m-%d %H:%M')), key=lambda kv: kv[1]),
                  'quiet_sec': int(time.time() - last_line['at']) if job['phase'] != 'idle' else 0}
    st['board'] = board()
    packs = naver_packs()
    st['naver'] = [{'slug': x['slug'], 'title': x.get('title', x['slug'])} for x in packs]
    nd = naver_done()
    if packs:
        st['members']['naver'] = {'state': 'working', 'task': f'네이버에 올릴 글 {len(packs)}편 준비됨 — 주인님 붙여넣기 대기',
                                  'at': datetime.fromtimestamp(packs[0]['mtime'], KST).isoformat(timespec='seconds')}
    elif nd:
        last = max(nd.items(), key=lambda kv: kv[1].get('at', ''))
        st['members']['naver'] = {'state': 'done', 'task': f'최근 네이버 발행: {last[0]}', 'at': last[1].get('at', '')}
    else:
        st['members']['naver'] = {'state': 'idle', 'task': '네이버 묶음 기다리는 중', 'at': ''}
    if RESULT.exists():
        try:   # result.json 칸 모양이 가끔 다르다(threads: true 등) — 화면이 멈추지 않게
            res = json.loads(RESULT.read_text(encoding='utf-8'))
            th = res.get('threads')
            if not isinstance(th, str) or not th:
                th = f"threads/{res.get('slug', '')}.txt"
                res['threads'] = th
            tp = ROOT / th
            res['threads_text'] = tp.read_text(encoding='utf-8') if tp.is_file() else ''
            st['result'] = res
        except Exception as e:
            print('result.json 읽기 건너뜀:', e, flush=True)
    return st


class H(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def send(self, code, body, ctype='application/json; charset=utf-8'):
        b = body.encode('utf-8') if isinstance(body, str) else body
        self.send_response(code)
        self.send_header('Content-Type', ctype)
        self.send_header('Cache-Control', 'no-store')
        self.end_headers()
        self.wfile.write(b)

    def do_GET(self):
        if self.path.startswith('/api/status'):
            return self.send(200, json.dumps(status_payload(), ensure_ascii=False))
        if self.path.startswith('/naver/'):
            slug = self.path.split('/')[2].split('?')[0]
            page = naver_page(slug) if slug and '..' not in slug else None
            return self.send(200, page, 'text/html; charset=utf-8') if page else self.send(404, '{}')
        if self.path == '/naver':
            packs = naver_packs()
            if packs:
                self.send_response(302); self.send_header('Location', f'/naver/{packs[0]["slug"]}'); self.end_headers(); return
            return self.send(200, '<meta charset="utf-8"><p style="font-family:sans-serif">네이버에 올릴 글이 없어요.</p>', 'text/html; charset=utf-8')
        if self.path.startswith('/pack/'):
            parts = self.path.split('?')[0].split('/')
            if len(parts) == 4 and '..' not in parts[2] and '..' not in parts[3]:
                f = PACKS / parts[2] / parts[3]
                if f.is_file() and f.suffix.lower() in ('.png', '.jpg', '.mp4'):
                    ct = {'.png': 'image/png', '.jpg': 'image/jpeg', '.mp4': 'video/mp4'}[f.suffix.lower()]
                    return self.send(200, f.read_bytes(), ct)
            return self.send(404, '{}')
        if self.path in ('/', '/index.html'):
            html = office.render(status_payload())
            return self.send(200, html, 'text/html; charset=utf-8')
        self.send(404, '{}')

    def do_POST(self):
        n = int(self.headers.get('Content-Length') or 0)
        try:
            body = json.loads(self.rfile.read(n) or b'{}')
        except Exception:
            body = {}
        if (self.headers.get('Host') or '').split(':')[0] not in ('127.0.0.1', 'localhost'):
            return self.send(403, '{}')
        if self.headers.get('Origin') not in (None, f'http://127.0.0.1:{PORT}', f'http://localhost:{PORT}'):  # PORT는 main()에서 실제 번호로 바뀜
            return self.send(403, '{"error":"다른 사이트에서 온 요청은 받지 않아요"}')
        if self.path == '/api/start':
            if job['phase'] != 'idle':
                return self.send(409, json.dumps({'error': '이미 일하는 중이에요'}, ensure_ascii=False))
            if not claude_bin():
                return self.send(400, json.dumps({'error': 'Claude Code가 설치되어 있지 않아요. office/SETUP.md를 봐 주세요.'}, ensure_ascii=False))
            if cfg()['daily_limit'] and today_count() >= cfg()['daily_limit']:
                return self.send(429, json.dumps({'error': f'오늘은 이미 {cfg()["daily_limit"]}편을 만들었어요(하루 제한)'}, ensure_ascii=False))
            lk = other_lock()
            if lk:
                return self.send(409, json.dumps({'error': f'{lk["machine"]}에서 제작 중이에요({lk["at"][11:16]} 시작)'}, ensure_ascii=False))
            topic = str(body.get('topic') or '').strip()[:100]
            job['phase'] = 'produce'   # 스레드가 뜨기 전에 먼저 '일하는 중'으로(두 번 눌러도 한 판만)
            threading.Thread(target=produce, args=(topic,), daemon=True).start()
            return self.send(200, '{"ok":true}')
        if self.path == '/api/upload':
            if job['phase'] != 'idle':
                return self.send(409, json.dumps({'error': '이미 일하는 중이에요'}, ensure_ascii=False))
            job['phase'] = 'upload'
            def up():
                job['log'] = str(RUNS / f'{now():%Y%m%d-%H%M%S}-upload.log')
                RUNS.mkdir(parents=True, exist_ok=True)
                try:
                    run_upload()
                finally:
                    job.update(proc=None, phase='idle')
            threading.Thread(target=up, daemon=True).start()
            return self.send(200, '{"ok":true}')
        if self.path == '/api/settings':
            um = body.get('upload_mode')
            if um in ('private', 'schedule'):
                save_local(upload_mode=um)
            if 'schedule_at' in body:
                sa = str(body.get('schedule_at') or '').replace('T', ' ')[:16]
                if sa:
                    try:
                        if datetime.strptime(sa, '%Y-%m-%d %H:%M').replace(tzinfo=KST) < now() + timedelta(minutes=10):
                            return self.send(400, json.dumps({'error': '지금부터 10분 이후 시간만 고를 수 있어요'}, ensure_ascii=False))
                    except ValueError:
                        return self.send(400, json.dumps({'error': '시간 형식이 맞지 않아요'}, ensure_ascii=False))
                save_local(schedule_at=sa)
            return self.send(200, '{"ok":true}')
        if self.path == '/api/mark_public':
            slug = str(body.get('slug', ''))
            git('pull', '--rebase', '--autostash', '-q')
            d = _jload(UPLOADED)
            if slug not in d:
                return self.send(404, json.dumps({'error': '업로드 기록이 없는 글이에요'}, ensure_ascii=False))
            d[slug].update(mode='public', public_at=now().strftime('%Y-%m-%d %H:%M'))
            UPLOADED.write_text(json.dumps(d, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
            git('add', str(UPLOADED)); git('commit', '-q', '-m', f'공개 전환 기록: {slug}'); git('push', '-q')
            return self.send(200, '{"ok":true}')
        if self.path == '/api/naver/folder':
            slug = str(body.get('slug', ''))
            d = PACKS / slug
            if '..' in slug or not d.is_dir():
                return self.send(404, json.dumps({'error': '묶음 폴더가 없어요'}, ensure_ascii=False))
            try:
                if os.name == 'nt':
                    os.startfile(str(d))
                elif sys.platform == 'darwin':
                    subprocess.Popen(['open', str(d)])
                else:
                    subprocess.Popen(['xdg-open', str(d)])
                return self.send(200, '{"ok":true}')
            except Exception as e:
                return self.send(500, json.dumps({'error': f'폴더를 열지 못했어요: {e}'}, ensure_ascii=False))
        if self.path == '/api/naver/done':
            slug = str(body.get('slug', ''))
            if '..' in slug or not (PACKS / slug).is_dir():
                return self.send(404, json.dumps({'error': '묶음이 없어요'}, ensure_ascii=False))
            git('pull', '--rebase', '--autostash', '-q')
            d = naver_done()
            d[slug] = {'at': now().isoformat(timespec='seconds'), 'machine': MACHINE}
            NAVER_DONE.write_text(json.dumps(d, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
            git('add', str(NAVER_DONE))
            git('commit', '-q', '-m', f'네이버 발행 기록: {slug}')
            git('push', '-q')
            st = office.load()
            st['log'].insert(0, {'at': now().isoformat(timespec='seconds'), 'who': 'naver', 'msg': f'네이버 발행 완료: {slug}'})
            office.save(st)
            return self.send(200, '{"ok":true}')
        if self.path == '/api/stop':
            p = job.get('proc')
            if p and p.poll() is None:
                job['stopped'] = True
                say('사람이 멈춤을 눌렀어요.')
                kill_tree(p)
            return self.send(200, '{"ok":true}')
        self.send(404, '{}')


def main():
    office.build()
    global PORT
    import urllib.request
    srv = None
    ports = ([int(cfg()['port'])] if cfg().get('port') else []) + PORTS
    for port in ports:
        try:   # 이미 켜진 타워가 있으면 그 화면만 연다
            with urllib.request.urlopen(f'http://127.0.0.1:{port}/api/status', timeout=1) as r:
                if b'members' in r.read(4000):
                    print(f'AI 타워가 이미 켜져 있어요: http://127.0.0.1:{port}')
                    webbrowser.open(f'http://127.0.0.1:{port}')
                    return
        except Exception:
            pass
        try:
            srv = ThreadingHTTPServer(('127.0.0.1', port), H)
            PORT = port
            break
        except OSError as e:
            print(f'{port}번은 쓸 수 없어요({e.__class__.__name__}) → 다음 번호로')
    if not srv:
        print('비어 있는 번호를 찾지 못했어요. PC를 다시 켠 뒤 시도해 주세요.')
        return
    url = f'http://127.0.0.1:{PORT}'
    print(f'AI 타워가 열렸어요: {url}  (이 창을 닫으면 타워도 꺼져요)')
    if '--no-browser' not in sys.argv:
        threading.Timer(1.0, lambda: webbrowser.open(url)).start()
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == '__main__':
    main()
