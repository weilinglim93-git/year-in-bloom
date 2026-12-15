"""Roomy "Why a 10?" note right on the scoring page (her ask: more space than the pill + sheet).
Once a number is picked, the seeds card area becomes a note box (In your own words); "Your seeds (n)"
flips back to the seeds, "✎ Back to my note" returns. Low scores (4 or below) get the quick chips
as one swipeable row above the box. Boards: WheelCheckIn, DecWheel, DecWheelNew. Run after notepass."""
import sys, os
D = sys.argv[1]
A = "font-family:'Archivo',sans-serif"
def one(t, a, b):
    assert t.count(a) == 1, (a[:70], t.count(a)); return t.replace(a, b)
PILL = (f'style="all:unset;cursor:pointer;height:30px;padding:0 14px;border-radius:999px;box-shadow:inset 0 0 0 1.5px #2445FF;color:#2445FF;'
        f'background:rgba(255,255,255,.7);{A};font-weight:700;font-size:13px;white-space:nowrap;display:flex;align-items:center"')
NOTE = ('<sc-if value="{{ showNote }}" hint-placeholder-val="{{ false }}"><div data-yb-notebox="1">'
        f'<div style="position:absolute;left:20px;right:20px;top:486px;height:32px;display:flex;align-items:center;justify-content:space-between">'
        f"<span style=\"font-family:'Instrument Serif',serif;font-style:italic;font-size:24px;line-height:1\">{{{{ whyTitle }}}}</span>"
        f'<sc-if value="{{{{ hasSeeds }}}}" hint-placeholder-val="{{{{ true }}}}"><button type="button" onClick="{{{{ toSeeds }}}}" style="all:unset;cursor:pointer;{A};font-weight:600;font-size:13px;color:#2445FF;padding:8px 0">{{{{ seedsLink }}}}</button></sc-if></div>'
        f'<sc-if value="{{{{ low }}}}" hint-placeholder-val="{{{{ false }}}}"><div style="position:absolute;left:0;right:0;top:524px;height:34px;display:flex;gap:6px;overflow-x:auto;padding:0 20px;box-sizing:border-box">'
        f'<sc-for list="{{{{ whys }}}}" as="w" hint-placeholder-count="6"><button type="button" onClick="{{{{ w.t }}}}" style="all:unset;cursor:pointer;flex:none;height:34px;padding:0 14px;border-radius:999px;display:flex;align-items:center;{A};font-size:14px;{{{{ w.st }}}}">{{{{ w.n }}}}</button></sc-for></div></sc-if>'
        f'<textarea aria-label="Why this number" value="{{{{ noteT }}}}" onChange="{{{{ noteType }}}}" placeholder="In your own words" '
        f'style="all:unset;position:absolute;left:20px;right:20px;top:{{{{ boxTop }}}};height:{{{{ boxH }}}};box-sizing:border-box;border-radius:20px;background:#fff;padding:14px 16px;{A};font-size:16px;line-height:1.45;color:#17142B;box-shadow:0 4px 14px rgba(23,20,43,.06);white-space:pre-wrap;overflow-y:auto"></textarea>'
        '</div></sc-if>')
for b in ('WheelCheckIn', 'DecWheel', 'DecWheelNew'):
    p = os.path.join(D, b + '.dc.html'); t = open(p).read()
    if 'data-yb-notebox' in t: print(b, 'already'); continue
    # pill now only brings you back to the note when you peek at seeds
    a = t.index('<sc-if value="{{ has }}" hint-placeholder-val="{{ false }}"><div data-yb-note="1"'); z = t.index('</sc-if>', a) + 8
    t = t[:a] + ('<sc-if value="{{ backPill }}" hint-placeholder-val="{{ false }}"><div data-yb-note="1" style="position:absolute;left:0;right:0;top:450px;display:flex;justify-content:center">'
                 f'<button type="button" onClick="{{{{ toNote }}}}" {PILL}>✎ Back to my note</button></div></sc-if>') + t[z:]
    a = t.index('<div style="position:absolute;left:20px;right:20px;top:492px;'); z = t.index('<div style="position:absolute;left:24px;right:24px;top:668px;', a)
    t = t[:a] + '<sc-if value="{{ showSeeds }}" hint-placeholder-val="{{ true }}">' + t[a:z] + '</sc-if>' + NOTE + t[z:]
    t = one(t, "const NT=s.nt||(G?(G.notes||{}):{});", "const NT=this._nt||s.nt||(G?(G.notes||{}):{});")
    t = one(t, "whyTitle:v?('Why a '+v+'?'):'Why this number?',",
               "whyTitle:v?('Why '+(v===8?'an ':'a ')+v+'?'):'Why this number?',"
               "showNote:!!v&&s.ss!==cur.k,showSeeds:!v||s.ss===cur.k,backPill:!!v&&s.ss===cur.k,"
               "toSeeds:()=>this.setState({ss:cur.k}),toNote:()=>this.setState({ss:null}),"
               "seedsLink:'Your seeds ('+SO.length+')',boxTop:(v>0&&v<=4)?'566px':'524px',boxH:(v>0&&v<=4)?'92px':'134px',")
    open(p, 'w').write(t); print(b, ': note box')
