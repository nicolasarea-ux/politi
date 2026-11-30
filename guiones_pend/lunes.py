import sys,json;sys.path.insert(0,'engine')
from mk_fmt import fmt,E
SRC='Ministerio del Interior, resultados provisionales (99,99 % escrutado)'
V={}
V['slp_255_f3_definitivo']=fmt('slp_255_f3_definitivo','f3',[
 ("Ojo, que de madrugada ha cambiado un escaño. Este es el resultado con casi el cien por cien escrutado.",[E('stat',tx='99,99 %',sub='ESCRUTADO',x=50,y=36,w=700,h=260,fs=150),E('por',who='feijoo',x=30,y=66,w=280),E('por',who='sanchez',x=70,y=66,w=280)]),
 ("El PP baja a ciento treinta y dos. Y el PSOE sube a ciento dieciséis.",[E('por',who='feijoo',label='PP 132',x=30,y=36,w=340),E('por',who='sanchez',label='PSOE 116',x=70,y=36,w=340),E('stat',tx='PP −1 · PSOE +1',sub='RESPECTO A ANOCHE',x=50,y=64,w=760,h=200,fs=90,at=1)]),
 ("Vox se queda en cincuenta y dos.",[E('por',who='abascal',label='VOX',x=50,y=36,w=420),E('stat',tx='52',sub='+19 VS 2023',x=50,y=64,w=440,h=200,fs=130,at=1)]),
 ("ERC once. Frente Amplio diez. Bildu siete. Junts cinco. Adelante Andalucía cuatro. Y Compromís, BNG y PNV, tres cada uno.",[E('card',title='EL RESTO',lines=[{'a':'ERC','b':'11'},{'a':'Frente Amplio','b':'10'},{'a':'EH Bildu','b':'7'},{'a':'Junts','b':'5'},{'a':'Adelante Andalucía','b':'4'},{'a':'Compromís · BNG · PNV','b':'3'}],x=50,y=48,w=880,h=700)]),
 ("PP y Vox suman ciento ochenta y cuatro. Siguen teniendo mayoría absoluta.",[E('stat',tx='PP + VOX = 184',sub='MAYORÍA: 176',x=50,y=38,w=820,h=240,fs=100),E('por',who='feijoo',label='PP',x=30,y=68,w=290),E('por',who='abascal',label='VOX',x=70,y=68,w=290)]),
 ("Y la participación final: setenta y nueve coma cincuenta y dos por ciento. Casi trece puntos más que en 2023.",[E('stat',tx='79,52 %',sub='PARTICIPACIÓN · +12,93 PUNTOS',x=50,y=44,w=820,h=280,fs=150)]),
 ("Guárdalo: así queda el Congreso. Y síguenos para lo que viene.",[E('stat',tx='GUÁRDALO',x=50,y=44,w=700,h=240,fs=130)])],
 '2026-11-30T10:00:00+01:00','Resultado definitivo: cambia un escaño',SRC,'#29N #resultados #congreso',
 portada={'titulo':'Cambia un *escaño*','who':['feijoo','sanchez','abascal'],'sello':'RESULTADO DEFINITIVO'})
for k,v in V.items():print(k,'|',v)
INT='Ministerio del Interior, resultados provisionales'
FULL=lambda img:E('pan',img='img/'+img,x=50,y=50,w=1080,h=1920,nob=1)
H=[E('vs',x=50,y=58,keep=1),E('pill',tx='2023',x=25,y=20,keep=1),E('pill',tx='2026',x=75,y=20,bg='#5b5fe0',keep=1)]
V['slp_256_f5_vox']=fmt('slp_256_f5_vox','f5',[
 ("Vox en 2023 contra Vox en 2026. El partido que más ha crecido.",H+[E('por',who='abascal',x=25,y=40,w=360),E('por',who='abascal',x=75,y=40,w=360)]),
 ("Escaños: de treinta y tres a cincuenta y dos. Diecinueve más.",[E('por',who='abascal',label='VOX',x=50,y=34,w=380),E('stat',tx='33',x=25,y=66,w=360,h=190,fs=120),E('stat',tx='52',x=75,y=66,w=360,h=190,fs=120,at=1)]),
 ("Votos: hoy, el dieciséis por ciento.",[E('por',who='abascal',x=50,y=34,w=380),E('stat',tx='16 %',sub='DE LOS VOTOS',x=50,y=66,w=520,h=220,fs=130,at=1)]),
 ("Y suma mayoría con el PP: ciento ochenta y cuatro escaños entre los dos.",[E('por',who='feijoo',label='PP 132',x=30,y=36,w=340),E('por',who='abascal',label='VOX 52',x=70,y=36,w=340),E('stat',tx='184',sub='MAYORÍA: 176',x=50,y=68,w=480,h=220,fs=130,at=1)]),
 ("Abascal lo celebró así: «Misión cumplida». Y avisó: «esto no ha hecho más que empezar».",[E('por',who='abascal',x=50,y=34,w=420),E('stat',tx='«ESTO NO HA HECHO',sub='MÁS QUE EMPEZAR»',x=50,y=66,w=820,h=220,fs=80,at=1)]),
 ("Prometió un «cambio total». ¿Entrará Vox en el Gobierno? Comenta.",[E('por',who='abascal',x=50,y=34,w=420),E('big',tx='«CAMBIO TOTAL»',x=50,y=64,fs=110,clear=1)])],
 '2026-11-30T11:30:00+01:00','Vox 2023 vs 2026: de 33 a 52',INT+'; Infodefensa (30/11); Infobae (citas de Abascal)','#29N #Vox #Abascal',
 portada={'titulo':'Vox: de 33 a *52*','who':['abascal'],'sello':'2023 VS 2026'})
V['slp_257_f6_pequenos']=fmt('slp_257_f6_pequenos','f6',[
 ("Los partidos pequeños también se juegan mucho. Quién sube y quién baja.",[E('tape',tx='LOS PEQUEÑOS',x=50,y=17,fs=100),E('por',who='rufian',x=28,y=44,w=340),E('por',who='puigdemont',x=72,y=44,w=340,at=1)]),
 ("ERC sube cuatro y llega a once escaños.",[E('por',who='rufian',label='ERC',x=50,y=32,w=420),E('tape',tx='ERC 11 (+4)',x=50,y=54,fs=100,rot=-2,at=1)]),
 ("Junts baja dos. Se queda en cinco.",[E('por',who='puigdemont',label='JUNTS',x=50,y=32,w=420),E('tape',tx='JUNTS 5 (−2)',x=50,y=54,fs=100,rot=2,at=1)]),
 ("El PNV pierde dos: tres escaños. Bildu sube uno: siete.",[E('tape',tx='PNV 3 (−2)',x=50,y=28,fs=100,rot=-2),E('tape',tx='BILDU 7 (+1)',x=50,y=44,fs=100,rot=2,at=1)]),
 ("Adelante Andalucía entra con cuatro. Y el BNG sube a tres.",[E('tape',tx='ADELANTE ANDALUCÍA 4',x=50,y=28,fs=80,rot=-2),E('tape',tx='BNG 3 (+2)',x=50,y=44,fs=100,rot=2,at=1)]),
 ("Y Podemos se queda fuera del Congreso.",[E('por',who='montero',label='PODEMOS',x=50,y=32,w=420),E('tape',tx='PODEMOS 0',x=50,y=54,fs=110,rot=-2,at=1)]),
 ("¿Quién te ha sorprendido más? Comenta.",[E('tape',tx='¿QUIÉN TE SORPRENDE?',x=50,y=36,fs=84)])],
 '2026-11-30T13:00:00+01:00','Los pequeños: quién sube y quién baja',INT+'. Fotos: Wikimedia Commons','#29N #ERC #Junts',
 portada={'titulo':'Los *pequeños*','who':['rufian','puigdemont','montero'],'sello':'QUIÉN SUBE Y QUIÉN BAJA'})
V['slp_258_f3_senado']=fmt('slp_258_f3_senado','f3',[
 ("El dato que casi nadie ha visto: Vox no saca ni un senador.",[E('stat',tx='VOX: 0',sub='SENADORES ELECTOS',x=50,y=38,w=700,h=260,fs=150),E('por',who='abascal',x=50,y=68,w=320)]),
 ("En el Senado se eligen doscientos nueve senadores. Y el PP arrasa: ciento veintiséis, más dos con UPN.",[E('stat',tx='PP 126 + 2',sub='DE 209 ELECTOS',x=50,y=38,w=760,h=260,fs=130),E('por',who='feijoo',label='PP',x=50,y=68,w=320)]),
 ("El PSOE y sus aliados, unos setenta. ERC y Bildu, nueve.",[E('card',title='SENADO · ELECTOS',lines=[{'a':'PP (+UPN)','b':'128','hl':1},{'a':'PSOE y aliados','b':'≈70'},{'a':'ERC-Bildu','b':'9'},{'a':'Vox','b':'0'}],x=50,y=48,w=860,h=560)]),
 ("¿Por qué? En el Senado ganan casi siempre los dos partidos más votados de cada provincia.",[E('stat',tx='3 + 1',sub='REPARTO HABITUAL POR PROVINCIA',x=50,y=44,w=860,h=280,fs=130)]),
 ("Con los que designan las comunidades, el PP tendrá mayoría absoluta también en el Senado.",[E('stat',tx='MAYORÍA ABSOLUTA',sub='PP EN EL SENADO',x=50,y=40,w=820,h=260,fs=100),E('por',who='feijoo',x=50,y=68,w=300)]),
 ("¿Lo sabías? Comenta y síguenos.",[E('stat',tx='¿LO SABÍAS?',x=50,y=44,w=700,h=240,fs=130)])],
 '2026-11-30T14:30:00+01:00','Vox no saca ni un senador',INT+' (Senado, 99,36 %); Infobae (designados)','#29N #Senado #Vox',
 portada={'titulo':'Vox: *0* senadores','who':['abascal','feijoo'],'sello':'EL SENADO'})
V['slp_259_f5_mapa']=fmt('slp_259_f5_mapa','f5',[
 ("PP contra PSOE: dónde ha ganado cada uno.",[E('vs',x=50,y=58,keep=1),E('pill',tx='PP',x=25,y=20,keep=1),E('pill',tx='PSOE',x=75,y=20,bg='#E30613',keep=1),E('por',who='feijoo',x=25,y=40,w=360),E('por',who='sanchez',x=75,y=40,w=360)]),
 ("El PP gana en la mayoría de provincias de España.",[E('por',who='feijoo',label='PP',x=25,y=40,w=360),E('stat',tx='MAYORÍA DE PROVINCIAS',x=25,y=68,w=440,h=200,fs=56,at=1)]),
 ("El PSOE gana en Cataluña entera, en Álava y Vizcaya, en Navarra, en Cáceres, en Las Palmas y en Melilla.",[E('por',who='sanchez',label='PSOE',x=75,y=34,w=340),E('card',title='GANA EL PSOE',lines=[{'a':'Cataluña (4)'},{'a':'Álava y Vizcaya'},{'a':'Navarra · Cáceres'},{'a':'Las Palmas · Melilla'}],x=75,y=66,w=500,h=440,at=1)]),
 ("En votos: el PP, treinta y dos coma cinco por ciento. El PSOE, veintiocho coma nueve.",[E('stat',tx='32,5 %',x=25,y=60,w=380,h=200,fs=110),E('stat',tx='28,9 %',x=75,y=60,w=380,h=200,fs=110,at=1)]),
 ("En escaños: ciento treinta y dos contra ciento dieciséis.",[E('stat',tx='132',x=25,y=60,w=360,h=200,fs=130),E('stat',tx='116',x=75,y=60,w=360,h=200,fs=130,at=1)]),
 ("¿Quién ha ganado en tu provincia? Comenta.",[E('big',tx='¿Y EN TU PROVINCIA?',x=50,y=44,fs=90,clear=1)])],
 '2026-11-30T16:00:00+01:00','PP vs PSOE: dónde gana cada uno','Infobae (directo 30/11) y Infodefensa (porcentajes); '+INT,'#29N #mapa #PP',
 portada={'titulo':'¿Dónde ganó el *PSOE*?','who':['feijoo','sanchez'],'sello':'PP VS PSOE'})
for k in ['slp_256_f5_vox','slp_257_f6_pequenos','slp_258_f3_senado','slp_259_f5_mapa']:print(k,'|',V[k])
