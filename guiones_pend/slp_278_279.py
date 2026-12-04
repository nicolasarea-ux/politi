import sys;sys.path.insert(0,'engine')
from mk_fmt import fmt,E
T=[]
T.append(fmt('slp_278_f3_fecha_investidura','f3',[
 ("Ya hay fecha en el horizonte para la investidura de Feijóo.",[E('stat',tx='15-20 ENERO',sub='VENTANA PARA LA INVESTIDURA',x=50,y=38,w=900,h=260,fs=120),E('por',who='feijoo',label='PP',x=50,y=66,w=320)]),
 ("La ha puesto Pedro Rollán, presidente del Senado, este jueves en Onda Madrid.",[E('card',title='PEDRO ROLLÁN',lines=[{'a':'CARGO','b':'PDTE. SENADO'},{'a':'DÓNDE','b':'ONDA MADRID','hl':1},{'a':'CUÁNDO','b':'JUEVES 3-D'}],x=50,y=46)]),
 ("Sus palabras: «Yo confío que entre el quince-veinte de enero podamos estar en el Congreso de los Diputados».",[E('stat',tx='«ENTRE EL 15-20 DE ENERO»',sub='PEDRO ROLLÁN',x=50,y=40,w=940,h=240,fs=72)]),
 ("Y él mismo lo admite: «Sé que es un timing muy ambicioso».",[E('stat',tx='«MUY AMBICIOSO»',sub='ROLLÁN',x=50,y=40,w=900,h=240,fs=96,c='#E30613')]),
 ("Primero, el veintitrés de diciembre se constituyen las Cortes. Después, consultas del Rey.",[E('card',title='CALENDARIO',lines=[{'a':'23 DIC','b':'CORTES','hl':1},{'a':'FIN DIC','b':'CONSULTAS DEL REY'},{'a':'ENERO','b':'INVESTIDURA'}],x=50,y=46)]),
 ("Su frase final: «No hay ni un minuto que perder». ¿Llegará Feijóo a mediados de enero? Comenta sí o no.",[E('stat',tx='«NI UN MINUTO QUE PERDER»',sub='¿SÍ O NO?',x=50,y=40,w=940,h=240,fs=78),E('por',who='feijoo',label='PP',x=50,y=68,w=300)]),
],'2026-12-04T20:00:00+01:00','Fecha para la investidura','Fuente: Catalunya Press / Onda Madrid (3-12-2026); Real Decreto 806/2026','#feijoo #investidura #senado #rollan #politica',
 portada={'titulo':'¿Investidura del *15 al 20* de enero?','who':['feijoo'],'sello':'FECHA'}))
T.append(fmt('slp_279_f6_vox_programa','f6',[
 ("Vox ya ha dicho qué quiere antes de dar su voto a Feijóo.",[E('tape',tx='LO QUE PIDE VOX',x=50,y=16,fs=80,rot=-2),E('por',who='abascal',label='VOX',x=50,y=38,w=480)]),
 ("Abascal lo resumió así: «Prioridad nacional, desregulación de la economía, remigración y rebajas fiscales».",[E('por',who='abascal',label='VOX',x=50,y=34,w=420),E('tape',tx='«PRIORIDAD NACIONAL»',x=50,y=52,fs=72,rot=-2,at=3)]),
 ("Lo llama su «programa de mínimos».",[E('tape',tx='«PROGRAMA DE MÍNIMOS»',x=50,y=30,fs=78,rot=2),E('por',who='abascal',label='VOX',x=50,y=46,w=360)]),
 ("¿Y el orden? Su secretario general, Ignacio Garriga: «Primero, el programa, después el Gobierno».",[E('tape',tx='«PRIMERO, EL PROGRAMA»',x=50,y=24,fs=78,rot=-2),E('tape',tx='«DESPUÉS EL GOBIERNO»',x=50,y=44,fs=78,rot=2,at=10)]),
 ("Feijóo y Abascal ya se reunieron el miércoles. Su comunicado: «Sin cláusulas ocultas, sin medias verdades».",[E('por',who='feijoo',label='PP',x=30,y=36,w=360),E('por',who='abascal',label='VOX',x=70,y=36,w=360),E('tape',tx='«SIN CLÁUSULAS OCULTAS»',x=50,y=54,fs=70,rot=-2,at=8)]),
 ("¿Debe entrar Vox en el Gobierno de Feijóo? Comenta sí o no.",[E('tape',tx='¿VOX EN EL GOBIERNO?',x=50,y=20,fs=80,rot=2),E('por',who='abascal',label='VOX',x=50,y=42,w=460)]),
],'2026-12-05T13:00:00+01:00','Las condiciones de Vox','Fuente: elDiario.es (30-11-2026), La Nación y Examedia (3-12-2026)','#vox #abascal #feijoo #pactos #politica',
 portada={'titulo':'Lo que *Vox* pide a Feijóo','who':['abascal'],'sello':'PACTO PP-VOX'}))
import json;json.dump(T,open('/tmp/s/textos.json','w'),ensure_ascii=False)
for t in T: print(t)
