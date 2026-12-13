import sys;sys.path.insert(0,'engine')
from mk_fmt import fmt,E
H=[E('vs',x=50,y=58,keep=1),E('pill',tx='VOX',x=25,y=20,bg='#5BA02E',keep=1),E('pill',tx='JUNTA ELECTORAL',x=75,y=20,bg='#14213D',keep=1)]
v=fmt('slp_283_f5_jec_cera','f5',[
 ("Rechazados. La Junta Electoral Central tumba todos los recursos de Vox contra el voto exterior.",
  H+[E('por',who='abascal',label='VOX',x=25,y=40,w=360),E('stat',tx='RECHAZADOS',sub='TODOS LOS RECURSOS',x=75,y=40,w=420,h=200,fs=62,at=0)]),
 ("Vox había recurrido en treinta y cinco provincias.",
  [E('por',who='abascal',label='VOX',x=25,y=40,w=360),E('stat',tx='{35}',sub='PROVINCIAS RECURRIDAS',x=75,y=40,w=420,h=200,fs=120,at=4)]),
 ("Decía que la subida del PSOE en el voto exterior era «desproporcionada».",
  [E('por',who='abascal',label='VOX',x=25,y=40,w=360),E('stat',tx='«DESPROPORCIONADO»',sub='VOX SOBRE EL VOTO CERA',x=25,y=66,w=460,h=200,fs=44,at=4)]),
 ("La Junta responde que un resultado inesperado no demuestra irregularidades, y que no ve indicios suficientes. Parte de los recursos, además, llegaron tarde.",
  [E('stat',tx='SIN INDICIOS',sub='SUFICIENTES · SEGÚN LA JEC',x=75,y=40,w=420,h=200,fs=64,at=9),E('stat',tx='FUERA DE PLAZO',sub='PARTE DE LOS RECURSOS',x=75,y=66,w=440,h=190,fs=52,at=19)]),
 ("El PSOE celebra: «El sistema es sólido, mal que le pese a la coalición de la motosierra».",
  [E('stat',tx='«EL SISTEMA ES SÓLIDO»',sub='REBECA TORRÓ (PSOE), EN X',x=50,y=40,w=700,h=200,fs=52,at=3,clear=1)]),
 ("Ahora se proclaman los diputados. Si Vox quiere seguir, tendrá que ir al Tribunal Supremo. Y el veintitrés de diciembre se constituyen las Cortes.",
  [E('stat',tx='SUPREMO',sub='SIGUIENTE PASO SI VOX RECURRE',x=25,y=40,w=420,h=200,fs=72,at=8),E('stat',tx='23-D',sub='SE CONSTITUYEN LAS CORTES',x=75,y=40,w=420,h=200,fs=110,at=19)]),
 ("¿Debería Vox ir al Supremo? Comenta sí o no.",
  [E('big',tx='¿VOX AL SUPREMO?',sub='SÍ O NO',x=50,y=40,fs=100,clear=1,at=0)]),
],'2026-12-14T09:00:00+01:00','La Junta Electoral rechaza a Vox',
 'elDiario.es, Infobae/Europa Press, Demócrata y Cronista (12-12-2026)',
 '#votoCERA #juntaelectoral #vox #congreso',
 portada={'titulo':'La Junta *rechaza* a Vox','who':['abascal'],'sello':'VOTO EXTERIOR'})
print(v)
