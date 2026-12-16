#!/usr/bin/env python3
"""Her yes (16 Dec 7:50pm) to a click-through MOCK of the optional sign-in. No login stays the main flow.
Board BackupSignIn: Settings > Back up my year. Ask (Continue with Apple / Google, Not now) -> pretend
sign-in sheet (test only) -> On (signed in, last backup, turn off with confirm). Board BackupNudge: Home
with the gentle ask after the 10th seed. Settings gets a "Back up my year" row. Idempotent."""
import sys, os, json, re
P = sys.argv[1].rstrip('/') + '/'
HERE = os.path.dirname(os.path.abspath(__file__))
_src = open(os.path.join(HERE, 'gardenwalk.py')).read(); _src = _src[:_src.index("html = _page(")]
_ns = {}; _a = sys.argv; sys.argv = ['x', P]; exec(compile(_src, 'gardenwalk', 'exec'), _ns); sys.argv = _a
globals().update({k: v for k, v in _ns.items() if not k.startswith('__')})
F_D = "font-family:'Archivo',sans-serif;font-stretch:125%;letter-spacing:-.02em"
F_S = "font-family:'Instrument Serif',serif;font-weight:400"
F_B = "font-family:'Archivo',sans-serif"
BACK = '<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M20 12H5M11 6l-6 6 6 6"></path></svg>'
TICK = f'<svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.2 4.2L19 7"></path></svg>'
APPLE = '<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true" fill="currentColor"><path d="M16.37 12.6c-.02-2.2 1.8-3.26 1.88-3.31-1.02-1.5-2.62-1.7-3.19-1.73-1.36-.14-2.65.8-3.34.8-.69 0-1.75-.78-2.88-.76-1.48.02-2.85.86-3.61 2.19-1.54 2.67-.39 6.62 1.11 8.79.73 1.06 1.6 2.25 2.75 2.2 1.1-.04 1.52-.71 2.85-.71 1.33 0 1.71.71 2.88.69 1.19-.02 1.94-1.08 2.67-2.14.84-1.23 1.19-2.42 1.21-2.48-.03-.01-2.31-.89-2.33-3.54zM14.2 6.13c.61-.74 1.02-1.76.91-2.78-.88.04-1.94.58-2.57 1.32-.56.65-1.06 1.7-.93 2.7.98.08 1.98-.5 2.59-1.24z"></path></svg>'
GOOG = ('<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path fill="#4285F4" d="M22.56 12.25c0-.78-.07-1.53-.2-2.25H12v4.26h5.92c-.26 1.37-1.04 2.53-2.21 3.31v2.77h3.57c2.08-1.92 3.28-4.74 3.28-8.09z"></path>'
        '<path fill="#34A853" d="M12 23c2.97 0 5.46-.98 7.28-2.66l-3.57-2.77c-.98.66-2.23 1.06-3.71 1.06-2.86 0-5.29-1.93-6.16-4.53H2.18v2.84C3.99 20.53 7.7 23 12 23z"></path>'
        '<path fill="#FBBC05" d="M5.84 14.09c-.22-.66-.35-1.36-.35-2.09s.13-1.43.35-2.09V7.07H2.18C1.43 8.55 1 10.22 1 12s.43 3.45 1.18 4.93l2.85-2.22.81-.62z"></path>'
        '<path fill="#EA4335" d="M12 5.38c1.62 0 3.06.56 4.21 1.64l3.15-3.15C17.45 2.09 14.97 1 12 1 7.7 1 3.99 3.47 2.18 7.07l3.66 2.84c.87-2.6 3.3-4.53 6.16-4.53z"></path></svg>')
LOCK = '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" fill="none" stroke="#17142B" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><rect x="5" y="10.5" width="14" height="10" rx="2.5"></rect><path d="M8.5 10.5V8a3.5 3.5 0 0 1 7 0v2.5"></path></svg>'
STK = ('<defs><filter id="bkS" x="-30%" y="-30%" width="160%" height="160%"><feMorphology in="SourceAlpha" operator="dilate" radius="3" result="d"></feMorphology>'
       '<feFlood flood-color="#fff"></feFlood><feComposite in2="d" operator="in" result="w"></feComposite><feMerge><feMergeNode in="w"></feMergeNode><feMergeNode in="SourceGraphic"></feMergeNode></feMerge></filter></defs>')
def tile(size=132, check=False):
    badge = (f'<span style="position:absolute;right:-8px;bottom:-8px;width:44px;height:44px;border-radius:50%;background:{GRN if check else YEL};display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 4px {PAPER}">'
             + (TICK.replace('16', '22') if check else LOCK) + '</span>')
    return (f'<div aria-hidden="true" style="position:relative;width:{size}px;height:{size}px;border-radius:34px;'
            'background:radial-gradient(80% 60% at 0% 0%,#7FA0FF 0%,rgba(127,160,255,0) 60%),linear-gradient(170deg,#2445FF 0%,#3D63FF 50%,#5AA8FF 100%);box-shadow:0 14px 30px rgba(36,69,255,.25)">'
            f'<svg viewBox="0 0 132 132" width="{size}" height="{size}" style="position:absolute;inset:0">{STK}<g filter="url(#bkS)">{pinflower(66, 66, [40]*8, 15, "", 7)}</g></svg>{badge}</div>')
def row(label, val):
    return (f'<div style="position:relative;display:flex;align-items:center;gap:12px;min-height:54px;padding:8px 16px">'
            f'<span style="flex:1;{F_B};font-weight:600;font-size:16px">{label}</span><span style="{F_B};font-size:15px;color:#4A4560;text-align:right">{val}</span>'
            '<span style="position:absolute;left:16px;right:0;bottom:0;height:1px;background:rgba(23,20,43,.08)"></span></div>')
def tick(t):
    return (f'<div style="display:flex;align-items:center;gap:12px"><span style="width:26px;height:26px;border-radius:50%;background:{COB};display:flex;align-items:center;justify-content:center;flex:none">{TICK}</span>'
            f'<span style="{F_B};font-size:16px;line-height:1.35">{t}</span></div>')
BTN = f"all:unset;box-sizing:border-box;cursor:pointer;display:flex;align-items:center;justify-content:center;gap:10px;height:56px;border-radius:999px;{F_B};font-weight:700;font-size:17px"
HEAD = (f'<div style="position:absolute;left:16px;right:16px;top:18px;height:44px;display:flex;align-items:center;justify-content:space-between">'
        f'<a href="Settings.dc.html" aria-label="Back" style="width:44px;height:44px;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center;color:{INK}">{BACK}</a>'
        f'<span style="{F_B};font-weight:700;font-size:17px">Back up my year</span><span style="min-width:44px"></span></div>')
ASK = ('<sc-if value="{{ ask }}" hint-placeholder-val="{{ true }}">'
       f'<div style="position:absolute;left:24px;right:24px;top:92px;display:flex;flex-direction:column;gap:18px">{tile()}'
       f'<div style="display:flex;flex-direction:column;gap:8px"><span style="{F_B};font-weight:700;font-size:13px;letter-spacing:.06em;color:#4A4560">OPTIONAL</span>'
       f'<h1 style="margin:0;{F_D};font-weight:900;font-size:28px;line-height:1.05">Keep your year safe, even if you lose your phone.</h1>'
       f'<p style="margin:0;{F_S};font-size:20px;line-height:1.25">Your year already saves on this phone. Sign in to keep a private copy too, and bring it back on a new phone.</p></div>'
       f'<div style="display:flex;flex-direction:column;gap:12px">{tick("Only you can see it")}{tick("We never post, share or sell it")}{tick("Turn it off any time")}</div></div>'
       '<div style="position:absolute;left:20px;right:20px;bottom:24px;display:flex;flex-direction:column;gap:10px">'
       f'<button type="button" onClick="{{{{ apple }}}}" class="yb-btn" style="{BTN};background:#000;color:#fff">{APPLE}Continue with Apple</button>'
       f'<button type="button" onClick="{{{{ google }}}}" class="yb-btn" style="{BTN};background:#fff;color:{INK};box-shadow:inset 0 0 0 1.5px rgba(23,20,43,.18)">{GOOG}Continue with Google</button>'
       f'<a href="HomeC.dc.html" data-yb-bknot style="{F_B};font-weight:700;font-size:16px;color:{INK};text-decoration:none;text-align:center;min-height:44px;display:flex;align-items:center;justify-content:center">Not now</a>'
       f'<p style="margin:0;text-align:center;{F_B};font-size:13px;line-height:1.4;color:#4A4560">We only use your account to know it’s you. <a href="Privacy.dc.html" style="color:{COB};text-decoration:none">Privacy and data</a></p></div></sc-if>')
ON = ('<sc-if value="{{ isOn }}" hint-placeholder-val="{{ false }}">'
      f'<div style="position:absolute;left:20px;right:20px;top:92px;display:flex;flex-direction:column;gap:18px"><div style="padding:0 4px">{tile(108, True)}</div>'
      f'<div style="display:flex;flex-direction:column;gap:8px;padding:0 4px"><h1 style="margin:0;{F_D};font-weight:900;font-size:28px;line-height:1.05">Your year is backed up.</h1>'
      f'<p style="margin:0;{F_S};font-size:20px;line-height:1.25">It saves on this phone, and a private copy saves with your {{{{ who }}}} account.</p></div>'
      f'<div style="background:#fff;border-radius:22px;overflow:hidden">{row("Signed in with", "{{ who }}")}{row("Last backup", "{{ last }}")}{row("Backs up", "After each new seed")}</div>'
      f'<div style="display:flex;gap:12px;align-items:flex-start;background:rgba(36,69,255,.07);border-radius:18px;padding:14px 16px"><span style="{F_B};font-size:15px;line-height:1.4">New phone? Open Year in Bloom and sign in with the same account. Your seeds, recaps and hopes come back.</span></div></div>'
      '<div style="position:absolute;left:20px;right:20px;bottom:24px;display:flex;flex-direction:column;gap:6px">'
      f'<button type="button" onClick="{{{{ nowB }}}}" class="yb-btn" style="{BTN};background:{INK};color:#fff">{{{{ nowTxt }}}}</button>'
      f'<button type="button" onClick="{{{{ offOpen }}}}" style="all:unset;cursor:pointer;text-align:center;min-height:44px;{F_B};font-weight:700;font-size:16px;color:#C2185B">Turn off backup</button></div></sc-if>')
def sheet(cond, label, title, body, yes, yesFn, no, noFn, danger=False):
    return (f'<sc-if value="{{{{ {cond} }}}}" hint-placeholder-val="{{{{ false }}}}"><div style="position:absolute;inset:0;background:rgba(23,20,43,.45)" onClick="{{{{ {noFn} }}}}"></div>'
            f'<div role="dialog" aria-label="{label}" class="yb-rise" style="position:absolute;left:0;right:0;bottom:0;background:{PAPER};border-radius:28px 28px 0 0;padding:22px 22px 26px;display:flex;flex-direction:column;gap:12px">'
            f'<span style="align-self:center;width:40px;height:5px;border-radius:3px;background:rgba(23,20,43,.18)"></span>'
            + (f'<span style="align-self:flex-start;{F_B};font-weight:700;font-size:12px;letter-spacing:.06em;color:#4A4560;background:rgba(23,20,43,.07);border-radius:999px;padding:4px 10px">PRETEND SIGN-IN · TEST ONLY</span>' if not danger else '')
            + f'<h2 style="margin:0;{F_D};font-weight:900;font-size:24px;line-height:1.1">{title}</h2><p style="margin:0;{F_B};font-size:16px;line-height:1.45">{body}</p>'
            f'<button type="button" onClick="{{{{ {yesFn} }}}}" class="yb-btn" style="{BTN};margin-top:4px;background:{"#C2185B" if danger else INK};color:#fff">{yes}</button>'
            f'<button type="button" onClick="{{{{ {noFn} }}}}" style="all:unset;cursor:pointer;text-align:center;min-height:44px;{F_B};font-weight:700;font-size:16px;color:{INK}">{no}</button></div></sc-if>')
SHEETS = (sheet('sheet', 'Pretend sign-in', 'Continue with {{ sheetWho }}?', '{{ sheetLine }}', 'Continue', 'confirm', 'Cancel', 'cancel')
          + sheet('offAsk', 'Turn off backup', 'Turn off backup?', 'Your year stays on this phone. We delete the backup copy from our side.', 'Turn off', 'offDo', 'Keep it on', 'offKeep', True))
TOAST = ('<sc-if value="{{ toast }}" hint-placeholder-val="{{ false }}"><div class="yb-pop" style="position:absolute;left:50%;top:76px;transform:translateX(-50%);background:'
         f'{INK};color:#fff;border-radius:999px;padding:10px 18px;{F_B};font-weight:700;font-size:15px;white-space:nowrap">✓ {{{{ toastTxt }}}}</div></sc-if>')
body = f'<div data-yb-signin style="width:390px;height:844px;position:relative;overflow:hidden;background:{PAPER};color:{INK}">{HEAD}{ASK}{ON}{TOAST}{SHEETS}</div>'
JS = ("renderVals(){const s=this.state||{};const set=(o)=>this.setState(o);\n"
      "const G=(typeof YIB!=='undefined'&&YIB&&YIB.live)?YIB:null;\n"
      "const on=G?(G.backup||''):(s.on||'');const W={apple:'Apple',google:'Google'};\n"
      "const L={apple:'In the real app, Apple asks you to confirm here with Face ID or your password. Year in Bloom only gets a private ID to know it’s you, and you can hide your email.',google:'In the real app, Google asks you to pick your account here. Year in Bloom only gets your name and email to know it’s you.'};\n"
      "const flash=(t)=>{set({toast:t});clearTimeout(this.__t);this.__t=setTimeout(()=>set({toast:''}),1800)};\n"
      "return {ask:!on,isOn:!!on,who:W[on]||'',last:(G&&G.backupAt)||s.at||'Just now',sheet:!!s.sheet,sheetWho:W[s.sheet]||'',sheetLine:L[s.sheet]||'',offAsk:!!s.offAsk,\n"
      "toast:!!s.toast,toastTxt:s.toast||'',nowTxt:'Back up now',\n"
      "apple:()=>set({sheet:'apple'}),google:()=>set({sheet:'google'}),cancel:()=>set({sheet:''}),\n"
      "confirm:()=>{const w=s.sheet;if(G){G.backup=w;G.backupAt='Just now'}set({sheet:'',on:w,at:'Just now'});flash('Backed up')},\n"
      "nowB:()=>{if(G)G.backupAt='Just now';set({at:'Just now'});flash('Backed up just now')},\n"
      "offOpen:()=>set({offAsk:true}),offKeep:()=>set({offAsk:false}),\n"
      "offDo:()=>{if(G){G.backup='';G.backupAt=''}set({offAsk:false,on:'',at:''});flash('Backup off')}};}")
open(P + 'BackupSignIn.dc.html', 'w', encoding='utf-8').write(_page('Back up my year', body, logic=JS))

# Home with the gentle ask after the 10th seed (canvas board; the click-through injects the same card)
CARD = (f'<div data-yb="nudge" data-yb-bkcard style="display:flex;flex-direction:column;gap:12px;border-radius:20px;padding:16px;color:#fff;'
        'background:radial-gradient(80% 70% at 0% 0%,#7FA0FF 0%,rgba(127,160,255,0) 60%),linear-gradient(170deg,#2445FF 0%,#3D63FF 55%,#5AA8FF 100%)">'
        f'<span style="display:flex;flex-direction:column;gap:3px"><span style="{F_B};font-weight:800;font-size:17px">10 seeds planted.</span>'
        f'<span style="{F_B};font-size:15px;line-height:1.35">Want a private backup, in case you lose your phone? It’s optional.</span></span>'
        f'<span style="display:flex;justify-content:flex-end;align-items:center;gap:4px"><a href="#" data-yb="bk-off" style="height:44px;display:flex;align-items:center;padding:0 12px;{F_B};font-weight:600;font-size:15px;color:#fff;text-decoration:none">Not now</a>'
        f'<a href="BackupSignIn.dc.html" data-yb="bk-yes" style="height:40px;display:flex;align-items:center;padding:0 16px;border-radius:999px;background:#fff;color:{INK};{F_B};font-weight:700;font-size:15px;text-decoration:none">Back up</a></span></div>')
open(os.path.join(HERE, 'signin_card.html'), 'w').write(CARD)
h = open(P + 'HomeC.dc.html').read()
k = h.index('>Lately</h2>'); k = h.rindex('<div style="display:flex;justify-content:space-between;align-items:baseline">', 0, k)
h = h[:k] + CARD + h[k:]
h = h.replace('<title>', '<title>Ask after 10 seeds: ', 1)
open(P + 'BackupNudge.dc.html', 'w', encoding='utf-8').write(h)

# Settings row "Back up my year", above Keep a copy
s = open(P + 'Settings.dc.html').read()
if 'data-yb-signinrow' not in s:
    anchor = '<div style="position:relative"><a href="Backup.dc.html"'
    assert anchor in s
    rowh = ('<div style="position:relative" data-yb-signinrow><a href="BackupSignIn.dc.html" style="display:flex;align-items:center;gap:12px;min-height:54px;padding:8px 14px 8px 16px;text-decoration:none;color:#17142B">'
            f'<span style="flex:1;display:flex;flex-direction:column;gap:1px"><span style="{F_B};font-weight:600;font-size:16px">Back up my year</span><span style="{F_B};font-size:13px;color:#4A4560">Optional, with Apple or Google</span></span>'
            f'<span data-yb-signinval style="{F_B};font-size:15px;color:#4A4560">Off</span><span style="color:#4A4560"><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12h15M13 6l6 6-6 6"></path></svg></span></a>'
            '<span style="position:absolute;left:16px;right:0;bottom:0;height:1px;background:rgba(23,20,43,.08)"></span></div>')
    s = s.replace(anchor, rowh + anchor, 1)
    open(P + 'Settings.dc.html', 'w', encoding='utf-8').write(s)

cj = json.load(open(P + 'canvas.json'))
cj['boards']['BackupSignIn.dc.html'] = {'h': 844, 'w': 390, 'is_interactive': True, 'x': 3290, 'y': 8750, 'title': 'Option: Back up my year (sign in with Apple or Google, mock only; no login stays the default)'}
cj['boards']['BackupNudge.dc.html'] = {'h': 844, 'w': 390, 'is_interactive': True, 'x': 3760, 'y': 8750, 'title': 'Option: the gentle ask after the 10th seed'}
o = cj.setdefault('order', [])
for b in ('BackupSignIn.dc.html', 'BackupNudge.dc.html'):
    if b not in o: o.insert(o.index('Nudges.dc.html') + 1 if 'Nudges.dc.html' in o else len(o), b)
json.dump(cj, open(P + 'canvas.json', 'w'), ensure_ascii=False)
print('signin ok')
