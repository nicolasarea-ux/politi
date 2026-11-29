import sys;sys.path.insert(0,'engine')
from mk_fmt import fmt,E
V={}
FULL=lambda img,**k:E('pan',img='img/'+img,x=50,y=50,w=1080,h=1920,nob=1,**k)
L=lambda img,**k:E('pan',img='img/'+img,x=25,y=50,w=540,h=1920,nob=1,**k)
R=lambda img,**k:E('pan',img='img/'+img,x=75,y=50,w=540,h=1920,nob=1,**k)
CARD=lambda img,x,y,at=0:E('pan',img='img/'+img,x=x,y=y,w=360,h=360,round=40,at=at)
MON='Ministerio del Interior / La Moncloa, «Guía básica sobre las elecciones generales del 29N»'

# 12:30 · f2 amarillo · cómo votar
V['slp_230_f2_votar']=fmt('slp_230_f2_votar','f2',[
 ("Hoy se vota hasta las ocho de la tarde. Si no sabes cómo, te lo explico en cuatro pasos.",[E('step',n=0),E('big',tx='HASTA LAS 20:00',x=50,y=30,fs=120),E('emo',e='🗳️',x=50,y=48,fs=280,at=4)]),
 ("Uno: lleva tu documento. Vale el DNI, también el digital en la app MiDNI, el pasaporte o el carné de conducir con foto.",[E('step',n=1),E('card',title='DOCUMENTOS VÁLIDOS',lines=[{'a':'DNI físico','b':'✔'},{'a':'DNI en la app MiDNI','b':'✔','hl':1},{'a':'Pasaporte con foto','b':'✔'},{'a':'Carné de conducir con foto','b':'✔'}],x=50,y=34,w=840,h=480)]),
 ("Ojo: el resguardo del DNI en trámite no sirve.",[E('step',n=1),E('stat',tx='RESGUARDO DNI',sub='NO SIRVE',x=50,y=32,w=700,h=240,fs=86,c='#E30613'),E('emo',e='❌',x=50,y=50,fs=220,at=2)]),
 ("Dos: el Congreso. Papeleta blanca. Coges la del partido que quieras y la metes en su sobre.",[E('step',n=2),E('stat',tx='CONGRESO',sub='PAPELETA BLANCA',x=50,y=30,w=700,h=240,fs=100),E('emo',e='📄',x=50,y=48,fs=260,at=4)]),
 ("Tres: el Senado. Papeleta sepia. Aquí marcas con una cruz a las personas, no al partido.",[E('step',n=3),E('stat',tx='SENADO',sub='PAPELETA SEPIA',x=50,y=30,w=700,h=240,fs=100,c='#B08D57'),E('emo',e='✍️',x=50,y=48,fs=260,at=4)]),
 ("En casi toda España, hasta tres. En Gran Canaria, Tenerife, Mallorca, Ceuta y Melilla, hasta dos. Y en las islas menores, uno.",[E('step',n=3),E('card',title='¿CUÁNTOS MARCO?',lines=[{'a':'Casi toda España','b':'3','hl':1},{'a':'Gran Canaria, Tenerife, Mallorca, Ceuta, Melilla','b':'2'},{'a':'Islas menores','b':'1'}],x=50,y=34,w=880,h=440)]),
 ("Cuatro: das tu nombre a la mesa, comprueban el censo y metes cada sobre en su urna.",[E('step',n=4),E('emo',e='🪪',x=32,y=34,fs=240),E('emo',e='🗳️',x=68,y=34,fs=240,at=5)]),
 ("¿Trabajas hoy? Tienes hasta cuatro horas libres y pagadas para ir a votar.",[E('step',n=5),E('stat',tx='4 HORAS',sub='LIBRES Y PAGADAS',x=50,y=32,w=700,h=240,fs=110),E('emo',e='⏰',x=50,y=50,fs=200,at=3)]),
 ("Guárdalo y mándaselo a quien vote por primera vez. Hoy son más de un millón y medio.",[E('step',n=5),E('big',tx='¿Y TÚ?',x=50,y=34,fs=150),E('stat',tx='1.615.127',sub='VOTAN POR PRIMERA VEZ',x=50,y=52,w=700,h=220,fs=100,at=3)])],
 '2026-11-29T12:30:00+01:00','Cómo votar hoy en 4 pasos',MON,'#29N #elecciones #votar',
 portada={'titulo':'Cómo votar *hoy*','emo':'🗳️','sello':'EN 4 PASOS'})

# 13:30 · f6 collage · curiosidades del día
V['slp_231_f6_curiosidades']=fmt('slp_231_f6_curiosidades','f6',[
 ("Cinco cosas que no sabías del día de hoy. La tercera casi nadie la sabe.",[E('tape',tx='HOY 29N',x=50,y=17,fs=110),E('emo',e='🗳️',x=50,y=40,fs=320)]),
 ("Uno: hoy pueden votar treinta y ocho millones setecientas mil personas.",[E('big',tx='UNO',x=50,y=16,fs=70),E('tape',tx='38.728.356',x=50,y=24,fs=100),E('emo',e='👥',x=50,y=45,fs=300,at=3)]),
 ("Dos: casi dos millones ochocientas mil viven fuera de España.",[E('big',tx='DOS',x=50,y=16,fs=70),E('tape',tx='2.769.645',x=50,y=24,fs=100),E('emo',e='✈️',x=50,y=45,fs=300,at=3),E('tape',tx='DESDE EL EXTRANJERO',x=50,y=62,fs=56,rot=2,at=4)]),
 ("Tres: si te tocó estar en la mesa y no vas sin causa justificada, te puede caer de tres meses a un año de prisión.",[E('big',tx='TRES',x=50,y=16,fs=70),E('tape',tx='MESA ELECTORAL',x=50,y=24,fs=96),E('emo',e='⛓️',x=50,y=44,fs=280,at=3),E('tape',tx='3 MESES – 1 AÑO',x=50,y=62,fs=64,rot=-2,at=6)]),
 ("Cuatro: los que sí van cobran una dieta y al día siguiente trabajan cinco horas menos.",[E('big',tx='CUATRO',x=50,y=16,fs=70),E('tape',tx='DIETA + 5 HORAS',x=50,y=24,fs=96),E('emo',e='💶',x=38,y=44,fs=240),E('emo',e='😴',x=66,y=46,fs=200,at=4)]),
 ("Cinco: un millón seiscientos mil jóvenes votan hoy por primera vez en unas generales.",[E('big',tx='CINCO',x=50,y=16,fs=70),E('tape',tx='1.615.127',x=50,y=24,fs=100),E('emo',e='🧑‍🎓',x=50,y=45,fs=300,at=3),E('tape',tx='PRIMERA VEZ',x=50,y=62,fs=64,rot=2,at=4)]),
 ("¿Tú votas hoy por primera vez? Dímelo en comentarios. Y síguenos: esta noche, resultados en directo.",[E('tape',tx='¿Y TÚ?',x=50,y=17,fs=110),E('emo',e='🙋',x=50,y=42,fs=320),E('tape',tx='RESULTADOS ESTA NOCHE',x=50,y=62,fs=60,rot=-2,at=4)])],
 '2026-11-29T13:30:00+01:00','5 cosas que no sabías del 29N',MON+'; LOREG art. 143','#29N #elecciones #curiosidades',
 portada={'titulo':'5 cosas que no sabías del *29N*','emo':'🗳️','sello':'LA 3ª NADIE LA SABE'})

# 14:30 · f3 oscuro tipo ley · voto nulo en el Senado
V['slp_232_f3_senado']=fmt('slp_232_f3_senado','f3',[
 ("Tu voto al Senado puede acabar en la basura por una sola cruz de más.",[E('emo',e='🗑️',x=50,y=48,fs=420)]),
 ("En el Senado no votas a un partido. Votas a personas, con una cruz.",[E('stat',tx='SENADO',sub='PAPELETA SEPIA',x=50,y=44,w=760,h=260,fs=110,c='#B08D57'),E('emo',e='✍️',x=50,y=64,fs=200,at=4)]),
 ("Y hay un máximo de cruces según dónde votes.",[E('card',title='MÁXIMO DE CRUCES',lines=[{'a':'Casi toda España','b':'3','hl':1},{'a':'Gran Canaria, Tenerife, Mallorca','b':'2'},{'a':'Ceuta y Melilla','b':'2'},{'a':'Islas menores','b':'1'}],x=50,y=48,w=880,h=560)]),
 ("Si marcas más de las permitidas, tu voto al Senado es nulo.",[E('stat',tx='MÁS CRUCES = NULO',x=50,y=46,w=820,h=220,fs=86,c='#E30613'),E('emo',e='❌',x=50,y=64,fs=220,at=3)]),
 ("Puedes marcar menos. Una o dos cruces también valen.",[E('stat',tx='MENOS CRUCES',sub='VÁLIDO',x=50,y=46,w=760,h=240,fs=96),E('emo',e='✅',x=50,y=64,fs=220,at=2)]),
 ("Y puedes mezclar candidatos de partidos distintos en la misma papeleta.",[E('emo',e='🔀',x=50,y=46,fs=360)]),
 ("Y en el Congreso, ojo: si tachas nombres o escribes en la papeleta, tu voto también puede ser nulo.",[E('card',title='CONGRESO · VOTO NULO',lines=[{'a':'Tachar nombres','hl':1},{'a':'Escribir en la papeleta'},{'a':'Papeletas de partidos distintos'}],x=50,y=48,w=860,h=480)]),
 ("Comparte esto con quien vote esta tarde. Y síguenos: esta noche, resultados en directo.",[E('emo',e='⚖️',x=50,y=46,fs=380)])],
 '2026-11-29T14:30:00+01:00','Tu voto al Senado puede ser nulo',MON+'; LOREG arts. 96 y 166','#29N #senado #votonulo',
 portada={'titulo':'Tu voto al Senado puede ser *nulo*','emo':'❌','sello':'OJO CON LAS CRUCES'})

# 16:30 · f5 versus · 1977 vs 2026
HEAD=[L('b_man.jpg',keep=1),R('b_woman.jpg',keep=1),E('vs',x=50,y=56,keep=1),E('pill',tx='1977',x=25,y=24,keep=1),E('pill',tx='2026',x=75,y=24,bg='#5b5fe0',keep=1)]
V['slp_234_f5_1977']=fmt('slp_234_f5_1977','f5',[
 ("Las primeras elecciones contra las de hoy. Mil novecientos setenta y siete contra dos mil veintiséis.",HEAD),
 ("Hoy, mismo horario que entonces: de nueve de la mañana a ocho de la tarde.",HEAD+[E('stat',tx='9:00 – 20:00',x=50,y=40,w=560,h=170,fs=84)]),
 ("Edad para votar: en 1977, veintiún años. Hoy, dieciocho.",[E('stat',tx='21 años',x=25,y=40,w=420,h=170,fs=84),E('stat',tx='18 años',x=75,y=40,w=420,h=170,fs=84,at=5)]),
 ("Quién podía votar: en 1977, unos veintitrés millones y medio. Hoy, más de treinta y ocho millones.",[E('stat',tx='23,5 M',x=25,y=40,w=420,h=170,fs=84),E('stat',tx='38,7 M',x=75,y=40,w=420,h=170,fs=84,at=7)]),
 ("Y en 1977 fue a votar casi el setenta y nueve por ciento.",[E('stat',tx='78,8 %',sub='PARTICIPACIÓN',x=25,y=40,w=440,h=200,fs=84)]),
 ("¿Hoy? A las dos se sabe el primer dato. Te lo traemos aquí.",[E('stat',tx='¿ ? %',sub='HOY 14:00',x=75,y=40,w=440,h=200,fs=84),E('emo',e='⏳',x=75,y=64,fs=170,at=3)]),
 ("En 1977, el recuento tardó dos días. Hoy, los primeros resultados llegan a partir de las nueve de la noche.",[E('stat',tx='2 DÍAS',x=25,y=40,w=420,h=170,fs=84),E('stat',tx='21:00',x=75,y=40,w=420,h=170,fs=84,at=8)]),
 ("Lo que no ha cambiado: trescientos cincuenta diputados. ¿Vas a votar hoy? Comenta sí o no.",[E('big',tx='350 DIPUTADOS',x=50,y=36,fs=110,clear=1),E('big',tx='¿VAS A VOTAR?',x=50,y=48,fs=90,at=6)])],
 '2026-11-29T16:30:00+01:00','1977 vs 2026: así se votaba','Última Hora, «Diez claves para recordar las primeras elecciones democráticas» (15-6-2017); '+MON+'. Ilustraciones: IA','#29N #1977 #elecciones',
 portada={'titulo':'1977 vs *2026*','emo':'🗳️','sello':'ASÍ SE VOTABA'})

# 17:30 · f4 ilustrado · qué pasa con tu papeleta
V['slp_235_f4_recuento']=fmt('slp_235_f4_recuento','f4',[
 ("Esto es lo que pasa con tu papeleta cuando cierran los colegios.",[FULL('a_queue.jpg'),E('emo',e='🗳️',x=50,y=30,fs=260,at=2)]),
 ("A las ocho, el presidente de la mesa anuncia que se acaba la votación.",[FULL('a_queue.jpg'),E('stat',tx='20:00',x=50,y=30,w=520,h=220,fs=120,at=2)]),
 ("Votan los que ya estaban dentro. Y los últimos en votar son los miembros de la mesa.",[FULL('a_queue.jpg')]),
 ("Se abre la urna. Y el presidente saca las papeletas una a una y las lee en voz alta.",[FULL('a_queue.jpg'),E('emo',e='📣',x=50,y=30,fs=220,at=3)]),
 ("Cualquiera puede quedarse a mirar. El recuento es público.",[FULL('a_queue.jpg'),E('stat',tx='RECUENTO PÚBLICO',x=50,y=30,w=700,h=200,fs=80,at=1)]),
 ("Se firma el acta, y los datos van al Ministerio del Interior.",[FULL('a_congreso.jpg')]),
 ("Los primeros resultados provisionales llegan a partir de las nueve de la noche.",[FULL('a_congreso.jpg'),E('stat',tx='21:00',sub='RESULTADOS PROVISIONALES',x=50,y=30,w=700,h=240,fs=120,at=2)]),
 ("Pero el oficial es el escrutinio del cuatro al siete de diciembre. Y las Cortes se constituyen el veintitrés.",[FULL('a_congreso.jpg'),E('stat',tx='4–7 DIC',sub='ESCRUTINIO · CORTES 23 DIC',x=50,y=30,w=700,h=240,fs=110,at=4)]),
 ("Esta noche te traemos los resultados aquí, en directo. Síguenos para no perdértelos.",[FULL('a_congreso.jpg')])],
 '2026-11-29T17:30:00+01:00','Qué pasa con tu papeleta a las 20:00',MON+'; LOREG arts. 88 y 95. Ilustraciones: IA','#29N #recuento #elecciones',
 portada={'titulo':'Qué pasa con tu *papeleta*','emo':'🗳️','sello':'A LAS 20:00'})

# 19:30 · f1 plató · cómo seguir la noche
POD=lambda hl=None:E('podios',x=50,y=80,hl=hl)
V['slp_236_f1_noche']=fmt('slp_236_f1_noche','f1',[
 ("En media hora cierran los colegios. Así va a ser la noche electoral.",[E('hemi',x=50,y=45)]),
 ("A las ocho: cierran las urnas. Y se pueden publicar los primeros sondeos a pie de urna.",[E('big',tx='20:00',sub='CIERRE Y SONDEOS',x=50,y=36,fs=200,subfs=64,subc='#F7D23E'),POD()]),
 ("Ojo: un sondeo no es un resultado. Es una estimación.",[E('stat',tx='SONDEO ≠ RESULTADO',x=50,y=40,w=820,h=220,fs=76),POD()]),
 ("A partir de las nueve: resultados provisionales del Ministerio del Interior, mesa a mesa.",[E('big',tx='21:00',sub='RESULTADOS PROVISIONALES',x=50,y=36,fs=200,subfs=60,subc='#F7D23E'),POD()]),
 ("El número mágico: ciento setenta y seis. Es la mayoría absoluta en el Congreso.",[E('hemi',x=50,y=45),E('stat',tx='176',sub='MAYORÍA ABSOLUTA',x=50,y=62,w=560,h=220,fs=120,at=3)]),
 ("Si nadie llega, toca pactar. Y eso puede tardar semanas.",[E('emo',e='🤝',x=50,y=40,fs=320),POD()]),
 ("Estos cuatro se juegan hoy la Moncloa. ¿Quién crees que gana? Te leo en comentarios.",[E('big',tx='¿QUIÉN GANA?',x=50,y=36,fs=130),POD()]),
 ("Desde las ocho, resultados aquí cada hora. Activa las notificaciones.",[E('big',tx='RESULTADOS AQUÍ',sub='CADA HORA',x=50,y=36,fs=110,subfs=70,subc='#F7D23E'),POD()])],
 '2026-11-29T19:30:00+01:00','Cómo seguir la noche electoral',MON+'; LOREG art. 69.7','#29N #nocheelectoral #elecciones',
 portada={'titulo':'La noche *electoral*','who':['feijoo','sanchez','abascal','colau'],'sello':'176 ESCAÑOS'})

import json;json.dump(V,open('/tmp/claude-0/scr/vf3.json','w'),ensure_ascii=False)
for k,v in V.items(): print(k,len(v))
