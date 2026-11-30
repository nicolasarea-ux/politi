import sys,json;sys.path.insert(0,'engine')
from mk_fmt import fmt,E
SRC='El País vía Infobae y El Diario Alerta (30/11/2026, 11:28); citas del 29N: Libertad Digital y Telecinco'
V={}
V['slp_262_f6_sanchez_dimite']=fmt('slp_262_f6_sanchez_dimite','f6',[
 ("Última hora. Pedro Sánchez dimite como secretario general del PSOE.",[E('tape',tx='ÚLTIMA HORA',x=50,y=15,fs=100),E('por',who='sanchez',label='PEDRO SÁNCHEZ',x=50,y=40,w=520),E('tape',tx='SÁNCHEZ DIMITE',x=50,y=54,fs=100,rot=-2,at=1)]),
 ("Lo ha anunciado esta mañana, en la reunión de la dirección del partido. Menos de un día después de perder las elecciones.",[E('por',who='sanchez',x=50,y=30,w=420),E('tape',tx='LUNES · 11:28',x=50,y=50,fs=90,rot=2,at=1)]),
 ("El PSOE pasa a estar dirigido por una gestora. Hasta las elecciones municipales y autonómicas de mayo.",[E('tape',tx='GESTORA',x=50,y=26,fs=130,rot=-2),E('tape',tx='HASTA MAYO DE 2027',x=50,y=42,fs=80,rot=2,at=1)]),
 ("Después habrá un congreso extraordinario para elegir nuevo líder. Y de momento no hay sucesor claro.",[E('tape',tx='¿QUIÉN SERÁ EL SUCESOR?',x=50,y=30,fs=84,rot=-2),E('por',who='sanchez',x=50,y=50,w=320,at=1)]),
 ("Ojo: sigue siendo presidente en funciones hasta que haya nuevo Gobierno.",[E('por',who='sanchez',label='PRESIDENTE EN FUNCIONES',x=50,y=34,w=440),E('tape',tx='SIGUE EN FUNCIONES',x=50,y=54,fs=90,rot=-2,at=1)]),
 ("Anoche decía: «Volveremos a gobernar antes de lo que creen». Hoy se va. ¿Te lo esperabas? Comenta.",[E('tape',tx='«VOLVEREMOS A GOBERNAR»',x=50,y=26,fs=74,rot=-2),E('tape',tx='¿TE LO ESPERABAS?',x=50,y=44,fs=90,rot=2,at=1)])],
 '2026-11-30T12:15:00+01:00','ÚLTIMA HORA: Sánchez dimite',SRC,'#Sanchez #PSOE #dimision',
 portada={'titulo':'Sánchez *dimite*','who':['sanchez'],'sello':'ÚLTIMA HORA'})
H=[E('vs',x=50,y=58,keep=1),E('pill',tx='ANOCHE',x=25,y=20,keep=1),E('pill',tx='HOY',x=75,y=20,bg='#E30613',keep=1)]
V['slp_263_f5_anoche_hoy']=fmt('slp_263_f5_anoche_hoy','f5',[
 ("Sánchez anoche contra Sánchez hoy. Doce horas de diferencia.",H+[E('por',who='sanchez',x=25,y=40,w=360),E('por',who='sanchez',x=75,y=40,w=360)]),
 ("Anoche, en Ferraz: «Volveremos a gobernar antes de lo que creen».",[E('por',who='sanchez',x=25,y=40,w=360),E('stat',tx='«VOLVEREMOS A GOBERNAR»',x=25,y=68,w=460,h=200,fs=50,at=1)]),
 ("Y añadía: «Este final también será un nuevo principio».",[E('por',who='sanchez',x=25,y=40,w=360),E('stat',tx='«UN NUEVO PRINCIPIO»',x=25,y=68,w=460,h=200,fs=56,at=1)]),
 ("Hoy, a las once y media: dimite como secretario general del PSOE.",[E('por',who='sanchez',x=75,y=40,w=360),E('stat',tx='DIMITE',sub='SECRETARIO GENERAL',x=75,y=68,w=440,h=200,fs=90,at=1)]),
 ("El partido queda en manos de una gestora hasta mayo.",[E('stat',tx='LÍDER',x=25,y=60,w=380,h=200,fs=100),E('stat',tx='GESTORA',x=75,y=60,w=380,h=200,fs=100,at=1)]),
 ("¿Ha hecho bien en irse? Comenta sí o no.",[E('big',tx='¿HA HECHO BIEN?',x=50,y=44,fs=110,clear=1)])],
 '2026-11-30T12:45:00+01:00','Sánchez anoche vs Sánchez hoy',SRC,'#Sanchez #PSOE #dimision',
 portada={'titulo':'Anoche vs *hoy*','who':['sanchez','sanchez'],'sello':'SÁNCHEZ DIMITE'})
V['slp_264_f3_y_ahora_psoe']=fmt('slp_264_f3_y_ahora_psoe','f3',[
 ("Sánchez se va. ¿Y ahora qué pasa con el PSOE?",[E('stat',tx='SÁNCHEZ SE VA',x=50,y=36,w=760,h=240,fs=120),E('por',who='sanchez',x=50,y=64,w=340)]),
 ("Uno: una gestora dirige el partido hasta las elecciones de mayo de 2027.",[E('card',title='EL PLAN',lines=[{'a':'Gestora','b':'hasta mayo','hl':1},{'a':'Congreso extraordinario','b':'después'},{'a':'Sucesor','b':'sin nombre'}],x=50,y=46,w=860,h=440)]),
 ("Dos: Sánchez sigue de presidente en funciones hasta que haya nuevo Gobierno.",[E('stat',tx='EN FUNCIONES',sub='HASTA EL NUEVO GOBIERNO',x=50,y=44,w=800,h=260,fs=110)]),
 ("Tres: el PNV pide al PSOE que se abstenga para investir a Feijóo sin Vox.",[E('stat',tx='¿ABSTENCIÓN DEL PSOE?',sub='PROPUESTA DEL PNV',x=50,y=36,w=860,h=240,fs=84),E('por',who='feijoo',x=30,y=66,w=280),E('por',who='sanchez',x=70,y=66,w=280)]),
 ("Y el PP, por boca de Borja Sémper, dice: «Podrá ser con cualquier fórmula, no descartamos nada».",[E('por',who='feijoo',label='PP',x=50,y=32,w=380),E('stat',tx='«NO DESCARTAMOS NADA»',x=50,y=60,w=820,h=200,fs=84,at=1)]),
 ("¿Debería abstenerse el PSOE para dejar fuera a Vox? Comenta.",[E('stat',tx='¿DEBERÍA ABSTENERSE?',x=50,y=44,w=860,h=240,fs=90)])],
 '2026-11-30T13:45:00+01:00','¿Y ahora qué pasa con el PSOE?',SRC+'; Borja Sémper (PP) y Joseba Díez Antxustegi (PNV), vía El Diario Alerta','#PSOE #PNV #investidura',
 portada={'titulo':'¿Y ahora el *PSOE*?','who':['sanchez','feijoo'],'sello':'TRAS LA DIMISIÓN'})
for k,v in V.items():print(k,'|',v)
