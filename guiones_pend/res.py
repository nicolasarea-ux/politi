# uso: python3 res.py ID FMT HORA ESCR "PP,PSOE,VOX,FA" "118,116,49,11" "PPd,PSOEd,VOXd" PART FECHA [extra_line]
import sys,json;sys.path.insert(0,'engine')
from mk_fmt import fmt,E
id,F,hora,esc=sys.argv[1:5];P=[int(x) for x in sys.argv[6].split(',')];D=[int(x) for x in sys.argv[7].split(',')];part=sys.argv[8];fecha=sys.argv[9]
pp,ps,vx,fa=P;dpp,dps,dvx=D;suma=pp+vx
N={0:'cero'}
def n(x):
    import subprocess
    return str(x)
def sg(d):return ('sube %d'%d) if d>0 else ('baja %d'%(-d)) if d<0 else 'igual'
escv=esc.replace('.',',')
lead='PP' if pp>=ps else 'PSOE'
txt_may='PP y Vox suman %d. %s la mayoría absoluta de ciento setenta y seis.'%(suma,'Superan' if suma>=176 else 'Se quedan por debajo de')
S=[]
POD=lambda hl=None:E('podios',x=50,y=80,hl=hl)
if F=='f1':
    S=[("Con el %s por ciento escrutado, así va el Congreso."%escv,[E('big',tx=esc.replace('.',',')+' %',sub='ESCRUTADO · '+hora,x=50,y=34,fs=200,subfs=56,subc='#F7D23E'),POD()]),
       ("El PP, %d escaños. %s respecto a 2023."%(pp,sg(dpp).capitalize()),[E('big',tx='PP %d'%pp,sub='%+d VS 2023'%dpp,x=50,y=36,fs=170,subfs=60,subc='#F7D23E'),POD('pp')]),
       ("El PSOE, %d. %s."%(ps,sg(dps).capitalize()),[E('big',tx='PSOE %d'%ps,sub='%+d VS 2023'%dps,x=50,y=36,fs=170,subfs=60,subc='#F7D23E'),POD('psoe')]),
       ("Vox, %d. %s."%(vx,sg(dvx).capitalize()),[E('big',tx='VOX %d'%vx,sub='%+d VS 2023'%dvx,x=50,y=36,fs=170,subfs=60,subc='#F7D23E'),POD('vox')]),
       ("Frente Amplio, %d."%fa,[E('big',tx='FA %d'%fa,x=50,y=36,fs=170),POD('fa')]),
       (txt_may,[E('hemi',x=50,y=42),E('stat',tx='PP + VOX = %d'%suma,sub='MAYORÍA: 176',x=50,y=62,w=700,h=220,fs=90,at=2)]),
       ("Aún queda mucho por contar. Síguenos: actualizamos cada veinte minutos.",[E('big',tx='SÍGUENOS',sub='ACTUALIZAMOS CADA 20 MIN',x=50,y=36,fs=140,subfs=56,subc='#F7D23E'),POD()])]
elif F=='f2':
    S=[("Así van las elecciones. %s por ciento escrutado."%escv,[E('step',n=0),E('big',tx=escv+' %',x=50,y=26,fs=170),E('por',who='feijoo',x=30,y=50,w=300),E('por',who='sanchez',x=70,y=50,w=300)]),
       ("Uno: el PP, %d escaños."%pp,[E('step',n=1),E('por',who='feijoo',label='PP',x=50,y=36,w=420),E('stat',tx='%d'%pp,sub='%+d VS 2023'%dpp,x=50,y=62,w=480,h=200,fs=120,at=1)]),
       ("Dos: el PSOE, %d."%ps,[E('step',n=2),E('por',who='sanchez',label='PSOE',x=50,y=36,w=420),E('stat',tx='%d'%ps,sub='%+d VS 2023'%dps,x=50,y=62,w=480,h=200,fs=120,at=1)]),
       ("Tres: Vox, %d."%vx,[E('step',n=3),E('por',who='abascal',label='VOX',x=50,y=36,w=420),E('stat',tx='%d'%vx,sub='%+d VS 2023'%dvx,x=50,y=62,w=480,h=200,fs=120,at=1)]),
       ("Cuatro: Frente Amplio, %d."%fa,[E('step',n=4),E('por',who='colau',label='FRENTE AMPLIO',x=50,y=36,w=420),E('stat',tx='%d'%fa,x=50,y=62,w=480,h=200,fs=120,at=1)]),
       (txt_may+" ¿Y tú? Comenta qué esperas.",[E('step',n=5),E('stat',tx='PP + VOX = %d'%suma,sub='MAYORÍA: 176',x=50,y=34,w=760,h=240,fs=100),E('por',who='feijoo',x=30,y=60,w=280),E('por',who='abascal',x=70,y=60,w=280)])]
elif F=='f6':
    S=[("Última hora. %s por ciento escrutado."%escv,[E('tape',tx='ÚLTIMA HORA',x=50,y=16,fs=100),E('tape',tx=escv+' % ESCRUTADO',x=50,y=26,fs=80,rot=-2),E('por',who='feijoo',x=28,y=50,w=360),E('por',who='sanchez',x=72,y=50,w=360,at=1)]),
       ("PP: %d. PSOE: %d."%(pp,ps),[E('por',who='feijoo',label='PP',x=28,y=40,w=380),E('por',who='sanchez',label='PSOE',x=72,y=40,w=380),E('tape',tx='%d'%pp,x=28,y=64,fs=130,rot=-3,at=1),E('tape',tx='%d'%ps,x=72,y=64,fs=130,rot=3,at=2)]),
       ("Vox: %d. %s."%(vx,sg(dvx).capitalize()),[E('por',who='abascal',label='VOX',x=50,y=40,w=440),E('tape',tx='%d  (%+d)'%(vx,dvx),x=50,y=66,fs=120,rot=-2,at=1)]),
       ("Frente Amplio: %d."%fa,[E('por',who='colau',label='FRENTE AMPLIO',x=50,y=40,w=440),E('tape',tx='%d'%fa,x=50,y=66,fs=130,rot=2,at=1)]),
       (txt_may,[E('tape',tx='PP + VOX = %d'%suma,x=50,y=30,fs=100,rot=-2),E('tape',tx='MAYORÍA: 176',x=50,y=42,fs=80,rot=2,at=1),E('por',who='feijoo',x=30,y=64,w=320),E('por',who='abascal',x=70,y=64,w=320)]),
       ("Comparte para que nadie se pierda. Seguimos en directo.",[E('tape',tx='SEGUIMOS EN DIRECTO',x=50,y=40,fs=90)])]
elif F=='f3':
    S=[("Esto es lo que dicen los votos ya contados. %s por ciento escrutado."%escv,[E('stat',tx=escv+' %',sub='ESCRUTADO · '+hora,x=50,y=40,w=760,h=280,fs=150),E('por',who='feijoo',x=30,y=70,w=280),E('por',who='sanchez',x=70,y=70,w=280)]),
       ("PP, %d. PSOE, %d. Vox, %d. Frente Amplio, %d."%(pp,ps,vx,fa),[E('card',title='CONGRESO · %s %%'%escv,lines=[{'a':'PP','b':str(pp),'hl':1},{'a':'PSOE','b':str(ps)},{'a':'VOX','b':str(vx)},{'a':'FRENTE AMPLIO','b':str(fa)}],x=50,y=46,w=860,h=560)]),
       ("Para gobernar hacen falta ciento setenta y seis.",[E('stat',tx='176',sub='MAYORÍA ABSOLUTA',x=50,y=44,w=600,h=280,fs=170)]),
       (txt_may,[E('stat',tx='PP + VOX = %d'%suma,x=50,y=38,w=800,h=220,fs=100),E('por',who='feijoo',label='PP',x=30,y=66,w=300),E('por',who='abascal',label='VOX',x=70,y=66,w=300)]),
       ("PSOE y Frente Amplio suman %d. Necesitarían a los demás."%(ps+fa),[E('stat',tx='PSOE + FA = %d'%(ps+fa),x=50,y=38,w=800,h=220,fs=100),E('por',who='sanchez',label='PSOE',x=30,y=66,w=300),E('por',who='colau',label='FA',x=70,y=66,w=300)]),
       ("Síguenos. Lo actualizamos cada veinte minutos.",[E('stat',tx='EN DIRECTO',sub='CADA 20 MINUTOS',x=50,y=44,w=760,h=260,fs=130)])]
elif F=='f5':
    H=[E('vs',x=50,y=58,keep=1),E('pill',tx='2023',x=25,y=20,keep=1),E('pill',tx='HOY',x=75,y=20,bg='#5b5fe0',keep=1)]
    def row(who,lab,a,b):return [E('por',who=who,label=lab,x=50,y=36,w=380),E('stat',tx=str(a),x=25,y=66,w=360,h=190,fs=110),E('stat',tx=str(b),x=75,y=66,w=360,h=190,fs=110,at=1)]
    S=[("2023 contra hoy, con el %s por ciento escrutado."%escv,H+[E('por',who='feijoo',x=25,y=40,w=360),E('por',who='sanchez',x=75,y=40,w=360)]),
       ("PP: de ciento treinta y siete a %d."%pp,row('feijoo','PP',137,pp)),
       ("PSOE: de ciento veintiuno a %d."%ps,row('sanchez','PSOE',121,ps)),
       ("Vox: de treinta y tres a %d."%vx,row('abascal','VOX',33,vx)),
       (txt_may,[E('por',who='feijoo',label='PP',x=30,y=36,w=340),E('por',who='abascal',label='VOX',x=70,y=36,w=340),E('stat',tx='%d'%suma,sub='PP + VOX · MAYORÍA 176',x=50,y=68,w=600,h=230,fs=130,at=1)]),
       ("¿Quién ha ganado la noche? Comenta. Y síguenos.",[E('big',tx='¿QUIÉN GANA?',x=50,y=44,fs=110,clear=1)])]
elif F=='f4':
    FULL=lambda img:E('pan',img='img/'+img,x=50,y=50,w=1080,h=1920,nob=1)
    S=[("Así está el Congreso ahora mismo, con el %s por ciento contado."%escv,[FULL('a_congreso.jpg'),E('stat',tx=escv+' %',sub='ESCRUTADO',x=50,y=26,w=560,h=220,fs=120,at=1)]),
       ("El PP, primera fuerza con %d."%pp if pp>=ps else "El PSOE, primera fuerza con %d."%ps,[FULL('a_congreso.jpg'),E('por',who='feijoo' if pp>=ps else 'sanchez',label='PP' if pp>=ps else 'PSOE',x=50,y=40,w=460),E('stat',tx=str(max(pp,ps)),x=50,y=68,w=400,h=200,fs=130,at=1)]),
       ("Segundo, %s con %d."%(('el PSOE',ps) if pp>=ps else ('el PP',pp)),[FULL('a_congreso.jpg'),E('por',who='sanchez' if pp>=ps else 'feijoo',label='PSOE' if pp>=ps else 'PP',x=50,y=40,w=460),E('stat',tx=str(min(pp,ps)),x=50,y=68,w=400,h=200,fs=130,at=1)]),
       ("Vox, tercera fuerza con %d."%vx,[FULL('a_congreso.jpg'),E('por',who='abascal',label='VOX',x=50,y=40,w=460),E('stat',tx=str(vx),x=50,y=68,w=400,h=200,fs=130,at=1)]),
       (txt_may,[FULL('a_congreso.jpg'),E('stat',tx='PP + VOX = %d'%suma,sub='MAYORÍA: 176',x=50,y=40,w=800,h=260,fs=100)]),
       ("Síguenos para el resultado final.",[FULL('a_congreso.jpg'),E('big',tx='SÍGUENOS',x=50,y=40,fs=130)])]
if len(sys.argv)>10:S.insert(-1,(sys.argv[10],S[-1][1]))
tit='%s %% escrutado: PP %d, PSOE %d, Vox %d'%(escv,pp,ps,vx)
v=fmt(id,F,S,fecha,tit,'Ministerio del Interior, resultados provisionales (%s, %s %% escrutado)'%(hora,escv),'#29N #resultados #elecciones',
      portada={'titulo':'PP *%d* · PSOE %d · Vox %d'%(pp,ps,vx),'who':['feijoo','sanchez','abascal'],'sello':escv+' % ESCRUTADO'})
open('/tmp/claude-0/scr/vt.txt','w').write(v);print(v)
