import sys,json;sys.path.insert(0,'engine')
from mk_fmt import fmt,E
V={}
POD=lambda hl=None:E('podios',x=50,y=80,hl=hl)
V['slp_249_f6_abascal']=fmt('slp_249_f6_abascal','f6',[
 ("Abascal sale a hablar tras el resultado. Y lo primero que dice es esto.",[E('tape',tx='ABASCAL, ESTA NOCHE',x=50,y=17,fs=90),E('por',who='abascal',label='VOX',x=50,y=46,w=520)]),
 ("«Misión cumplida: se va, se va.»",[E('por',who='abascal',x=50,y=34,w=420),E('tape',tx='«MISIÓN CUMPLIDA:',x=50,y=58,fs=80,rot=-2),E('tape',tx='SE VA, SE VA»',x=50,y=68,fs=80,rot=2,at=1)]),
 ("«Se va porque le hemos echado todos juntos.»",[E('por',who='abascal',x=50,y=34,w=420),E('tape',tx='«LE HEMOS ECHADO',x=50,y=58,fs=80,rot=-2),E('tape',tx='TODOS JUNTOS»',x=50,y=68,fs=80,rot=2,at=1)]),
 ("Y presume: «Solo el avance de Vox ha podido echar a Pedro Sánchez».",[E('por',who='abascal',x=30,y=36,w=360),E('por',who='sanchez',x=70,y=36,w=360,at=1),E('tape',tx='«SOLO EL AVANCE DE VOX»',x=50,y=64,fs=70,rot=-2,at=2)]),
 ("Vox saca cincuenta y dos escaños. Diecinueve más que en 2023.",[E('por',who='abascal',label='VOX',x=50,y=38,w=440),E('tape',tx='52 ESCAÑOS (+19)',x=50,y=66,fs=90,rot=-2,at=1)]),
 ("Y el PP le necesita: juntos suman ciento ochenta y cinco. ¿Entrará Vox en el Gobierno? Comenta.",[E('por',who='feijoo',label='PP 133',x=30,y=38,w=360),E('por',who='abascal',label='VOX 52',x=70,y=38,w=360),E('tape',tx='¿VOX EN EL GOBIERNO?',x=50,y=66,fs=76,rot=-2,at=2)])],
 '2026-11-30T00:00:00+01:00','Abascal: «Misión cumplida, se va»','La Gaceta de Salamanca (directo 29N, 23:22) y Telemadrid; resultados: Ministerio del Interior','#29N #Abascal #Vox',
 portada={'titulo':'«Misión *cumplida*»','who':['abascal'],'sello':'ABASCAL, ESTA NOCHE'})
V['slp_250_f1_sanchez']=fmt('slp_250_f1_sanchez','f1',[
 ("Pedro Sánchez comparece en Ferraz. Y reconoce la derrota.",[E('por',who='sanchez',label='PSOE',x=50,y=38,w=460),POD('psoe')]),
 ("«El resultado no es el que esperábamos.»",[E('big',tx='«NO ES EL QUE',sub='ESPERÁBAMOS»',x=50,y=34,fs=130,subfs=100,subc='#F7D23E'),POD('psoe')]),
 ("«Es una noche triste para nuestro país, pero quiero reivindicar la esperanza.»",[E('por',who='sanchez',x=50,y=30,w=380),E('stat',tx='«NOCHE TRISTE»',sub='«QUIERO REIVINDICAR LA ESPERANZA»',x=50,y=56,w=860,h=230,fs=90,at=1)]),
 ("El PSOE se queda en ciento quince escaños. Seis menos que en 2023.",[E('big',tx='PSOE 115',sub='−6 VS 2023',x=50,y=36,fs=180,subfs=60,subc='#F7D23E'),POD('psoe')]),
 ("Y PP y Vox suman ciento ochenta y cinco. Si se ponen de acuerdo, Sánchez pasaría a la oposición.",[E('hemi',x=50,y=40),E('stat',tx='PP + VOX = 185',sub='MAYORÍA: 176',x=50,y=60,w=700,h=220,fs=96,at=2)]),
 ("¿Qué crees que hará ahora Sánchez? Comenta.",[E('big',tx='¿Y AHORA QUÉ?',x=50,y=36,fs=130),POD()])],
 '2026-11-30T00:30:00+01:00','Sánchez: «El resultado no es el que esperábamos»','La Gaceta de Salamanca (directo 29N, 23:23); resultados: Ministerio del Interior','#29N #Sanchez #PSOE',
 portada={'titulo':'«No es lo que *esperábamos*»','who':['sanchez'],'sello':'SÁNCHEZ, ESTA NOCHE'})
json.dump(V,open('/tmp/claude-0/scr/vdis.json','w'),ensure_ascii=False)
for k,v in V.items():print(k,'|',v)
