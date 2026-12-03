import sys,json;sys.path.insert(0,'engine')
from mk_fmt import fmt,E
v=fmt('slp_277_f6_uco_sanchez','f6',[
 ("La UCO pide investigar a Pedro Sánchez. ¿Qué dice el informe?",[E('tape',tx='¿INVESTIGAR A SÁNCHEZ?',x=50,y=16,fs=92),E('por',who='sanchez',label='PEDRO SÁNCHEZ',x=50,y=42,w=460)]),
 ("Habla de indicios de un papel relevante y de responsabilidad en la trama del caso Leire.",[E('tape',tx='«PAPEL RELEVANTE»',x=50,y=16,fs=100),E('stat',tx='CASO LEIRE',sub='INFORME DE LA UCO',x=50,y=40,w=820,h=240,fs=120)]),
 ("El informe lo tiene el juez Santiago Pedraz, de la Audiencia Nacional.",[E('tape',tx='AUDIENCIA NACIONAL',x=50,y=16,fs=96),E('stat',tx='JUEZ PEDRAZ',sub='TIENE EL INFORME',x=50,y=40,w=900,h=240,fs=92)]),
 ("Sánchez responde en un comunicado: las valoraciones son absolutamente falsas.",[E('tape',tx='«ABSOLUTAMENTE FALSAS»',x=50,y=16,fs=84),E('por',who='sanchez',label='COMUNICADO DE SÁNCHEZ',x=50,y=42,w=460)]),
 ("Y añade: yo no me he reunido nunca con las personas que se refieren en ese informe.",[E('tape',tx='«NO ME HE REUNIDO NUNCA»',x=50,y=16,fs=80),E('por',who='sanchez',label='2-12-2026',x=50,y=42,w=460)]),
 ("Ahora el juez decide: investigarle, no hacerlo o esperar. Y como está aforado, lo tendría que investigar el Supremo.",[E('tape',tx='¿Y AHORA?',x=50,y=16,fs=120),E('card',title='EL JUEZ PUEDE',lines=[{'a':'1','b':'INVESTIGARLE'},{'a':'2','b':'NO HACERLO'},{'a':'3','b':'ESPERAR','hl':1}],x=50,y=40),E('stat',tx='AFORADO: SUPREMO',x=50,y=54,w=820,h=150,fs=70,at=10)]),
 ("De momento no está imputado. ¿Debería investigarle el juez? Comenta sí o no.",[E('tape',tx='¿SÍ O NO?',x=50,y=16,fs=120),E('stat',tx='NO IMPUTADO',sub='DE MOMENTO',x=50,y=40,w=900,h=240,fs=88)])],
 '2026-12-03T13:00:00+01:00','El informe de la UCO sobre Sánchez, en 30 segundos','EFE vía Infobae, The Objective, Mundiario y Telecinco (2 y 3-12-2026); Constitución, art. 102','#Sanchez #UCO #casoLeire',
 portada={'fs':118,'titulo':'*Informe UCO* sobre Sánchez','who':['sanchez'],'sello':'ÚLTIMA HORA'})
print(json.dumps(v,ensure_ascii=False))
