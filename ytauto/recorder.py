"""Narration recorder: read today's script one line at a time, one take per beat.

    python -m ytauto.recorder                         # output/storyboard.json, opens http://localhost:8765
    python -m ytauto.recorder --storyboard other.json --port 8766

Keys: Space = record / stop (stopping saves and moves to the next line), R = retake the line just saved, P = play the take,
Left/Right = previous/next line. Re-record a line any time; the newest take wins.
Takes land in voice_takes/<topic>/ and the pipeline uses them automatically (ytauto/human_voice.py).
"""

from __future__ import annotations

import argparse
import json
import sys
import tempfile
import threading
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from . import human_voice, settings

BOARD: dict = {}
BOARD_PATH = Path()


def _board_json() -> dict:
    st = human_voice.status(BOARD)
    meta = human_voice._meta(BOARD)
    return {"title": BOARD["title"], "topic": BOARD["topic"], "chapters": BOARD["chapters"],
            "beats": [{"i": i, "text": b["narration"], "roman": b.get("narration_roman", ""), "chapter": b["chapter"], "status": st[i],
                       "dur": meta.get(str(i), {}).get("dur")} for i, b in enumerate(BOARD["beats"])]}


class Handler(BaseHTTPRequestHandler):
    def log_message(self, fmt, *args):  # keep the terminal quiet
        pass

    def _send(self, code: int, body: bytes, ctype: str) -> None:
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def _json(self, obj, code: int = 200) -> None:
        self._send(code, json.dumps(obj, ensure_ascii=False).encode("utf-8"), "application/json; charset=utf-8")

    def do_GET(self):  # noqa: N802
        if self.path == "/":
            self._send(200, PAGE.encode("utf-8"), "text/html; charset=utf-8")
        elif self.path == "/api/board":
            self._json(_board_json())
        elif self.path.startswith("/api/take/"):
            wav = human_voice.folder(BOARD) / f"beat_{int(self.path.rsplit('/', 1)[1]):02d}.wav"
            if wav.exists():
                self._send(200, wav.read_bytes(), "audio/wav")
            else:
                self._send(404, b"no take", "text/plain")
        else:
            self._send(404, b"not found", "text/plain")

    def do_POST(self):  # noqa: N802
        if self.path.startswith("/api/take/"):
            i = int(self.path.rsplit("/", 1)[1])
            data = self.rfile.read(int(self.headers.get("Content-Length", 0)))
            if len(data) < 2000:
                return self._json({"error": "recording too short"}, 400)
            with tempfile.NamedTemporaryFile(suffix=".webm", delete=False) as f:
                f.write(data)
            try:
                dur = human_voice.save_take(BOARD, i, Path(f.name))
            except Exception as exc:  # noqa: BLE001
                return self._json({"error": f"{type(exc).__name__}: {exc}"[:300]}, 500)
            finally:
                Path(f.name).unlink(missing_ok=True)
            if dur < 0.6:
                return self._json({"error": "only silence was heard: check the microphone", "dur": dur}, 422)
            print(f"[take] beat {i:02d}: {dur:.1f}s")
            self._json({"ok": True, "dur": round(dur, 2), "status": human_voice.status(BOARD)[i]})
        else:
            self._send(404, b"not found", "text/plain")


PAGE = r"""<!doctype html>
<html lang="te"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Narration Recorder</title>
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+Telugu:wght@500;700&family=Inter:wght@500;700&display=swap" rel="stylesheet">
<style>
:root{--bg:#0b0d10;--panel:#14171c;--line:#262b33;--ink:#f1f5f9;--dim:#8b95a5;--yellow:#facc15;--green:#22c55e;--red:#ef4444;--amber:#f59e0b}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font-family:Inter,system-ui,sans-serif}
header{display:flex;gap:16px;align-items:center;padding:14px 20px;border-bottom:1px solid var(--line);flex-wrap:wrap}
header h1{font-size:16px;margin:0;font-weight:700}header .sub{color:var(--dim);font-size:13px}
.prog{margin-left:auto;font-size:13px;color:var(--dim)}.prog b{color:var(--green)}
main{max-width:1100px;margin:0 auto;padding:22px 20px 40px}
.chapter{color:var(--yellow);font-size:13px;letter-spacing:.12em;text-transform:uppercase;font-weight:700}
.prev,.next{color:#5b6472;font-family:'Noto Sans Telugu',sans-serif;font-size:22px;line-height:1.6;min-height:36px}
.line{font-family:'Noto Sans Telugu',sans-serif;font-size:44px;line-height:1.55;font-weight:700;margin:14px 0 10px;
  padding:26px 30px;background:var(--panel);border:2px solid var(--line);border-radius:14px}
.line .roman{font-family:Inter,system-ui,sans-serif;font-size:40px;line-height:1.45}
.line .te{display:block;font-size:22px;color:var(--dim);font-weight:500;margin-top:12px}
.line.rec{border-color:var(--red);box-shadow:0 0 0 4px rgba(239,68,68,.15)}
.controls{display:flex;gap:12px;align-items:center;margin:18px 0;flex-wrap:wrap}
button{font:inherit;font-weight:700;font-size:15px;padding:12px 18px;border-radius:10px;border:1px solid var(--line);
  background:var(--panel);color:var(--ink);cursor:pointer}button:hover{border-color:#3a4250}
button.rec{background:var(--red);border-color:var(--red);color:#fff;min-width:190px}
button.rec.on{background:#7f1d1d}
.kbd{font-size:11px;color:var(--dim);font-weight:500;margin-left:6px}
.meter{flex:1;min-width:160px;height:10px;background:#1c2027;border-radius:6px;overflow:hidden}
.meter i{display:block;height:100%;width:0;background:linear-gradient(90deg,var(--green),var(--yellow),var(--red))}
.msg{min-height:22px;font-size:14px;color:var(--dim)}.msg.err{color:var(--red)}.msg.ok{color:var(--green)}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(44px,1fr));gap:6px;margin-top:22px}
.cell{height:38px;border-radius:8px;border:1px solid var(--line);background:var(--panel);font-size:13px;
  display:flex;align-items:center;justify-content:center;cursor:pointer;color:var(--dim)}
.cell.ok{background:rgba(34,197,94,.18);border-color:rgba(34,197,94,.5);color:var(--ink)}
.cell.stale{background:rgba(245,158,11,.18);border-color:rgba(245,158,11,.5);color:var(--ink)}
.cell.cur{outline:2px solid var(--yellow)}
.tips{margin-top:26px;color:var(--dim);font-size:13px;line-height:1.7}
select{font:inherit;background:var(--panel);color:var(--ink);border:1px solid var(--line);border-radius:8px;padding:8px}
@media (max-width:640px){.line{font-size:30px;padding:18px}}
</style></head><body>
<header><h1>Narration Recorder</h1><span class="sub" id="title"></span>
<span class="prog" id="prog"></span></header>
<main>
  <div class="chapter" id="chapter"></div>
  <div class="prev" id="prev"></div>
  <div class="line" id="line">Loading…</div>
  <div class="next" id="next"></div>
  <div class="controls">
    <button class="rec" id="recBtn">● Record<span class="kbd">Space</span></button>
    <button id="playBtn">▶ Play take<span class="kbd">P</span></button>
    <button id="retakeBtn">↺ Retake last<span class="kbd">R</span></button>
    <button id="prevBtn">←</button><button id="nextBtn">→</button>
    <div class="meter"><i id="lvl"></i></div>
    <select id="mic" title="Microphone"></select>
  </div>
  <div class="msg" id="msg"></div>
  <div class="grid" id="grid"></div>
  <div class="tips">Quiet room, soft furnishings nearby, a hand's width from the mic. Read each line like you're
  telling a friend a story: slow down before <b>…</b>, lift on <b>?</b>. Space stops and saves, then the next line comes up.
  <b>R</b> retakes the line you just saved (or click any numbered box below, then Space). The newest take always wins.
  Green = recorded, amber = the line changed since you recorded it (record again), grey = not yet.</div>
</main>
<script>
let board=null, cur=0, stream=null, rec=null, chunks=[], recording=false, analyser=null, startedAt=0, recIdx=0, lastSaved=-1, autoStop=null;
const MAX_TAKE_S=40; // a line is 4-10 s: anything this long means Stop was missed
const $=id=>document.getElementById(id);
async function load(){board=await (await fetch('/api/board')).json();$('title').textContent=board.title;
  const first=board.beats.findIndex(b=>b.status!=='ok');cur=first<0?0:first;render();}
function render(){const b=board.beats[cur];
  $('chapter').textContent=`Line ${cur+1} / ${board.beats.length} · ${board.chapters[b.chapter]}`;
  $('prev').textContent=cur>0?(board.beats[cur-1].roman||board.beats[cur-1].text):'';const line=$('line');line.innerHTML='';
  if(b.roman){const r=document.createElement('div');r.className='roman';r.textContent=b.roman;
    const t=document.createElement('span');t.className='te';t.textContent=b.text;line.append(r,t);}
  else line.textContent=b.text;
  $('next').textContent=cur<board.beats.length-1?(board.beats[cur+1].roman||board.beats[cur+1].text):'';
  const ok=board.beats.filter(x=>x.status==='ok').length;
  $('prog').innerHTML=`<b>${ok}</b> / ${board.beats.length} recorded`+(ok===board.beats.length?' · all done ✓':'');
  $('grid').innerHTML=board.beats.map(x=>`<div class="cell ${x.status} ${x.i===cur?'cur':''}" data-i="${x.i}" title="${x.dur?x.dur+'s':''}">${x.i+1}</div>`).join('');
  document.querySelectorAll('.cell').forEach(c=>c.onclick=()=>{if(!recording){cur=+c.dataset.i;render();}});
  $('playBtn').disabled=b.status==='missing';}
async function initMic(id){if(stream)stream.getTracks().forEach(t=>t.stop());
  stream=await navigator.mediaDevices.getUserMedia({audio:{deviceId:id?{exact:id}:undefined,echoCancellation:false,noiseSuppression:false,autoGainControl:false,channelCount:1}});
  const ctx=new AudioContext();const src=ctx.createMediaStreamSource(stream);analyser=ctx.createAnalyser();analyser.fftSize=1024;src.connect(analyser);
  const devs=(await navigator.mediaDevices.enumerateDevices()).filter(d=>d.kind==='audioinput');
  $('mic').innerHTML=devs.map(d=>`<option value="${d.deviceId}">${d.label||'Microphone'}</option>`).join('');
  if(id)$('mic').value=id;meter();}
function meter(){const buf=new Float32Array(analyser.fftSize);(function tick(){analyser.getFloatTimeDomainData(buf);
  let p=0;for(const v of buf)p=Math.max(p,Math.abs(v));$('lvl').style.width=Math.min(100,p*140)+'%';requestAnimationFrame(tick);})();}
function msg(t,cls=''){const m=$('msg');m.textContent=t;m.className='msg '+cls;}
async function toggle(){if(!stream){try{await initMic();}catch(e){msg('Microphone blocked: allow it in the browser address bar.','err');return;}}
  if(!recording){chunks=[];recIdx=cur;rec=new MediaRecorder(stream,{mimeType:'audio/webm;codecs=opus'});
    rec.ondataavailable=e=>chunks.push(e.data);rec.onstop=upload;rec.start();recording=true;startedAt=Date.now();
    autoStop=setTimeout(()=>{if(recording){toggle();msg('Stopped automatically after '+MAX_TAKE_S+' s: press R to retake this line.','err');}},MAX_TAKE_S*1000);
    $('recBtn').classList.add('on');$('recBtn').innerHTML='■ Stop & save<span class="kbd">Space</span>';$('line').classList.add('rec');msg('Recording…');}
  else{clearTimeout(autoStop);rec.stop();recording=false;$('recBtn').classList.remove('on');$('recBtn').innerHTML='● Record<span class="kbd">Space</span>';$('line').classList.remove('rec');}}
async function upload(){const i=recIdx;msg('Saving…');const blob=new Blob(chunks,{type:'audio/webm'});
  const r=await fetch('/api/take/'+i,{method:'POST',body:blob});const j=await r.json();
  if(!r.ok){msg('Line '+(i+1)+': '+(j.error||'failed'),'err');return;}
  board.beats[i].status=j.status;board.beats[i].dur=j.dur;lastSaved=i;
  msg(`Line ${i+1} saved (${j.dur}s). Not happy? Press R to retake it.`,'ok');
  if(cur===i&&cur<board.beats.length-1)cur++;render();}
function play(){if(board.beats[cur].status==='missing')return;new Audio('/api/take/'+cur+'?t='+Date.now()).play();}
function retake(){if(recording)return;const i=lastSaved>=0?lastSaved:cur;cur=i;render();
  msg('Retaking line '+(i+1)+'…');toggle();}
$('recBtn').onclick=toggle;$('playBtn').onclick=play;$('retakeBtn').onclick=retake;
// buttons never keep keyboard focus: otherwise Space would ALSO "click" the focused button on key-up
document.querySelectorAll('button').forEach(b=>{b.tabIndex=-1;b.addEventListener('mousedown',e=>e.preventDefault());});
$('prevBtn').onclick=()=>{if(!recording&&cur>0){cur--;render();}};$('nextBtn').onclick=()=>{if(!recording&&cur<board.beats.length-1){cur++;render();}};
$('mic').onchange=e=>initMic(e.target.value);
document.addEventListener('keyup',e=>{if(e.code==='Space')e.preventDefault();},true);
document.addEventListener('keydown',e=>{if(e.target.tagName==='SELECT')return;
  if(e.code==='Space'){e.preventDefault();if(!e.repeat)toggle();}else if(e.key==='p'||e.key==='P')play();
  else if((e.key==='r'||e.key==='R')&&!e.repeat)retake();
  else if(e.key==='ArrowLeft')$('prevBtn').click();else if(e.key==='ArrowRight')$('nextBtn').click();});
load();
</script></body></html>"""


def main() -> int:
    global BOARD, BOARD_PATH
    if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("--storyboard", type=Path, default=settings.OUTPUT / "storyboard.json")
    ap.add_argument("--port", type=int, default=8765)
    ap.add_argument("--no-browser", action="store_true")
    a = ap.parse_args()
    BOARD_PATH = a.storyboard
    BOARD = json.loads(a.storyboard.read_text(encoding="utf-8"))
    st = human_voice.status(BOARD)
    url = f"http://localhost:{a.port}/"
    print(f"[recorder] {BOARD['title']}")
    print(f"[recorder] {st.count('ok')}/{len(st)} lines recorded, {st.count('stale')} stale -> {url}  (Ctrl+C to stop)")
    srv = ThreadingHTTPServer(("127.0.0.1", a.port), Handler)
    if not a.no_browser:
        threading.Timer(0.6, lambda: webbrowser.open(url)).start()
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass
    st = human_voice.status(BOARD)
    print(f"[recorder] done: {st.count('ok')}/{len(st)} lines recorded. Build with: python -m ytauto.main --storyboard {a.storyboard}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
