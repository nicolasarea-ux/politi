import sys;sys.path.insert(0,'engine')
from mk_fmt import fmt,E
H=[E('vs',x=50,y=58,keep=1),E('pill',tx='VOX',x=25,y=20,bg='#5BA02E',keep=1),E('pill',tx='JUNTAS',x=75,y=20,bg='#14213D',keep=1)]
v=fmt('slp_282_f5_cera_vox','f5',[
 ("Frenadas las credenciales de los diputados del veintinueve-N. El motivo: los recursos de Vox al voto exterior.",
  H+[E('por',who='abascal',label='VOX',x=25,y=40,w=360),E('stat',tx='FRENADO',sub='CREDENCIALES',x=75,y=40,w=400,h=200,fs=70,at=0)]),
 ("Vox ha recurrido en todas las provincias: dice que el voto exterior del PSOE casi se ha duplicado.",
  [E('por',who='abascal',label='VOX',x=25,y=40,w=360),E('stat',tx='×2',sub='VOTO EXTERIOR PSOE · SEGÚN VOX',x=25,y=66,w=440,h=200,fs=120,at=10),E('stat',tx='TODAS',sub='LAS PROVINCIAS',x=75,y=40,w=400,h=200,fs=90,at=3)]),
 ("Lo llama «desproporcionado e injustificado».",
  [E('por',who='abascal',label='VOX',x=25,y=40,w=360),E('stat',tx='«DESPROPORCIONADO E INJUSTIFICADO»',sub='VOX (BUXADÉ)',x=25,y=66,w=460,h=200,fs=40,at=0)]),
 ("Las primeras juntas, como Córdoba o A Coruña, ya lo han rechazado.",
  [E('stat',tx='RECHAZADO',sub='CÓRDOBA · A CORUÑA',x=75,y=40,w=420,h=200,fs=66,at=3)]),
 ("Ahora decide la Junta Electoral Central, entre el viernes y el martes.",
  [E('stat',tx='11-15 DIC',sub='JUNTA ELECTORAL CENTRAL',x=75,y=40,w=420,h=200,fs=76,at=2)]),
 ("Vox dice que no frenará las Cortes del veintitrés de diciembre.",
  [E('por',who='abascal',label='VOX',x=25,y=40,w=360),E('stat',tx='23-D',sub='SE CONSTITUYEN LAS CORTES',x=75,y=40,w=420,h=200,fs=110,at=6)]),
 ("¿Debe la Junta revisar el voto exterior? Comenta sí o no.",
  [E('big',tx='¿REVISAR EL VOTO EXTERIOR?',sub='SÍ O NO',x=50,y=40,fs=90,clear=1,at=0)]),
],'2026-12-10T14:00:00+01:00','Vox recurre el voto exterior: qué pasa ahora',
 'EFE vía Estrella Digital y Demócrata (9-12-2026); Diario de León (9-12-2026); LOREG',
 '#votoCERA #juntaelectoral #vox #congreso',
 portada={'titulo':'Vox recurre el *voto exterior*','who':['abascal'],'sello':'ÚLTIMA HORA'})
print(v)
