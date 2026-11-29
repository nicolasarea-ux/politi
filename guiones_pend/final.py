import sys,json;sys.path.insert(0,'engine')
from mk_fmt import fmt,E
SRC='Ministerio del Interior, resultados provisionales (23:12, 95,5 % escrutado)'
V={}
POD=lambda hl=None:E('podios',x=50,y=80,hl=hl)
CO={'titulo':'Gana el *PP*','who':['feijoo','sanchez','abascal'],'sello':'95,5 % ESCRUTADO'}
# f1 plató: resultado
V['slp_243_f1_resultado']=fmt('slp_243_f1_resultado','f1',[
 ("Ya es casi definitivo. Con el noventa y cinco por ciento escrutado, gana el PP.",[E('big',tx='GANA EL PP',sub='95,5 % ESCRUTADO',x=50,y=34,fs=170,subfs=58,subc='#F7D23E'),POD('pp')]),
 ("El PP, ciento treinta y tres escaños. Cuatro menos que en 2023.",[E('big',tx='PP 133',sub='−4 VS 2023',x=50,y=36,fs=180,subfs=60,subc='#F7D23E'),POD('pp')]),
 ("El PSOE, ciento quince. Pierde seis.",[E('big',tx='PSOE 115',sub='−6 VS 2023',x=50,y=36,fs=180,subfs=60,subc='#F7D23E'),POD('psoe')]),
 ("Vox, cincuenta y dos. Diecinueve más. Es el que más sube.",[E('big',tx='VOX 52',sub='+19 VS 2023',x=50,y=36,fs=180,subfs=60,subc='#F7D23E'),POD('vox')]),
 ("El Frente Amplio, diez escaños.",[E('big',tx='FA 10',x=50,y=36,fs=180),POD('fa')]),
 ("PP y Vox suman ciento ochenta y cinco. Nueve por encima de la mayoría absoluta.",[E('hemi',x=50,y=42),E('stat',tx='PP + VOX = 185',sub='MAYORÍA: 176',x=50,y=62,w=720,h=220,fs=96,at=2)]),
 ("¿Lo esperabas? Comenta. Y síguenos: mañana, qué pasa ahora.",[E('big',tx='¿LO ESPERABAS?',x=50,y=36,fs=120),POD()])],
 '2026-11-29T23:30:00+01:00','Resultado 29N: gana el PP, PP+Vox 185',SRC,'#29N #resultados #elecciones',portada=CO)
# f5 versus 2023 vs 2026
H=[E('vs',x=50,y=58,keep=1),E('pill',tx='2023',x=25,y=20,keep=1),E('pill',tx='2026',x=75,y=20,bg='#5b5fe0',keep=1)]
def row(who,lab,a,b):return [E('por',who=who,label=lab,x=50,y=36,w=380),E('stat',tx=str(a),x=25,y=66,w=360,h=190,fs=110),E('stat',tx=str(b),x=75,y=66,w=360,h=190,fs=110,at=1)]
V['slp_244_f5_2023_2026']=fmt('slp_244_f5_2023_2026','f5',[
 ("2023 contra 2026. Así ha cambiado el Congreso.",H+[E('por',who='feijoo',x=25,y=40,w=360),E('por',who='sanchez',x=75,y=40,w=360)]),
 ("PP: de ciento treinta y siete a ciento treinta y tres.",row('feijoo','PP',137,133)),
 ("PSOE: de ciento veintiuno a ciento quince.",row('sanchez','PSOE',121,115)),
 ("Vox: de treinta y tres a cincuenta y dos. El gran salto de la noche.",row('abascal','VOX',33,52)),
 ("Participación: del sesenta y seis a casi el ochenta por ciento.",[E('stat',tx='66,6 %',sub='PARTICIPACIÓN',x=25,y=50,w=380,h=220,fs=96),E('stat',tx='79,6 %',sub='PARTICIPACIÓN',x=75,y=50,w=380,h=220,fs=96,at=1)]),
 ("Y la suma de PP y Vox: de ciento setenta a ciento ochenta y cinco. Esta vez, sí hay mayoría.",[E('por',who='feijoo',label='PP',x=30,y=36,w=340),E('por',who='abascal',label='VOX',x=70,y=36,w=340),E('stat',tx='170 → 185',sub='PP + VOX',x=50,y=68,w=640,h=230,fs=120,at=1)]),
 ("¿Qué cambio te ha sorprendido más? Comenta.",[E('big',tx='¿QUÉ TE SORPRENDE?',x=50,y=44,fs=90,clear=1)])],
 '2026-11-30T00:00:00+01:00','2023 vs 2026: así ha cambiado el Congreso',SRC+'; 2023: Ministerio del Interior','#29N #resultados #congreso',
 portada={'titulo':'2023 vs *2026*','who':['feijoo','sanchez','abascal'],'sello':'VOX +19'})
# f2 amarillo: participación récord
V['slp_245_f2_participacion_final']=fmt('slp_245_f2_participacion_final','f2',[
 ("Ha votado casi el ochenta por ciento. Setenta y nueve coma cincuenta y ocho.",[E('step',n=0),E('big',tx='79,58 %',x=50,y=28,fs=210),E('stat',tx='PARTICIPACIÓN',x=50,y=44,w=600,h=150,fs=70)]),
 ("Son casi trece puntos más que en 2023.",[E('step',n=1),E('stat',tx='+12,99 PUNTOS',sub='VS 2023',x=50,y=32,w=760,h=240,fs=110)]),
 ("Más de veintisiete millones de personas han ido a votar.",[E('step',n=2),E('stat',tx='27.332.836',sub='VOTANTES',x=50,y=32,w=800,h=240,fs=110)]),
 ("¿Y a quién ha beneficiado? Sobre todo a Vox, que sube diecinueve escaños.",[E('step',n=3),E('por',who='abascal',label='VOX',x=50,y=30,w=380),E('stat',tx='+19',sub='ESCAÑOS',x=50,y=50,w=420,h=200,fs=120,at=1)]),
 ("El PP gana, pero baja cuatro. Y el PSOE pierde seis.",[E('step',n=4),E('por',who='feijoo',label='PP −4',x=30,y=32,w=320),E('por',who='sanchez',label='PSOE −6',x=70,y=32,w=320)]),
 ("¿Tú fuiste a votar? Comenta sí o no.",[E('step',n=5),E('big',tx='¿FUISTE A VOTAR?',x=50,y=34,fs=120)])],
 '2026-11-30T00:30:00+01:00','Participación del 79,58 %: +13 puntos',SRC,'#29N #participacion #elecciones',
 portada={'titulo':'Ha votado el *79,6 %*','who':['feijoo','sanchez','abascal'],'sello':'+13 PUNTOS'})
# f3 ley: qué pasa ahora
V['slp_246_f3_que_pasa_ahora']=fmt('slp_246_f3_que_pasa_ahora','f3',[
 ("PP y Vox suman ciento ochenta y cinco. ¿Y ahora qué pasa?",[E('stat',tx='PP + VOX = 185',x=50,y=38,w=800,h=240,fs=100),E('por',who='feijoo',label='PP',x=30,y=66,w=300),E('por',who='abascal',label='VOX',x=70,y=66,w=300)]),
 ("Primero, el escrutinio oficial, del cuatro al siete de diciembre.",[E('stat',tx='4–7 DIC',sub='ESCRUTINIO OFICIAL',x=50,y=44,w=760,h=280,fs=140)]),
 ("El veintitrés de diciembre se constituyen las Cortes.",[E('stat',tx='23 DIC',sub='SE CONSTITUYEN LAS CORTES',x=50,y=44,w=760,h=280,fs=140)]),
 ("Después, el rey consulta a los partidos y propone un candidato.",[E('card',title='DESPUÉS',lines=[{'a':'Ronda de consultas del rey'},{'a':'Propuesta de candidato','hl':1},{'a':'Debate de investidura'}],x=50,y=46,w=860,h=440)]),
 ("En la primera votación hacen falta ciento setenta y seis síes. En la segunda, más síes que noes.",[E('card',title='INVESTIDURA',lines=[{'a':'1ª votación','b':'176','hl':1},{'a':'2ª votación','b':'más sí que no'}],x=50,y=46,w=860,h=360)]),
 ("Si PP y Vox votan juntos, Feijóo tendría votos de sobra. Pero eso depende de que se pongan de acuerdo.",[E('por',who='feijoo',label='FEIJÓO',x=50,y=38,w=420),E('stat',tx='185 ≥ 176',x=50,y=66,w=560,h=200,fs=110,at=1)]),
 ("¿Habrá acuerdo? Comenta. Y síguenos para no perderte nada.",[E('stat',tx='¿HABRÁ ACUERDO?',x=50,y=44,w=820,h=240,fs=100)])],
 '2026-11-30T09:00:00+01:00','PP y Vox suman 185: ¿y ahora qué?',SRC+'; Constitución, art. 99; La Moncloa','#29N #investidura #pactos',
 portada={'titulo':'¿Y *ahora* qué?','who':['feijoo','abascal'],'sello':'PP + VOX = 185'})
# f4 ilustrado: ganadores y perdedores
FULL=lambda img:E('pan',img='img/'+img,x=50,y=50,w=1080,h=1920,nob=1)
V['slp_247_f4_ganadores']=fmt('slp_247_f4_ganadores','f4',[
 ("Ganadores y perdedores de la noche electoral.",[FULL('a_congreso.jpg'),E('stat',tx='29N',sub='GANADORES Y PERDEDORES',x=50,y=28,w=700,h=240,fs=130)]),
 ("Gana el PP. Primera fuerza con ciento treinta y tres escaños. Aunque baja cuatro.",[FULL('a_congreso.jpg'),E('por',who='feijoo',label='PP · 133',x=50,y=40,w=480)]),
 ("El que más sube: Vox. Diecinueve escaños más, hasta cincuenta y dos.",[FULL('a_congreso.jpg'),E('por',who='abascal',label='VOX · 52 (+19)',x=50,y=40,w=480)]),
 ("El PSOE pierde seis. Se queda en ciento quince.",[FULL('a_congreso.jpg'),E('por',who='sanchez',label='PSOE · 115 (−6)',x=50,y=40,w=480)]),
 ("ERC sube cuatro, hasta once. Junts baja dos, a cinco. Y el PNV pierde dos.",[FULL('a_congreso.jpg'),E('card',title='OTROS',lines=[{'a':'ERC','b':'11 (+4)','hl':1},{'a':'Junts','b':'5 (−2)'},{'a':'PNV','b':'3 (−2)'},{'a':'Adelante Andalucía','b':'4 (+4)'}],x=50,y=40,w=860,h=520)]),
 ("Y la gran ganadora: la participación, casi del ochenta por ciento.",[FULL('a_queue.jpg'),E('stat',tx='79,6 %',sub='PARTICIPACIÓN',x=50,y=30,w=640,h=240,fs=140)]),
 ("Para ti, ¿quién ha ganado la noche? Comenta.",[FULL('a_congreso.jpg'),E('big',tx='¿QUIÉN HA GANADO?',x=50,y=40,fs=100)])],
 '2026-11-30T11:00:00+01:00','Ganadores y perdedores del 29N',SRC+'. Ilustraciones: IA','#29N #ganadores #perdedores',
 portada={'titulo':'Ganadores y *perdedores*','who':['feijoo','abascal','sanchez'],'sello':'29N'})
# f6 collage: sondeos vs realidad
V['slp_248_f6_sondeos_realidad']=fmt('slp_248_f6_sondeos_realidad','f6',[
 ("¿Acertaron los sondeos? Comparamos.",[E('tape',tx='SONDEO VS REALIDAD',x=50,y=17,fs=90),E('por',who='feijoo',x=28,y=46,w=360),E('por',who='abascal',x=72,y=46,w=360,at=1)]),
 ("El sondeo de SocioMétrica daba al PP ciento treinta y siete. Ha sacado ciento treinta y tres.",[E('por',who='feijoo',label='PP',x=50,y=36,w=420),E('tape',tx='SONDEO 137',x=30,y=62,fs=80,rot=-3,at=1),E('tape',tx='REAL 133',x=70,y=62,fs=80,rot=3,at=2)]),
 ("Al PSOE le daba ciento quince. Clavado: ciento quince.",[E('por',who='sanchez',label='PSOE',x=50,y=36,w=420),E('tape',tx='SONDEO 115',x=30,y=62,fs=80,rot=-3,at=1),E('tape',tx='REAL 115',x=70,y=62,fs=80,rot=3,at=2)]),
 ("A Vox, cincuenta y tres. Ha sacado cincuenta y dos.",[E('por',who='abascal',label='VOX',x=50,y=36,w=420),E('tape',tx='SONDEO 53',x=30,y=62,fs=80,rot=-3,at=1),E('tape',tx='REAL 52',x=70,y=62,fs=80,rot=3,at=2)]),
 ("Y la suma de PP y Vox: ciento noventa en el sondeo, ciento ochenta y cinco en la realidad.",[E('tape',tx='PP + VOX',x=50,y=24,fs=100),E('tape',tx='190 → 185',x=50,y=40,fs=120,rot=-2,at=1)]),
 ("Esta vez, el sondeo acertó bastante. En 2023, no. Síguenos para más.",[E('tape',tx='ESTA VEZ, CASI',x=50,y=30,fs=100),E('tape',tx='SÍGUENOS',x=50,y=48,fs=90,rot=2,at=2)])],
 '2026-11-30T13:00:00+01:00','¿Acertaron los sondeos del 29N?','Sondeo SocioMétrica (El Español, 20:00) vía Demócrata; '+SRC,'#29N #sondeos #resultados',
 portada={'titulo':'¿Acertaron los *sondeos*?','who':['feijoo','sanchez','abascal'],'sello':'SONDEO VS REAL'})
json.dump(V,open('/tmp/claude-0/scr/vfin.json','w'),ensure_ascii=False)
for k in V:print(k)
