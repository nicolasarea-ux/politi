import sys,json;sys.path.insert(0,'engine')
from mk_fmt import fmt,E
v=fmt('slp_276_f6_puigdemont_psoe','f6',[
 ("Puigdemont le pide al PSOE que deje gobernar a Feijóo. ¿Para qué?",[E('tape',tx='PUIGDEMONT AL PSOE',x=50,y=16,fs=80,rot=-2),E('por',who='puigdemont',label='CARLES PUIGDEMONT',x=50,y=36,w=460),E('tape',tx='PIDE ABSTENCIÓN',x=50,y=53,fs=90,rot=2,at=6)]),
 ("Para que Vox no entre en el Gobierno. Lo ha dicho en una entrevista en El País.",[E('tape',tx='OBJETIVO: VOX FUERA',x=50,y=16,fs=80,rot=-2),E('por',who='abascal',label='SANTIAGO ABASCAL',x=50,y=36,w=420),E('tape',tx='ENTREVISTA EN EL PAÍS',x=50,y=53,fs=70,rot=2,at=10)]),
 ("Según él, si el PSOE quería parar a la ultraderecha, ahora puede demostrar que iba de verdad.",[E('por',who='puigdemont',label='PUIGDEMONT',x=50,y=32,w=400),E('tape',tx='«IBA DE VERDAD»',x=50,y=52,fs=100,rot=-2,at=12)]),
 ("Pero de Feijóo dice: no conozco al señor Feijóo, no me fío de él.",[E('por',who='feijoo',label='ALBERTO NÚÑEZ FEIJÓO',x=50,y=32,w=420),E('tape',tx='«NO ME FÍO DE ÉL»',x=50,y=52,fs=95,rot=2,at=5)]),
 ("Las cuentas: el PP tiene ciento treinta y dos escaños. Con el PSOE absteniéndose, en la segunda votación le bastaría con más síes que noes.",[E('stat',tx='132',sub='ESCAÑOS DEL PP',x=50,y=32,w=560,h=240,fs=150),E('tape',tx='2.ª VOTACIÓN: MÁS SÍES QUE NOES',x=50,y=52,fs=60,rot=-2,at=10)]),
 ("El PSOE, de momento, lo descarta.",[E('tape',tx='RESPUESTA DEL PSOE',x=50,y=16,fs=80,rot=2),E('stat',tx='DESCARTADO',sub='DE MOMENTO',x=50,y=40,w=820,h=260,fs=120)]),
 ("¿Debería abstenerse el PSOE? Comenta sí o no.",[E('stat',tx='¿ABSTENCIÓN?',sub='SÍ O NO',x=50,y=40,w=820,h=260,fs=120)])],
 '2026-12-02T20:00:00+01:00','Puigdemont pide al PSOE dejar gobernar a Feijóo','El País (entrevista, 2-12-2026), vía El Español, Crónica Global, Público y The Objective; Constitución, art. 99','#PSOE #Puigdemont #investidura',
 portada={'titulo':'Puigdemont al PSOE: *abstenerse*','who':['puigdemont','feijoo'],'sello':'ÚLTIMA HORA'})
print(json.dumps(v,ensure_ascii=False))
