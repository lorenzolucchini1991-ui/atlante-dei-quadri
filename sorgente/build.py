import json,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from data import P
from artisti import A as ARTISTS
from biografie import B as BIO
from periodi import PER
arr=[dict(id=p[0],t=p[2],a=p[3],y=p[4],p=p[5],m=p[6],n=p[7],img=os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','img',p[0]+'.jpg')) and os.path.getsize(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','img',p[0]+'.jpg'))>1000) for p in P]
import re
C={'Gand':'Belgio','Mantova':'Italia','Palermo':'Italia','Bruxelles':'Belgio','Poznań':'Polonia','Otterlo':'Paesi Bassi','Los Angeles':'Stati Uniti','Buffalo':'Stati Uniti','Edimburgo':'Regno Unito','Melbourne':'Australia','Rueil-Malmaison':'Francia','Detroit':'Stati Uniti','Berlino':'Germania','Mosca':'Russia','Minneapolis':'Stati Uniti','San Francisco':'Stati Uniti','Amburgo':'Germania','Anversa':'Belgio','Skokloster':'Svezia','Toledo':'Spagna','Urbino':'Italia','Amsterdam':'Paesi Bassi','Chicago':'Stati Uniti','Basilea':'Svizzera','Boston':'Stati Uniti','Città del Vaticano':'Vaticano','Cracovia':'Polonia','Dresda':'Germania','Firenze':'Italia',"L'Aia":'Paesi Bassi','Londra':'Regno Unito','Madrid':'Spagna','Milano':'Italia','Monaco di Baviera':'Germania','Napoli':'Italia','New York':'Stati Uniti','Oslo':'Norvegia','Padova':'Italia','Parigi':'Francia','Roma':'Italia','San Pietroburgo':'Russia','Siena':'Italia','Venezia':'Italia','Vienna':'Austria','Washington':'Stati Uniti','Zurigo':'Svizzera'}
for a in arr:
    a['hd']=os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','img','hd',a['id']+'.jpg'))
    a['c']=a['id'].startswith('picasso')
    c=re.sub(r'\s*\(.*\)','',a['m']).split(',')[-1].strip()
    if 'Chicago' in c: c='Chicago'
    if c in C: a['l']=c+', '+C[c]
s=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'template.html')).read().replace('__DATA__',json.dumps(arr,ensure_ascii=False).replace('</','<\\/')).replace('__N__',str(len(arr))).replace('__ARTISTS__',json.dumps(ARTISTS,ensure_ascii=False).replace('</','<\\/')).replace('__BIO__',json.dumps(BIO,ensure_ascii=False).replace('</','<\\/')).replace('__PER__',json.dumps(PER,ensure_ascii=False).replace('</','<\\/'))
open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','index.html'),'w').write(s); print(len(arr))
