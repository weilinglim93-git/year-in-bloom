# Prompt 3 bug 4: soft music. The old sound was a Web Audio tone, which iPhones mute on silent and can leave
# suspended. Now: our own calm loop (calm-loop.mp3, made from code for the app, so no licence is needed) played
# with a normal audio element, only after a tap. Turning it off is remembered (YIB.music='off'); leaving the
# screen or switching to quick only pauses it. Idempotent (marker /*yb-music*/).
import sys, os
d=sys.argv[1]
MU=r"""window.__ybMusic||(window.__ybMusic={/*yb-music*/on:false,a:null,fi:0,
_g(){try{return (typeof YIB!=='undefined'&&YIB)?YIB:null}catch(e){return null}},
_fade(to,done){const a=this.a;clearInterval(this.fi);if(!a)return;const v0=a.volume;try{a.volume=Math.max(0,Math.min(1,v0+(to>v0?.01:-.01)))}catch(e){}if(a.volume===v0){if(done)done();return}this.fi=setInterval(()=>{const v=a.volume,st=to>v?.03:-.05;const nv=Math.abs(to-v)<=Math.abs(st)?to:v+st;try{a.volume=nv}catch(e){}if(nv===to){clearInterval(this.fi);if(done)done()}},70)},
stop(){if(!this.on)return;this.on=false;const a=this.a;this._fade(0,()=>{try{a.pause()}catch(e){}})},
toggle(){const G=this._g();if(this.on){this.stop();if(G)G.music='off';return}
 try{if(navigator.audioSession)navigator.audioSession.type='playback'}catch(e){}
 const a=this.a||(this.a=new Audio(window.__ybCalmSrc||'calm-loop.mp3'));a.loop=true;a.preload='auto';a.setAttribute('playsinline','');
 clearInterval(this.fi);try{a.volume=0}catch(e){}this.on=true;if(G)G.music='on';
 const p=a.play();const go=()=>this._fade(.6);if(p&&p.then)p.then(go).catch(()=>{this.on=false;if(G)G.music=undefined});else go()}})):{on:false,toggle(){},stop(){}}"""
for f in ['WheelCheckIn','DecWheel','DecWheelNew']:
    p=os.path.join(d,f+'.dc.html'); s=open(p).read()
    if '/*yb-music*/' in s: print('musicpass: already',f); continue
    i=s.index('window.__ybMusic||'); j=s.index('})):{on:false,toggle(){}}',i)+len('})):{on:false,toggle(){}}')
    s=s[:i]+MU.replace('\n','')+s[j:]
    assert s.count('if(!n&&MU.on)MU.toggle();')>=1
    s=s.replace('if(!n&&MU.on)MU.toggle();','if(!n&&MU.on)MU.stop();')
    open(p,'w').write(s); print('musicpass:',f)
import shutil; shutil.copy(os.path.join(os.path.dirname(os.path.abspath(__file__)),'music','calm-loop.mp3'),os.path.join(d,'calm-loop.mp3'))
