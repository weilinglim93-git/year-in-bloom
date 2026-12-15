"""After any score, "Why this number?" opens a sheet with a free note (In your own words);
low scores (4 or below) also keep the quick chips. Also fixes the seeds card showing blank
(old hasSeeds/noSeeds keys overrode the arch ones). Boards: WheelCheckIn, DecWheel, DecWheelNew.
Run after archpass. Idempotent."""
import sys, os
D = sys.argv[1]
A = "font-family:'Archivo',sans-serif"
def one(t, a, b):
    assert t.count(a) == 1, (a[:60], t.count(a)); return t.replace(a, b)
TA = ('<textarea rows="3" aria-label="Why this number" value="{{ noteT }}" onChange="{{ noteType }}" placeholder="In your own words" '
      f'style="all:unset;box-sizing:border-box;width:100%;min-height:84px;border-radius:16px;background:#fff;padding:12px 14px;{A};font-size:16px;line-height:1.4;color:#17142B;box-shadow:inset 0 0 0 1px #E6E1EF;white-space:pre-wrap"></textarea>')
for b in ('WheelCheckIn', 'DecWheel', 'DecWheelNew'):
    p = os.path.join(D, b + '.dc.html'); t = open(p).read()
    if 'data-yb-note' in t: print(b, 'already'); continue
    t = one(t, "noSeeds:cur.s.length===0,hasSeeds:cur.s.length>0", "noSeeds:SO3.length===0,hasSeeds:SO3.length>0")
    t = one(t, '<sc-if value="{{ low }}" hint-placeholder-val="{{ false }}"><div style="position:absolute;left:0;right:0;top:450px;',
               '<sc-if value="{{ has }}" hint-placeholder-val="{{ false }}"><div data-yb-note="1" style="position:absolute;left:0;right:0;top:450px;')
    t = one(t, 'height:30px;max-width:190px;padding:0 14px;', 'height:30px;max-width:230px;padding:0 14px;')
    t = one(t, 'aria-label="Want to say why?"', 'aria-label="Why this number?"')
    t = one(t, '>Want to say why?</span>', '>{{ whyTitle }}</span>')
    t = one(t, 'Optional. Pick any that fit.</span></div>', 'Optional. A few words is enough.</span></div>' + TA)
    t = one(t, '<div style="display:grid;grid-template-columns:1fr 1fr;gap:8px"><sc-for list="{{ whys }}"',
               f'<sc-if value="{{{{ low }}}}" hint-placeholder-val="{{{{ false }}}}"><span style="{A};font-weight:600;font-size:13px;color:rgba(23,20,43,.55)">Or tap any that fit</span><div style="display:grid;grid-template-columns:1fr 1fr;gap:8px"><sc-for list="{{{{ whys }}}}"')
    i = t.index('<sc-for list="{{ whys }}"'); j = t.index('</sc-for></div>', i) + len('</sc-for></div>')
    t = t[:j] + '</sc-if>' + t[j:]
    t = one(t, "const DP=", "const NT=s.nt||(G?(G.notes||{}):{});const nT=NT[cur.k]||'';const DP=")
    t = one(t, "whyLabel:wl.length?('✓ '+wl.join(', ')):'Want to say why?',sheetOpen:!!s.ws&&v>0&&v<=4,",
               "whyLabel:nT.trim()?('✓ '+nT.trim()):(wl.length?('✓ '+wl.join(', ')):'✎ Why this number?'),sheetOpen:!!s.ws&&v>0,"
               "whyTitle:v?('Why a '+v+'?'):'Why this number?',noteT:nT,"
               "noteType:(e)=>{const n=Object.assign({},this._nt||NT,{[cur.k]:e.target.value});this._nt=n;if(G)G.notes=n;},")
    t = one(t, "closeSheet:()=>this.setState({ws:false})", "closeSheet:()=>{const n=this._nt||NT;this._nt=null;this.setState({ws:false,nt:n});}")
    open(p, 'w').write(t); print(b, ': note added')
