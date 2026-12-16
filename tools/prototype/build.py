# Builds the click-through (docs/index.html) from the design boards.
# Usage: python3 tools/prototype/build.py [boards_dir/] [out.html]
import json, re, base64, sys, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
GEN = os.path.join(ROOT, 'tools', 'generators')
sys.path.insert(0, GEN)
P = os.path.join(ROOT, 'design', 'assets') + '/'
D = sys.argv[1] if len(sys.argv)>1 else os.path.join(ROOT, 'design', 'boards') + '/'
B = ['WelcomeB','Name','Petals','PetalReveal','DecWelcome','NameDec','JanWelcome','NameJan','HomeEmpty','HomeC','HomeSaved','HomeJune','CaptureA','SeedsEmpty','Seeds','SeedsSearch','SeedEdit','SeedDate','SeedDelete','WheelEmpty','Wheel','WheelPetal','WheelAreas','WheelIntro','WheelCheckIn','WheelReflect','Questions','YearTypeReveal','DecHome','DecWords','DecMoments','DecMomentsNew','DecPetals','DecWheel','DecPrompts','PlantIntro','PlantHopes','DecAhead','LetterSeal','MyHopes','RecapA','RecapShare','RecapDone','JanHome','NewYearHome','PastYears','RecapTab','DecHomeNew','DecWheelNew','JanHomeNew','PastYearsNew','Settings','Nudges','Appearance','Backup','Privacy','PrivacyClear','Help','HowItWorks','MyYear','SplashFirst','RecapLoading','YearGlance','GardenJourney','GardenCards','BackupSignIn']
canvas = json.load(open(D + 'canvas.json'))['boards']
boards = {}
for b in B:
    s = open(D + f'{b}.dc.html').read()
    x = s[s.index('<x-dc>') + 6:s.index('</x-dc>')]
    hel = re.search(r'<helmet>(.*?)</helmet>', x, re.S).group(1)
    tpl = re.sub(r'<helmet>.*?</helmet>', '', x, flags=re.S).strip()
    style = ''.join(re.findall(r'<style>(.*?)</style>', hel, re.S)).replace('body{', '.scr{')
    m = re.search(r'<script type="text/x-dc"[^>]*data-props=\'([^\']*)\'[^>]*>(.*?)</script>', s, re.S)
    props = {}
    if m:
        for k, v in json.loads(m.group(1)).items():
            if isinstance(v, dict) and 'default' in v: props[k] = v['default']
        logic = m.group(2).strip()
    else:
        logic = 'class Component extends DCLogic { renderVals(){ return {}; } }'
    boards[b] = dict(title=canvas.get(b + '.dc.html', {}).get('title', b), tpl=tpl, style=style, logic=logic, props=props)
_cwd = os.getcwd(); os.makedirs(os.path.join(GEN, 'out', 'project'), exist_ok=True); os.chdir(GEN)
import ydata  # importing the generators also writes their boards to tools/generators/out/
os.chdir(_cwd)
order=['Penang food trip','Said yes to the new role','Ah Ma’s 90th birthday','Tough week, still standing','Supper with the old gang']
MON={'Penang food trip':'Oct','Said yes to the new role':'Sep','Ah Ma’s 90th birthday':'Aug','Tough week, still standing':'Jul','Supper with the old gang':'Aug'}
seeds=[]
for p in ydata.SAMPLE:
    for t in p['s']: seeds.append({'t':t,'k':p['k'],'m':MON.get(t,''),'when':''})
seeds.sort(key=lambda x: order.index(x['t']) if x['t'] in order else 99)
sg={'petals':[{'k':p['k'],'n':p['n'],'c':p['c']} for p in ydata.SAMPLE],'seeds':seeds}
grain = 'data:image/png;base64,' + base64.b64encode(open(P + 'grain.png', 'rb').read()).decode()
css = (open(P + 'yib.css').read() + open(P + 'yib2.css').read()).replace('/_blob/ade263e337933d99d9ff94758daa9ee3', grain)
page = open(os.path.join(os.path.dirname(__file__), 'page.html')).read().replace('/*BOARDS*/null', json.dumps(boards, ensure_ascii=False).replace('</', '<\\/')).replace('/*APPCSS*/""', json.dumps(css).replace('</', '<\\/')).replace('/*SAMPLEG*/null', json.dumps(sg, ensure_ascii=False))
out = sys.argv[2] if len(sys.argv)>2 else os.path.join(ROOT, 'docs', 'index.html')
open(out, 'w').write(page)
print(len(page))
