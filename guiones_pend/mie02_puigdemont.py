import sys,json;sys.path.insert(0,'engine')
from mk_fmt import fmt,E
v=fmt('slp_276_f6_puigdemont_psoe','f6',[
 ("Puigdemont le pide al PSOE que deje gobernar a Feijóo. ¿Para qué?",[E('tape',tx='¿ABSTENCIÓN?',x=50,y=16,fs=110),E('por',who='puigdemont',label='PUIGDEMONT',x=50,y=42,w=440)]),
 ("Para que Vox no entre en el Gobierno. Lo ha dicho en una entrevista en El País.",[E('tape',tx='VOX, FUERA',x=50,y=16,fs=110),E('por',who='abascal',label='VOX',x=50,y=42,w=440)]),
 ("Según él, si el PSOE quería parar a la ultraderecha, ahora puede demostrar que iba de verdad.",[E('tape',tx='«IBA DE VERDAD»',x=50,y=16,fs=100),E('por',who='puigdemont',label='PUIGDEMONT EN EL PAÍS',x=50,y=42,w=440)]),
 ("Pero de Feijóo dice: no conozco al señor Feijóo, no me fío de él.",[E('tape',tx='«NO ME FÍO DE ÉL»',x=50,y=16,fs=92),E('por',who='feijoo',label='FEIJÓO',x=50,y=42,w=440)]),
 ("Las cuentas: el PP tiene ciento treinta y dos escaños. Con el PSOE absteniéndose, en la segunda votación le bastaría con más síes que noes.",[E('tape',tx='PP: 132',x=50,y=16,fs=120),E('stat',tx='SI EL PSOE SE ABSTIENE',x=50,y=38,w=860,h=170,fs=66,at=10),E('stat',tx='BASTAN MÁS SÍES QUE NOES',x=50,y=52,w=860,h=170,fs=64,at=17)]),
 ("El PSOE, de momento, lo descarta.",[E('tape',tx='RESPUESTA DEL PSOE',x=50,y=16,fs=90),E('stat',tx='LO DESCARTA',x=50,y=40,w=860,h=220,fs=100)]),
 ("¿Debería abstenerse el PSOE? Comenta sí o no.",[E('tape',tx='¿SÍ O NO?',x=50,y=16,fs=120),E('por',who='puigdemont',x=30,y=40,w=340),E('por',who='feijoo',x=70,y=40,w=340)])],
 '2026-12-02T20:00:00+01:00','Puigdemont pide al PSOE dejar gobernar a Feijóo','El País (entrevista, 2-12-2026), vía El Español, Crónica Global, Público y The Objective; Constitución, art. 99','#PSOE #Puigdemont #investidura',
 portada={'titulo':'Puigdemont: *abstención*','who':['puigdemont','feijoo'],'sello':'ÚLTIMA HORA'})
print(json.dumps(v,ensure_ascii=False))
