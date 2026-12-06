import sys,json;sys.path.insert(0,'engine')
from mk_fmt import fmt,E
H=[E('vs',x=50,y=58,keep=1),E('pill',tx='PP',x=25,y=20,keep=1),E('pill',tx='PSOE',x=75,y=20,bg='#E30613',keep=1)]
v=fmt('slp_280_f5_traspaso_reyes','f5',[
 ("Día de la Constitución en el Congreso. Sánchez promete un traspaso de poderes «absolutamente ejemplar».",H+[E('por',who='feijoo',x=25,y=40,w=360),E('por',who='sanchez',x=75,y=40,w=360,at=2),E('stat',tx='«ABSOLUTAMENTE EJEMPLAR»',sub='SÁNCHEZ',x=75,y=66,w=440,h=200,fs=50,at=9)]),
 ("Y reconoce: «A nadie le gusta perder unas elecciones».",[E('por',who='sanchez',x=75,y=40,w=360),E('stat',tx='«A NADIE LE GUSTA PERDER»',sub='SÁNCHEZ',x=75,y=66,w=440,h=200,fs=48,at=2)]),
 ("Y añade que el nuevo Gobierno encontrará «un país mucho mejor del que yo recibí en el año 2018».",[E('por',who='sanchez',x=75,y=40,w=360),E('stat',tx='«MUCHO MEJOR»',sub='QUE EN 2018',x=75,y=66,w=440,h=200,fs=64,at=4)]),
 ("Feijóo, por su parte, sobre la fecha: «es muy difícil que se pueda realizar una investidura antes del día seis».",[E('por',who='feijoo',x=25,y=40,w=360),E('stat',tx='«MUY DIFÍCIL»',sub='INVESTIDURA ANTES DE REYES',x=25,y=66,w=440,h=200,fs=64,at=6)]),
 ("Y sobre el pacto con Vox: «Vamos a tener discreción, no opacidad».",[E('por',who='feijoo',x=25,y=40,w=360),E('stat',tx='«DISCRECIÓN, NO OPACIDAD»',sub='FEIJÓO, SOBRE VOX',x=25,y=66,w=440,h=200,fs=48,at=5)]),
 ("La única fecha fija: el veintitrés de diciembre se constituyen las Cortes.",[E('stat',tx='23-D',sub='CORTES',x=25,y=66,w=400,h=200,fs=100,at=3),E('stat',tx='6-E',sub='REYES',x=75,y=66,w=400,h=200,fs=100,at=8,c='#C8F53C')]),
 ("¿Habrá investidura de Feijóo antes de Reyes? Comenta sí o no.",[E('big',tx='¿INVESTIDURA ANTES DE REYES?',sub='SÍ O NO',x=50,y=40,fs=90,clear=1)]),
],'2026-12-07T09:00:00+01:00','Sánchez y Feijóo, el día de la Constitución','Europa Press vía Diario Siglo XXI y PressDigital (6-12-2026); El Ideal Gallego (6-12-2026)','#feijoo #sanchez #investidura',
 portada={'titulo':'Traspaso «*ejemplar*» e investidura «muy difícil»','who':['feijoo','sanchez'],'sello':'PP VS PSOE'})
json.dump([v],open(sys.argv[1],'w'),ensure_ascii=False);print(v);print(len(v.split()))
