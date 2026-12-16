# Shared helpers for option mockups: garden/flower SVG pieces from gardenwalk.py + a Playwright renderer.
import sys, os, base64, subprocess, json
sys.path.insert(0, '/mnt/project-files/yib-playground/gen')
_src = open('/root/yibgen/gardenwalk.py').read()
_src = _src[:_src.index('ARROW =')]
_ns = {}
_old = sys.argv; sys.argv = ['x', '/tmp/']
exec(compile(_src, 'gardenwalk', 'exec'), _ns)
sys.argv = _old
globals().update({k: v for k, v in _ns.items() if not k.startswith('__')})
FONTS = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,100..900&family=Instrument+Serif:ital@0;1&display=swap">'
def b64(p):
    return 'data:image/png;base64,' + base64.b64encode(open(p, 'rb').read()).decode()
def render(html, out, w, h, scale=2):
    open('/tmp/mock_page.html', 'w').write(html)
    js = f"""const {{chromium}}=require(process.env.PW);(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:{w},height:{h}}},deviceScaleFactor:{scale}}});
await p.goto('file:///tmp/mock_page.html');await p.waitForTimeout(1500);await p.evaluate(()=>document.fonts.ready);await p.screenshot({{path:{json.dumps(out)}}});await b.close()}})()"""
    open('/tmp/mock_r.js', 'w').write(js)
    env = dict(os.environ, PW=subprocess.check_output('npm root -g', shell=True, text=True).strip() + '/playwright')
    subprocess.run(['node', '/tmp/mock_r.js'], check=True, env=env)
