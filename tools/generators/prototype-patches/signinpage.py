#!/usr/bin/env python3
"""Click-through for the optional sign-in mock (marker /*yb-signin*/): "Sign-in option" switch (Show / Hide, default Show),
Settings row value + profile line, Keep a copy line, Home card after the 10th seed (replaces the Keep a copy ask)."""
import sys, os, json
p = sys.argv[1]; t = open(p).read()
if '/*yb-signin*/' in t: print('signin page already'); sys.exit()
CARD = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'signin_card.html')).read()
def rep(a, b):
    global t
    assert a in t, a[:90]
    t = t.replace(a, b, 1)
rep('<div class="row" id="istyle" hidden>', '<div class="row" id="sstyle" hidden><small style="width:100%;margin:6px 0 -2px">Optional sign-in (mock)</small><button type="button" data-s="show" class="pri">Show it</button><button type="button" data-s="hide">Hide it (launch)</button></div>\n      <div class="row" id="istyle" hidden>')
rep('#gstyle[hidden],#istyle[hidden]{display:none}', '#gstyle[hidden],#istyle[hidden],#sstyle[hidden]{display:none}')
rep("  if(G&&!ff&&name==='Settings')", "  /*yb-signin*/if(name==='Settings'){if(window.__ybSignIn==='hide')t=t.replace(/<div style=\"position:relative\" data-yb-signinrow>.*?<\\/a><span[^>]*><\\/span><\\/div>/s,'');else if(G&&G.backup){const W=G.backup==='apple'?'Apple':'Google';t=t.replace('data-yb-signinval style=\"font-family:\\'Archivo\\',sans-serif;font-size:15px;color:#4A4560\">Off<','data-yb-signinval style=\"font-family:\\'Archivo\\',sans-serif;font-size:15px;color:#4A4560\">On<').split('On this phone only · no account').join('Backed up with '+W)}}\n  if(G&&G.backup&&name==='Backup'){const W=G.backup==='apple'?'Apple':'Google';t=t.split('Nothing goes to a server, so no one else can read it. Keep a copy in case you lose or change your phone.').join('A private copy also saves with your '+W+' account. You can still keep a copy of your own.')}\n  if(G&&!ff&&name==='Settings')")
rep("    if(live&&!G.lastCopy&&!G.copyOff&&ownSeeds().length>=10&&!G.nudgeConfirm)",
    "    const bkAsk=live&&window.__ybSignIn!=='hide'&&!G.backup&&!G.bkOff&&ownSeeds().length>=10&&!G.nudgeConfirm&&(G.nudge||G.nudgeOff||G.nudgeAsked);/*yb-signin*/\n    if(bkAsk)cards.push(" + json.dumps(CARD) + ");\n    if(!bkAsk&&!G.backup&&live&&!G.lastCopy&&!G.copyOff&&ownSeeds().length>=10&&!G.nudgeConfirm)")
rep("  if(a.dataset&&a.dataset.yb==='copy-off'){", "  if(a.dataset&&a.dataset.yb==='bk-off'){e.preventDefault();if(G){G.bkOff=true;G.copyOff=true}render();return}\n  if(a.dataset&&a.dataset.yb==='copy-off'){")
rep("function gardenArt(scr){\n", "function gardenArt(scr){\n  {const ss=document.getElementById('sstyle');if(ss){ss.hidden=!/^(Settings|BackupSignIn|Backup)$/.test(cur);ss.querySelectorAll('button').forEach(b=>b.classList.toggle('pri',b.dataset.s===(window.__ybSignIn||'show')))}}\n")
rep("window.__ybIntro=window.__ybIntro||'cards';", "window.__ybIntro=window.__ybIntro||'cards';window.__ybSignIn=window.__ybSignIn||'show';\ndocument.getElementById('sstyle').addEventListener('click',e=>{const b=e.target.closest('button[data-s]');if(!b)return;window.__ybSignIn=b.dataset.s;go(cur==='BackupSignIn'&&b.dataset.s==='hide'?'Settings':cur,false)});")
open(p, 'w').write(t); print('signin page ok')
