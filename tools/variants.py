"""Makes colour variants of the built site (dist) for comparison: python3 tools/variants.py"""
import os, shutil, re
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
SCENE_KEYS=['#1A1D22','#CDD2DA','#5E636D','#3F6FD8','#22262D','#2A2F37','#1E2228','#263247','#2A2E35','#2A3A55','#3A3F48','#34465F','#E9D9B4']
V={
 'white':{
  'scene':['#F3F1ED','#2B2F36','#B5B7BB','#3F6FD8','#E9E6E0','#DFDBD4','#ECE9E4','#D3DBE6','#E2DED7','#C5D2E4','#CFCAC1','#B9C8D9','#C99A3E'],
  'css':{'--navy:#1A1D22':'--navy:#1F2226','--navy2:#24282F':'--navy2:#2A2E35','--bg:light-dark(#F7F5F1,#131518)':'--bg:light-dark(#FFFFFF,#131518)','--alt:light-dark(#ECE8E1,#1C1F24)':'--alt:light-dark(#F4F4F2,#1C1F24)','--line:light-dark(#DCD7CE,#2C3038)':'--line:light-dark(#E3E3E0,#2C3038)'},
  'extra':""".hero{background:var(--bg);color:var(--ink);border-bottom:1px solid var(--line)}
.hero p.lead,.hero figcaption{color:var(--muted)}
.hero .btn.ghost{color:var(--ink)}
"""},
 'green':{
  'scene':['#13261F','#CBD6D0','#4F6A5F','#4FA383','#1A3229','#203B30','#16291F','#26473B','#1D3329','#2B5244','#34493F','#33594A','#E3D8BC'],
  'css':{'--navy:#1A1D22':'--navy:#13261F','--navy2:#24282F':'--navy2:#1B3229','--blue:#3F6FD8':'--blue:#2F7A5F','--bg:light-dark(#F7F5F1,#131518)':'--bg:light-dark(#F6F6F2,#0F1A16)','--alt:light-dark(#ECE8E1,#1C1F24)':'--alt:light-dark(#E8ECE6,#16231E)','--ink:light-dark(#1A1D22,#ECEAE6)':'--ink:light-dark(#13261F,#E9EEEA)','--muted:light-dark(#5B6170,#A9ADB5)':'--muted:light-dark(#55665E,#A7B5AE)','--line:light-dark(#DCD7CE,#2C3038)':'--line:light-dark(#D6DDD6,#25362F)','#2E3239':'#24392F','#454A53':'#3C5449','#3360C4':'#286B53','#BEC2C9':'#C1CCC6','#B0B4BB':'#B3C0B9','#8E939B':'#8FA197','#D9DCE1':'#DCE3DF'},
  'extra':''},
}
for name,cfg in V.items():
    out=os.path.join(ROOT,'variants',name)
    if os.path.isdir(out): shutil.rmtree(out)
    shutil.copytree(os.path.join(ROOT,'dist'),out)
    css=open(os.path.join(out,'style.css')).read()
    for a,b in cfg['css'].items():
        assert a in css,(name,a); css=css.replace(a,b)
    open(os.path.join(out,'style.css'),'w').write(css+cfg['extra'])
    for f in os.listdir(os.path.join(out,'img')):
        if f.startswith('sample-') and f!='sample-materials.svg':
            p=os.path.join(out,'img',f); s=open(p).read()
            tok={k:f'@@{i}@@' for i,k in enumerate(SCENE_KEYS)}
            for k,t in tok.items(): s=re.sub(re.escape(k),t,s,flags=re.I)
            for i,c in enumerate(cfg['scene']): s=s.replace(f'@@{i}@@',c)
            open(p,'w').write(s)
    for f in os.listdir(out):
        if f.endswith('.html'):
            p=os.path.join(out,f); s=open(p).read()
            s=s.replace('content="#1A1D22"',f'content="{cfg["css"].get("--navy:#1A1D22","--navy:#1F2226").split(":")[1]}"')
            open(p,'w').write(s)
print('ok')
