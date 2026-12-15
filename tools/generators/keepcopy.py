"""Backup you can trust (test round 3: all five testers). Idempotent.
- Backup board rewritten as "Keep a copy": where the year lives, last copy (dot + word), Save a copy,
  monthly reminder switch, Restore with a preview before it replaces anything, iPhone Home Screen tip.
  Prototype: G.lastCopy (set on save), read by Settings and LetterSeal.
- Settings row "Download my year" -> "Keep a copy".
- LetterSeal: "Keep a copy of your year?" row after sealing; sealed line says it can't be opened early.
- Privacy/HowItWorks wording untouched.
"""
import sys, os, re
D = sys.argv[1]
A = "font-family:'Archivo',sans-serif"
H = "font-family:'Archivo',sans-serif;font-stretch:125%;font-weight:900;letter-spacing:-.02em"
BACK = ('<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" '
        'stroke-linecap="round" stroke-linejoin="round"><path d="M20 12H5M11 6l-6 6 6 6"></path></svg>')
ARROW = ('<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" '
         'stroke-linecap="round" stroke-linejoin="round"><path d="M4 12h15M13 6l6 6-6 6"></path></svg>')

p = os.path.join(D, 'Backup.dc.html'); t = open(p).read()
if 'data-yb-keepcopy' not in t:
    head = t[:t.index('<div style="width:390px;height:844px')]
    head = re.sub(r'<title>[^<]*</title>', '<title>Settings, keep a copy</title>', head, count=1)
    body = (
        '<div data-yb-keepcopy="1" style="width:390px;height:844px;position:relative;overflow:hidden;background:#FAF7F0;color:#17142B">'
        '<div style="position:absolute;left:16px;right:16px;top:18px;height:44px;display:flex;align-items:center;justify-content:space-between">'
        f'<a href="Settings.dc.html" aria-label="Back" style="width:44px;height:44px;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center;color:#17142B">{BACK}</a>'
        f'<span style="{A};font-weight:700;font-size:17px">Keep a copy</span><span style="min-width:44px"></span></div>'
        '<div style="position:absolute;left:20px;right:20px;top:80px;display:flex;flex-direction:column;gap:14px">'
        f'<div style="display:flex;flex-direction:column;gap:8px;padding:0 4px"><div style="{H};font-size:23px;line-height:1.1">Your year lives on this phone</div>'
        f'<div style="{A};font-size:16px;line-height:1.45">Nothing goes to a server, so no one else can read it. Keep a copy in case you lose or change your phone.</div></div>'
        # status
        '<div style="display:flex;align-items:center;gap:12px;background:#fff;border-radius:20px;padding:14px 16px">'
        '<span aria-hidden="true" style="width:12px;height:12px;border-radius:50%;flex:none;background:{{ dot }}"></span>'
        f'<span style="flex:1;display:flex;flex-direction:column;gap:2px"><span style="{A};font-size:14px;color:#4A4560">Last copy</span>'
        f'<span style="{A};font-weight:800;font-size:18px">{{{{ status }}}}</span></span>'
        f'<span style="{A};font-size:14px;color:#4A4560;text-align:right;max-width:140px">{{{{ statusSub }}}}</span></div>'
        # save
        '<sc-if value="{{ notRestore }}" hint-placeholder-val="{{ true }}">'
        f'<button type="button" class="yb-btn" onClick="{{{{ save }}}}" style="all:unset;cursor:pointer;display:block;text-align:center;background:#17142B;color:#fff;{A};font-weight:700;font-size:18px;padding:18px;border-radius:999px">Save a copy</button>'
        f'<div style="{A};font-size:15px;line-height:1.4;color:#4A4560;text-align:center;margin-top:-4px">Send it to Files, email, or WhatsApp it to yourself.</div>'
        # rows
        '<div style="background:#fff;border-radius:22px;overflow:hidden">'
        '<button type="button" onClick="{{ toggle }}" role="switch" aria-checked="{{ remind }}" style="all:unset;cursor:pointer;box-sizing:border-box;width:100%;position:relative;display:flex;align-items:center;gap:12px;min-height:60px;padding:8px 16px">'
        f'<span style="flex:1;display:flex;flex-direction:column;gap:1px"><span style="{A};font-weight:600;font-size:16px">Remind me each month</span><span style="{A};font-size:14px;color:#4A4560">Only if there\'s something new to save</span></span>'
        '<span aria-hidden="true" style="width:50px;height:30px;border-radius:999px;background:{{ track }};position:relative;flex:none;transition:background .2s"><span style="position:absolute;top:3px;left:{{ knob }};width:24px;height:24px;border-radius:50%;background:#fff;box-shadow:0 1px 3px rgba(0,0,0,.2);transition:left .2s"></span></span>'
        '<span style="position:absolute;left:16px;right:0;bottom:0;height:1px;background:rgba(23,20,43,.08)"></span></button>'
        '<button type="button" onClick="{{ openRestore }}" style="all:unset;cursor:pointer;box-sizing:border-box;width:100%;display:flex;align-items:center;gap:12px;min-height:60px;padding:8px 16px">'
        f'<span style="flex:1;display:flex;flex-direction:column;gap:1px"><span style="{A};font-weight:600;font-size:16px">Restore from a copy</span><span style="{A};font-size:14px;color:#4A4560">You\'ll see what\'s in it first</span></span>'
        f'<span style="color:#4A4560">{ARROW}</span></button></div>'
        '</sc-if>'
        # restore preview
        '<sc-if value="{{ restoreOpen }}" hint-placeholder-val="{{ false }}"><div class="yb-pop" style="display:flex;flex-direction:column;gap:12px;background:#fff;border-radius:22px;padding:18px">'
        f'<span style="{A};font-size:14px;color:#4A4560">Found a copy</span>'
        f'<span style="{H};font-size:21px;line-height:1.15">Saved on 2 Dec</span>'
        f'<span style="{A};font-size:16px;line-height:1.45">2026: 24 seeds, 9 petals, letter sealed<br>2025: recap and card</span>'
        f'<span style="{A};font-size:15px;line-height:1.4;color:#4A4560">This replaces what\'s on this phone now.</span>'
        '<div style="display:flex;gap:10px;margin-top:2px">'
        f'<button type="button" onClick="{{{{ cancel }}}}" style="all:unset;cursor:pointer;flex:1;text-align:center;{A};font-weight:700;font-size:17px;padding:15px;border-radius:999px;box-shadow:inset 0 0 0 1.5px rgba(23,20,43,.16)">Cancel</button>'
        f'<button type="button" onClick="{{{{ doRestore }}}}" style="all:unset;cursor:pointer;flex:1;text-align:center;background:#17142B;color:#fff;{A};font-weight:700;font-size:17px;padding:15px;border-radius:999px">Restore</button></div></div></sc-if>'
        # tip
        '<div style="display:flex;gap:12px;align-items:flex-start;background:rgba(36,69,255,.07);border-radius:18px;padding:14px 16px">'
        f'<span aria-hidden="true" style="flex:none;width:26px;height:26px;border-radius:50%;background:#2445FF;color:#fff;display:flex;align-items:center;justify-content:center;{A};font-weight:800;font-size:15px">i</span>'
        f'<span style="{A};font-size:15px;line-height:1.4"><b>On an iPhone?</b> Add Year in Bloom to your Home Screen (Share, then Add to Home Screen). Safari then keeps your year safe.</span></div>'
        '</div>'
        # toast
        '<sc-if value="{{ toast }}" hint-placeholder-val="{{ false }}"><div class="yb-pop" role="status" style="position:absolute;left:50%;transform:translateX(-50%);bottom:40px;display:flex;align-items:center;gap:8px;background:#17142B;color:#fff;border-radius:999px;padding:12px 20px;white-space:nowrap;'
        f'{A};font-weight:700;font-size:15px">✓ {{{{ toastTxt }}}}</div></sc-if>'
        '</div>\n</x-dc>\n'
        '<script type="text/x-dc" data-dc-script data-props=\'{"$preview": {"width": 390, "height": 844}}\'>\n'
        'class Component extends DCLogic {\n'
        "renderVals(){const s=this.state||{};const G=(typeof YIB!=='undefined'&&YIB&&YIB.live)?YIB:null;"
        "const last=G?(G.lastCopy||''):'2 Dec';const has=!!last;const today=G?(G.today||''):'';"
        "const on=s.remind===undefined?true:s.remind;"
        "return {dot:has?'#18B26B':'#FF9A3C',status:has?(last===today?'Today':last):'Not saved yet',"
        "statusSub:G?(has?'Keep it somewhere safe':'Only on this phone'):'24 seeds, 2 years',"
        "save:()=>{if(G)G.lastCopy=G.today||'Today';this.setState({toast:'Copy saved',restore:false})},"
        "notRestore:!s.restore,restoreOpen:!!s.restore,openRestore:()=>this.setState({restore:true,toast:''}),"
        "cancel:()=>this.setState({restore:false}),doRestore:()=>this.setState({restore:false,toast:'Restored. Welcome back.'}),"
        "toast:!!s.toast,toastTxt:s.toast||'',remind:on,toggle:()=>this.setState({remind:!on}),"
        "track:on?'#18B26B':'#D9D5E2',knob:on?'23px':'3px'};}\n"
        '}\n</script>\n</body>\n</html>\n')
    open(p, 'w').write(head + '<x-dc>\n' + head.split('<x-dc>')[1] if False else head + body)
    print('Backup: keep a copy')
else:
    print('Backup already')

# Settings row
p = os.path.join(D, 'Settings.dc.html'); t = open(p).read()
if '>Keep a copy<' not in t:
    t = t.replace('font-size:16px">Download my year</span>', 'font-size:16px">Keep a copy</span>', 1)
    assert '>Keep a copy<' in t
    open(p, 'w').write(t); print('Settings: keep a copy')

# LetterSeal ask + plain "can't open early"
p = os.path.join(D, 'LetterSeal.dc.html'); t = open(p).read()
if 'data-yb-copyask' not in t:
    t = t.replace('{{ inside }} It opens at your 2027 wrap.', "{{ inside }} You can't open it till your 2027 wrap.")
    ROW = ('<sc-if value="{{ askCopy }}" hint-placeholder-val="{{ true }}"><div data-yb-copyask="1" class="ls-text" style="position:absolute;left:24px;right:24px;bottom:118px;display:flex;align-items:center;gap:10px;background:rgba(255,255,255,.82);border-radius:20px;padding:10px 10px 10px 18px">'
           f'<span style="flex:1;display:flex;flex-direction:column;gap:1px"><span style="{A};font-weight:700;font-size:16px">Keep a copy of your year?</span><span style="{A};font-size:14px;color:#4A4560">{{{{ copySub }}}}</span></span>'
           f'<sc-if value="{{{{ copyTodo }}}}" hint-placeholder-val="{{{{ true }}}}"><button type="button" onClick="{{{{ saveCopy }}}}" style="all:unset;cursor:pointer;flex:none;height:44px;display:flex;align-items:center;padding:0 16px;border-radius:999px;background:#2445FF;color:#fff;{A};font-weight:700;font-size:15px">Save a copy</button></sc-if>'
           f'<sc-if value="{{{{ copyDone }}}}" hint-placeholder-val="{{{{ false }}}}"><span style="flex:none;{A};font-weight:700;font-size:15px;color:#18B26B;padding-right:8px">✓ Saved</span></sc-if></div></sc-if>')
    anchor = '<a href="RecapDone.dc.html" class="yb-btn ls-text"'
    assert t.count(anchor) == 1
    t = t.replace(anchor, ROW + anchor)
    old = "return {preview:lt||'Your hopes for 2027, kept safe.',inside:inside};"
    assert old in t
    t = t.replace(old, "const s=this.state||{};const done=G?(!!G.lastCopy&&!!s.copied):!!s.copied;"
                       "return {preview:lt||'Your hopes for 2027, kept safe.',inside:inside,askCopy:G?(!G.lastCopy||!!s.copied):true,"
                       "copyTodo:!done,copyDone:done,copySub:done?'Saved today. Find it in Settings.':'It only lives on this phone.',"
                       "saveCopy:()=>{if(G)G.lastCopy=G.today||'Today';this.setState({copied:true})}};")
    open(p, 'w').write(t); print('LetterSeal: copy ask')
