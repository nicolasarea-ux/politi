import sys,json;sys.path.insert(0,'engine')
from mk_fmt import fmt,E
V={}
V['slp_274_f6_vox_dentro_fuera']=fmt('slp_274_f6_vox_dentro_fuera','f6',[
 ("¿Vox dentro o fuera del Gobierno? Hoy, a las puertas de Génova, cada uno dice una cosa.",[E('tape',tx='¿DENTRO O FUERA?',x=50,y=16,fs=104),E('por',who='feijoo',label='PP',x=30,y=40,w=380),E('por',who='abascal',label='VOX',x=70,y=40,w=380,at=2)]),
 ("Vox, por boca de Ignacio Garriga: «si el PP lee bien el resultado electoral del veintinueve-N, no tiene otra opción que llegar a un acuerdo programático con Vox».",[E('tape',tx='VOX · GARRIGA',x=50,y=16,fs=100),E('por',who='abascal',label='VOX',x=50,y=34,w=400),E('tape',tx='«NO TIENE OTRA OPCIÓN»',x=50,y=54,fs=74,rot=-2,at=12)]),
 ("Y añade: «Un cambio de ciento ochenta grados».",[E('por',who='abascal',x=50,y=30,w=400),E('tape',tx='«UN CAMBIO DE 180 GRADOS»',x=50,y=54,fs=70,rot=2,at=1)]),
 ("En el PP, Xavier García Albiol admite que el cambio «pasa necesariamente por un entendimiento con Vox».",[E('tape',tx='PP · ALBIOL',x=50,y=16,fs=100),E('por',who='feijoo',label='PP',x=50,y=34,w=400),E('tape',tx='«ENTENDIMIENTO CON VOX»',x=50,y=54,fs=72,rot=-2,at=8)]),
 ("¿Con qué fórmula? «Cuando se negocie se verá».",[E('por',who='feijoo',x=50,y=30,w=400),E('tape',tx='«CUANDO SE NEGOCIE SE VERÁ»',x=50,y=54,fs=66,rot=2,at=3)]),
 ("Y el valenciano Pérez Llorca prefiere a Vox fuera, aunque pide «explorar todas las posibilidades».",[E('tape',tx='PP · PÉREZ LLORCA',x=50,y=16,fs=90),E('por',who='feijoo',x=30,y=38,w=340),E('por',who='abascal',x=70,y=38,w=340),E('tape',tx='«TODAS LAS POSIBILIDADES»',x=50,y=54,fs=70,rot=-2,at=9)]),
 ("¿Debe Vox entrar en el Gobierno? Comenta sí o no.",[E('tape',tx='¿VOX EN EL GOBIERNO?',x=50,y=17,fs=86),E('por',who='feijoo',x=30,y=40,w=340),E('por',who='abascal',x=70,y=40,w=340),E('tape',tx='SÍ O NO',x=50,y=56,fs=100,rot=2)])],
 '2026-12-01T20:00:00+01:00','Vox dentro o fuera: lo que se dijo hoy en Génova','El Nacional (directo 1-12-2026: Garriga 11:46 vía EFE/RAC1, Albiol 11:54, Pérez Llorca 12:13)','#PP #Vox #Feijoo',
 portada={'titulo':'Vox, ¿*dentro* o fuera?','who':['feijoo','abascal'],'sello':'HOY EN GÉNOVA'})
V['slp_275_f5_abstencion']=fmt('slp_275_f5_abstencion','f5',[
 ("¿Se abstendrá el PSOE para que Feijóo gobierne sin Vox? Los dos lados lo descartan.",[E('vs',x=50,y=58,keep=1),E('pill',tx='PP',x=25,y=20,keep=1),E('pill',tx='PSOE',x=75,y=20,bg='#E30613',keep=1),E('por',who='feijoo',x=25,y=40,w=360),E('por',who='sanchez',x=75,y=40,w=360,at=4)]),
 ("El portavoz del PP, Borja Sémper, lo llama «ciencia ficción».",[E('por',who='feijoo',x=25,y=40,w=360),E('stat',tx='«CIENCIA FICCIÓN»',sub='SÉMPER (PP)',x=25,y=66,w=440,h=200,fs=60,at=6)]),
 ("Y fuentes del PP a Infobae: «No esperamos nada del PSOE».",[E('por',who='feijoo',x=25,y=40,w=360),E('stat',tx='«NO ESPERAMOS NADA»',sub='FUENTES DEL PP',x=25,y=66,w=440,h=200,fs=54,at=5)]),
 ("Desde el PSC, Ferran Pedret lo ve «imposible»: «El PP ya ha decidido hace tiempo ligarse a Vox».",[E('por',who='sanchez',x=75,y=40,w=360),E('stat',tx='«IMPOSIBLE»',sub='PEDRET (PSC)',x=75,y=66,w=440,h=200,fs=70,at=6)]),
 ("Sin el PSOE, las cuentas pasan por Vox: ciento treinta y dos más cincuenta y dos, ciento ochenta y cuatro.",[E('stat',tx='132 + 52',sub='PP + VOX',x=25,y=66,w=440,h=200,fs=90),E('stat',tx='184',sub='MAYORÍA: 176',x=75,y=66,w=440,h=200,fs=110,at=10,c='#C8F53C')]),
 ("¿Hace bien el PSOE en no abstenerse? Comenta sí o no.",[E('big',tx='¿HACE BIEN EL PSOE?',sub='SÍ O NO',x=50,y=40,fs=100,clear=1)])],
 '2026-12-01T23:00:00+01:00','¿Abstención del PSOE? «Ciencia ficción»','El Nacional (directo 1-12-2026: Sémper vía Europa Press/Cadena SER; Pedret 12:24); Infobae (30-11-2026); resultados: Ministerio del Interior','#PSOE #PP #investidura',
 portada={'titulo':'¿Abstención? «*Ciencia ficción*»','who':['feijoo','sanchez'],'sello':'PP VS PSOE'})
json.dump(list(V.values()),open('/tmp/claude-0/-home-claude-politi/fb06f357-e12f-5cfc-9e4b-ae2a09493198/scratchpad/v2.json','w'),ensure_ascii=False)
for k,v in V.items():print(k,len(v.split()))
