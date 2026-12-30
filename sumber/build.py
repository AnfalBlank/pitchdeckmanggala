# python build.py  -> ../UjianKu-Pitch-Deck.html (satu berkas, bisa dibuka tanpa internet)
import base64,re,json,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
TRIAL_HARI,TRIAL_SISWA='30','50'
b=lambda p,m:'data:%s;base64,%s'%(m,base64.b64encode(open(p,'rb').read()).decode())
s=open('deck.html',encoding='utf8').read().replace('{{font}}',b('pjs.woff2','font/woff2')).replace('{{trial_hari}}',TRIAL_HARI).replace('{{trial_siswa}}',TRIAL_SISWA)
u=sorted(set(re.findall(r"'([lpt]-[a-z0-9-]+)'",s)))
s=s.replace('{{images}}',json.dumps({n:b(f'img/{n}.jpg','image/jpeg') for n in u}))
s=re.sub(r'\{\{([\w-]+\.(png|jpg))\}\}',lambda m:b('img/'+m[1],'image/png' if m[2]=='png' else 'image/jpeg'),s)
assert '{{' not in s,re.findall(r'\{\{.{0,30}',s)[:3]
open('../UjianKu-Pitch-Deck.html','w',encoding='utf8').write(s);print(len(s)//1024,'KB',u)
