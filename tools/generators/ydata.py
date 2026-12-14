"""Shared data for the 15 Dec review rebuild: one feelings list, sample petals/seeds/scores, the G (prototype state) helper."""
import json
from app import COLS, AREAS, WSEED

# ONE feelings list (wrap words + Edit seed feelings), grouped
FEEL = [('The highs', '#FF4FB0', ['Joyful', 'Proud', 'Grateful', 'Loved', 'Brave', 'Calm', 'Hopeful', 'Excited', 'Full']),
        ('The lows', '#4CC2FF', ['Tired', 'Stressed', 'Sad', 'Lonely', 'Anxious', 'Stuck', 'Heavy', 'Lost', 'Grieving']),
        ('The in-betweens', '#B69CFF', ['Tender', 'Bittersweet', 'Changing', 'Growing', 'Quiet', 'Slow', 'Unsure', 'Mixed', 'Restless'])]
SAMPLE = [{'k': k, 'n': n, 'c': COLS[k], 's': WSEED[k]} for k, n in AREAS]
SCORES = {'love': 7, 'family': 9, 'friends': 8, 'health': 4, 'work': 6, 'money': 3, 'growth': 7, 'fun': 8, 'makan': 9}
LAST = {'love': 6, 'family': 8, 'friends': 6, 'health': 5, 'work': 4, 'money': 4, 'growth': 5, 'fun': 7, 'makan': 8}
WHY = ['Out of my hands', 'Timing', 'Energy', 'People', 'Other priorities', 'By choice']
G = "const G=(typeof YIB!=='undefined'&&YIB&&YIB.live)?YIB:null;"
# petals from G (with their own seeds) or the sample
PETS = ("const SAMPLE=%s;const A=(G&&G.petals&&G.petals.length)?G.petals.map(p=>Object.assign({},p,{s:(G.seeds||[]).filter(x=>x.k===p.k).map(x=>x.t)})):SAMPLE;" % json.dumps(SAMPLE))
# weather label for a 1-10 score
WX = "const WXN=(v)=>v<=2?'Stormy':v<=4?'Rainy':v<=6?'Cloudy':v<=8?'Sunny':'Rainbow';"
# petal shapes and the joined shape (viewBox 0 0 200 200, centre 100,100)
SHAPE = """const LEN=(v)=>26+v*6.3;
const PET=(A,sc,sel,ghost)=>A.map((a,j)=>{const v=sc[a.k];const L=v?LEN(v):(ghost?62:40);const on=!!v;return {t:'rotate('+(j*360/A.length).toFixed(2)+' 100 100)',d:soft(100,100-L-5,Math.min(13,6+L*.09)),fill:on?a.c:(ghost?'none':a.c),fo:on?(sel===undefined||sel<0||j===sel?.92:.55):(ghost?0:(j===sel?.45:.18)),st:ghost&&!on?a.c:'#17142B',sw:ghost&&!on?1.6:(j===sel?2.5:0),dash:ghost&&!on?'3 4':'0'};});
const POLY=(A,sc)=>{const pts=[];A.forEach((a,j)=>{const v=sc[a.k];if(!v)return;const R=LEN(v)+5;const th=j*2*Math.PI/A.length;pts.push((100+R*Math.sin(th)).toFixed(1)+','+(100-R*Math.cos(th)).toFixed(1));});return pts.length>=3?pts.join(' '):'';};"""
from plant import SOFT_JS
JS = G + WX + SOFT_JS + SHAPE

FLOWER = '''<svg viewBox="-6 -6 212 212" role="img" aria-label="{label}" style="width:{w}px;height:{w}px;overflow:visible"><sc-for list="{{{{ {pk} }}}}" as="p" hint-placeholder-count="9"><path d="{{{{ p.d }}}}" transform="{{{{ p.t }}}}" fill="{{{{ p.fill }}}}" fill-opacity="{{{{ p.fo }}}}" stroke="{{{{ p.st }}}}" stroke-width="{{{{ p.sw }}}}" stroke-dasharray="{{{{ p.dash }}}}"></path></sc-for>{extra}<polygon points="{{{{ {poly} }}}}" fill="rgba(255,255,255,.18)" stroke="#17142B" stroke-width="2" stroke-linejoin="round"></polygon><circle cx="100" cy="100" r="11" fill="#FFE14D" stroke="#17142B" stroke-width="1.5"></circle></svg>'''
def flower(w=220, pk='petals', poly='poly', label='Your Wheel of Life', extra=''):
    return FLOWER.format(w=w, pk=pk, poly=poly, label=label, extra=extra)
