import sys,json;sys.path.insert(0,'engine')
from mk_fmt import fmt,E
V={}
V['slp_265_f5_feijoo_abascal']=fmt('slp_265_f5_feijoo_abascal','f5',[
 ("Sánchez dimite. Y Feijóo y Abascal reaccionan de forma muy distinta.",[E('vs',x=50,y=58,keep=1),E('pill',tx='FEIJÓO',x=25,y=20,keep=1),E('pill',tx='ABASCAL',x=75,y=20,bg='#5BB12F',keep=1),E('por',who='feijoo',x=25,y=40,w=360),E('por',who='abascal',x=75,y=40,w=360)]),
 ("Feijóo: «Ante la dimisión de Sánchez solo cabe el respeto».",[E('por',who='feijoo',x=25,y=40,w=360),E('stat',tx='«SOLO CABE EL RESPETO»',x=25,y=68,w=460,h=200,fs=52,at=1)]),
 ("Y añade que «España pasa página».",[E('por',who='feijoo',x=25,y=40,w=360),E('stat',tx='«ESPAÑA PASA PÁGINA»',x=25,y=68,w=460,h=200,fs=52,at=1)]),
 ("Abascal: «Quien ha pasado página son los españoles porque han echado a Pedro Sánchez».",[E('por',who='abascal',x=75,y=40,w=360),E('stat',tx='«LE HAN ECHADO»',x=75,y=68,w=460,h=200,fs=60,at=1)]),
 ("Y va más allá: eso «de ninguna manera significa impunidad».",[E('por',who='abascal',x=75,y=40,w=360),E('stat',tx='«NO SIGNIFICA IMPUNIDAD»',x=75,y=68,w=460,h=200,fs=48,at=1)]),
 ("«No soy partidario de los indultos ni de las amnistías. Lo que merece Sánchez es un juicio justo.»",[E('por',who='abascal',x=75,y=40,w=360),E('stat',tx='«UN JUICIO JUSTO»',x=75,y=68,w=460,h=200,fs=60,at=1)]),
 ("¿Con quién estás más de acuerdo? Comenta.",[E('big',tx='¿CON QUIÉN ESTÁS?',x=50,y=44,fs=100,clear=1)])],
 '2026-11-30T20:30:00+01:00','Feijóo vs Abascal ante la dimisión de Sánchez','CMM (30/11/2026) y Noticias de Gipuzkoa / The Objective (Feijóo en X)','#Sanchez #Feijoo #Abascal',
 portada={'titulo':'«Un juicio *justo*»','who':['feijoo','abascal'],'sello':'REACCIONES A LA DIMISIÓN'})
V['slp_266_f6_gestora']=fmt('slp_266_f6_gestora','f6',[
 ("Sin Sánchez, ¿quién manda en el PSOE? Esto es lo que se sabe.",[E('tape',tx='¿QUIÉN MANDA?',x=50,y=17,fs=100),E('por',who='sanchez',label='SÁNCHEZ SE VA',x=50,y=42,w=460)]),
 ("El PSOE quiere reunir su Comité Federal este sábado para elegir una gestora.",[E('tape',tx='COMITÉ FEDERAL',x=50,y=26,fs=100,rot=-2),E('tape',tx='ESTE SÁBADO',x=50,y=40,fs=100,rot=2,at=1)]),
 ("Esa gestora dirigirá el partido hasta las elecciones de mayo. Después, congreso extraordinario.",[E('tape',tx='GESTORA → MAYO',x=50,y=26,fs=100,rot=-2),E('tape',tx='DESPUÉS: CONGRESO',x=50,y=40,fs=90,rot=2,at=1)]),
 ("Y un nombre que suena descartado: el PSC aclara que Salvador Illa no será el sucesor.",[E('tape',tx='ILLA, DESCARTADO',x=50,y=30,fs=100,rot=-2),E('tape',tx='SEGÚN EL PSC',x=50,y=44,fs=80,rot=2,at=1)]),
 ("Desde el Frente Amplio, Emilio Delgado le desea a Sánchez «toda la suerte del mundo».",[E('tape',tx='EMILIO DELGADO (FA)',x=50,y=26,fs=80,rot=2),E('tape',tx='«TODA LA SUERTE DEL MUNDO»',x=50,y=42,fs=70,rot=-2,at=1)]),
 ("¿Quién debería liderar ahora el PSOE? Comenta.",[E('tape',tx='¿QUIÉN DEBERÍA LIDERARLO?',x=50,y=36,fs=80,rot=-2)])],
 '2026-11-30T22:00:00+01:00','Sin Sánchez: ¿quién manda en el PSOE?','Infobae/Europa Press, Demócrata y Deia (Comité Federal); Telecinco (PSC sobre Illa); CMM (Emilio Delgado)','#PSOE #gestora #Sanchez',
 portada={'titulo':'¿Quién manda en el *PSOE*?','who':['sanchez'],'sello':'GESTORA EL SÁBADO'})
for k,v in V.items():print(k,'|',v)
