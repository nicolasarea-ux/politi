import sys,json;sys.path.insert(0,'engine')
from mk_fmt import fmt,E
H=[E('vs',x=50,y=58,keep=1),E('pill',tx='PP',x=25,y=20,keep=1),E('pill',tx='MONCLOA',x=75,y=20,w=380,bg='#E30613',keep=1)]
v=fmt('slp_281_f5_93_exigencias','f5',[
 ("Noventa y tres exigencias: lo que el equipo de Feijóo ha mandado a Moncloa para el traspaso de poderes.",H+[E('por',who='feijoo',x=25,y=40,w=360),E('por',who='sanchez',x=75,y=40,w=360,at=2),E('stat',tx='93',sub='EXIGENCIAS',x=25,y=66,w=400,h=200,fs=120,at=0)]),
 ("Entre ellas, que el Gobierno en funciones no conceda indultos ni haga nombramientos fuera de lo ordinario.",[E('por',who='feijoo',x=25,y=40,w=360),E('stat',tx='NO INDULTOS',sub='NI NOMBRAMIENTOS',x=25,y=66,w=440,h=200,fs=62,at=9)]),
 ("Y saber por adelantado lo que decide cada Consejo de Ministros.",[E('por',who='feijoo',x=25,y=40,w=360),E('stat',tx='CADA CONSEJO',sub='POR ADELANTADO',x=25,y=66,w=440,h=200,fs=60,at=2)]),
 ("La respuesta de Moncloa: no atenderá «peticiones ilegales o insidiosas».",[E('por',who='sanchez',x=75,y=40,w=360),E('stat',tx='«ILEGALES O INSIDIOSAS»',sub='FUENTES DE MONCLOA',x=75,y=66,w=440,h=200,fs=46,at=5)]),
 ("Las competencias en funciones «no las establece ni el gobierno entrante ni el gobierno saliente».",[E('por',who='sanchez',x=75,y=40,w=360),E('stat',tx='«NI ENTRANTE NI SALIENTE»',sub='MONCLOA',x=75,y=66,w=440,h=200,fs=46,at=4)]),
 ("El PP le reprocha falta de «elegancia» por la filtración.",[E('por',who='feijoo',x=25,y=40,w=360),E('stat',tx='«ELEGANCIA»',sub='EL PP, SOBRE LA FILTRACIÓN',x=25,y=66,w=440,h=200,fs=54,at=5)]),
 ("¿Debe Sánchez aceptar las exigencias de Feijóo? Comenta sí o no.",[E('big',tx='¿DEBE ACEPTARLAS?',sub='SÍ O NO',x=50,y=40,fs=100,clear=1)]),
],'2026-12-08T14:00:00+01:00','Las 93 exigencias de Feijóo y la respuesta de Moncloa','Infobae y Mundiario (7-12-2026); The Objective y Libertad Digital (7-12-2026); Ley 50/1997 del Gobierno, art. 21 (BOE)','#feijoo #sanchez #traspaso',
 portada={'titulo':'Las *93 exigencias* de Feijóo','who':['feijoo','sanchez'],'sello':'PP VS MONCLOA'})
json.dump([v],open(sys.argv[1],'w'),ensure_ascii=False);print(v);print(len(v.split()))
