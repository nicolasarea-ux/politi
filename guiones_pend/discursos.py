import sys,json;sys.path.insert(0,'engine')
from mk_fmt import fmt,E
V={}
POD=lambda hl=None:E('podios',x=50,y=80,hl=hl)
V['slp_249_f6_abascal']=fmt('slp_249_f6_abascal','f6',[
 ("Abascal sale a hablar tras el resultado. Y lo primero que dice es esto.",[E('tape',tx='ABASCAL, ESTA NOCHE',x=50,y=17,fs=90),E('por',who='abascal',label='VOX',x=50,y=46,w=520)]),
 ("«Misión cumplida: se va, se va.»",[E('por',who='abascal',x=50,y=28,w=420),E('tape',tx='«MISIÓN CUMPLIDA:',x=50,y=54,fs=80,rot=-2),E('tape',tx='SE VA, SE VA»',x=50,y=54,fs=80,rot=2,at=1)]),
 ("«Se va porque le hemos echado todos juntos.»",[E('por',who='abascal',x=50,y=28,w=420),E('tape',tx='«LE HEMOS ECHADO',x=50,y=54,fs=80,rot=-2),E('tape',tx='TODOS JUNTOS»',x=50,y=54,fs=80,rot=2,at=1)]),
 ("Y presume: «Solo el avance de Vox ha podido echar a Pedro Sánchez».",[E('por',who='abascal',x=30,y=30,w=360),E('por',who='sanchez',x=70,y=30,w=360,at=1),E('tape',tx='«SOLO EL AVANCE DE VOX»',x=50,y=54,fs=70,rot=-2,at=2)]),
 ("Vox saca cincuenta y dos escaños. Diecinueve más que en 2023.",[E('por',who='abascal',label='VOX',x=50,y=32,w=440),E('tape',tx='52 ESCAÑOS (+19)',x=50,y=66,fs=90,rot=-2,at=1)]),
 ("Y el PP le necesita: juntos suman ciento ochenta y cinco. ¿Entrará Vox en el Gobierno? Comenta.",[E('por',who='feijoo',label='PP 133',x=30,y=32,w=360),E('por',who='abascal',label='VOX 52',x=70,y=32,w=360),E('tape',tx='¿VOX EN EL GOBIERNO?',x=50,y=54,fs=76,rot=-2,at=2)])],
 '2026-11-30T00:00:00+01:00','Abascal: «Misión cumplida, se va»','La Gaceta de Salamanca (directo 29N, 23:22) y Telemadrid; resultados: Ministerio del Interior','#29N #Abascal #Vox',
 portada={'titulo':'«Misión *cumplida*»','who':['abascal'],'sello':'ABASCAL, ESTA NOCHE'})
V['slp_250_f1_sanchez']=fmt('slp_250_f1_sanchez','f1',[
 ("En Ferraz, Sánchez comparece. Y reconoce la derrota.",[E('por',who='sanchez',label='PSOE',x=50,y=38,w=460),POD('psoe')]),
 ("«El resultado no es el que esperábamos.»",[E('big',tx='«NO ES EL QUE',sub='ESPERÁBAMOS»',x=50,y=34,fs=130,subfs=100,subc='#F7D23E'),POD('psoe')]),
 ("«Es una noche triste para nuestro país, pero quiero reivindicar la esperanza.»",[E('por',who='sanchez',x=50,y=30,w=380),E('stat',tx='«NOCHE TRISTE»',sub='«QUIERO REIVINDICAR LA ESPERANZA»',x=50,y=56,w=860,h=230,fs=90,at=1)]),
 ("Ha llamado a Feijóo para felicitarle.",[E('por',who='sanchez',x=30,y=38,w=360),E('por',who='feijoo',x=70,y=38,w=360,at=1),POD()]),
 ("Y avisa: «Volveremos a gobernar antes de lo que creen».",[E('por',who='sanchez',x=50,y=30,w=380),E('stat',tx='«VOLVEREMOS A GOBERNAR»',sub='«ANTES DE LO QUE CREEN»',x=50,y=56,w=880,h=230,fs=78,at=1)]),
 ("El PSOE se queda en ciento quince escaños, seis menos. Y PP y Vox suman ciento ochenta y cinco.",[E('hemi',x=50,y=40),E('stat',tx='PSOE 115 · PP + VOX 185',x=50,y=60,w=860,h=200,fs=72,at=2)]),
 ("¿Volverá Sánchez a gobernar? Comenta.",[E('big',tx='¿VOLVERÁ?',x=50,y=36,fs=150),POD()])],
 '2026-11-30T00:30:00+01:00','Sánchez: «Volveremos a gobernar antes de lo que creen»','Telecinco y OKDiario (directo 29N, 23:20-23:29); resultados: Ministerio del Interior','#29N #Sanchez #PSOE',
 portada={'titulo':'«Volveremos a *gobernar*»','who':['sanchez'],'sello':'SÁNCHEZ, ESTA NOCHE'})
json.dump(V,open('/tmp/claude-0/scr/vdis.json','w'),ensure_ascii=False)
for k,v in V.items():print(k,'|',v)
V2={}
V2['slp_251_f2_rufian']=fmt('slp_251_f2_rufian','f2',[
 ("Rufián sube con ERC. Pero no lo celebra.",[E('step',n=0),E('por',who='rufian',label='ERC',x=50,y=32,w=440),E('stat',tx='11 ESCAÑOS',sub='+4 VS 2023',x=50,y=54,w=520,h=200,fs=100,at=1)]),
 ("Dice que es «una mala noche».",[E('step',n=1),E('por',who='rufian',x=50,y=30,w=380),E('stat',tx='«UNA MALA NOCHE»',x=50,y=52,w=760,h=180,fs=90,at=1)]),
 ("Y suelta esto: «Seríamos extraterrestres si celebramos demasiado».",[E('step',n=2),E('por',who='rufian',x=50,y=30,w=380),E('stat',tx='«SERÍAMOS EXTRATERRESTRES»',x=50,y=52,w=880,h=180,fs=70,at=1)]),
 ("Sobre Abascal avisa: «puede llegar a ser vicepresidente».",[E('step',n=3),E('por',who='rufian',x=30,y=32,w=320),E('por',who='abascal',x=70,y=32,w=320,at=1),E('stat',tx='«PUEDE LLEGAR A SER VICEPRESIDENTE»',x=50,y=54,w=900,h=180,fs=56,at=2)]),
 ("Un Gobierno de PP y Vox, dice, sería «un reto mayúsculo».",[E('step',n=4),E('por',who='feijoo',label='PP 133',x=30,y=32,w=320),E('por',who='abascal',label='VOX 52',x=70,y=32,w=320),E('stat',tx='«UN RETO MAYÚSCULO»',x=50,y=54,w=760,h=180,fs=84,at=1)]),
 ("¿Tiene razón Rufián? Comenta.",[E('step',n=5),E('por',who='rufian',x=50,y=30,w=380),E('big',tx='¿TIENE RAZÓN?',x=50,y=52,fs=120)])],
 '2026-11-30T01:00:00+01:00','Rufián: «Seríamos extraterrestres si celebramos demasiado»','Telecinco y La Gaceta de Salamanca (directo 29N); resultados: Ministerio del Interior. Foto: Marcpuigperez, CC BY-SA 4.0','#29N #Rufian #ERC',
 portada={'titulo':'Rufián: «una *mala noche*»','who':['rufian'],'sello':'ERC 11 ESCAÑOS'})
for k,v in V2.items():print(k,'|',v)
V3={}
V3['slp_252_f6_trump']=fmt('slp_252_f6_trump','f6',[
 ("Trump ya ha reaccionado al resultado en España. Y se ha reído.",[E('tape',tx='TRUMP REACCIONA',x=50,y=17,fs=96),E('por',who='trump',label='DONALD TRUMP',x=50,y=46,w=520)]),
 ("Un periodista le cuenta que Sánchez ha perdido. Y responde: «Oh, eso es bueno».",[E('por',who='trump',x=30,y=30,w=360),E('por',who='sanchez',x=70,y=30,w=360,at=1),E('tape',tx='«OH, ESO ES BUENO»',x=50,y=54,fs=84,rot=-2,at=2)]),
 ("«Ha hecho un trabajo terrible. Se merece perder.»",[E('por',who='trump',x=50,y=28,w=420),E('tape',tx='«SE MERECE PERDER»',x=50,y=54,fs=90,rot=2,at=1)]),
 ("Y remata: «Es una noticia magnífica».",[E('por',who='trump',x=50,y=28,w=420),E('tape',tx='«NOTICIA MAGNÍFICA»',x=50,y=54,fs=90,rot=-2,at=1)]),
 ("Trump llevaba tiempo criticando a Sánchez por negarse a gastar el cinco por ciento del PIB en defensa.",[E('por',who='trump',x=30,y=32,w=360),E('por',who='sanchez',x=70,y=32,w=360),E('tape',tx='5 % DEL PIB EN DEFENSA',x=50,y=54,fs=76,rot=2,at=1)]),
 ("Meloni también felicita a Feijóo y Abascal. Habla de «una buena señal para toda Europa».",[E('por',who='meloni',label='MELONI',x=50,y=28,w=400),E('tape',tx='«BUENA SEÑAL PARA EUROPA»',x=50,y=54,fs=76,rot=-2,at=1)]),
 ("¿Qué te parece la reacción de Trump? Comenta.",[E('por',who='trump',x=50,y=30,w=420),E('tape',tx='¿QUÉ TE PARECE?',x=50,y=54,fs=96,rot=2)])],
 '2026-11-30T01:30:00+01:00','Trump sobre Sánchez: «Se merece perder»','Europa Press vía Periódico de Ibiza (29/11/2026, 23:04) y Telecinco; citas traducidas por esos medios. Fotos: retrato oficial (dominio público, D. Torok); Governo Italiano (CC BY 3.0 IT)','#29N #Trump #Sanchez',
 portada={'titulo':'Trump: «Se merece *perder*»','who':['trump','sanchez'],'sello':'REACCIÓN DE TRUMP'})
for k,v in V3.items():print(k,'|',v)
V4={}
V4['slp_253_f2_feijoo']=fmt('slp_253_f2_feijoo','f2',[
 ("Feijóo sale al balcón de Génova. Y dice: «Hoy España ha hablado, y ha hablado claro».",[E('step',n=0),E('por',who='feijoo',label='PP',x=50,y=30,w=420),E('stat',tx='«ESPAÑA HA HABLADO CLARO»',x=50,y=52,w=880,h=170,fs=64,at=1)]),
 ("«El PP ha ganado las elecciones.» Y añade: «hemos conseguido derribar el muro».",[E('step',n=1),E('por',who='feijoo',x=50,y=30,w=380),E('stat',tx='«DERRIBAR EL MURO»',x=50,y=52,w=760,h=180,fs=90,at=1)]),
 ("Promete: «Vamos a intentar gobernar para todos, voten a quien hayan votado».",[E('step',n=2),E('por',who='feijoo',x=50,y=30,w=380),E('stat',tx='«GOBERNAR PARA TODOS»',x=50,y=52,w=820,h=180,fs=84,at=1)]),
 ("«No os prometo milagros, os prometo respeto y gestión.»",[E('step',n=3),E('por',who='feijoo',x=50,y=30,w=380),E('stat',tx='«NO OS PROMETO MILAGROS»',x=50,y=52,w=860,h=180,fs=74,at=1)]),
 ("Ciento treinta y tres escaños. Para la mayoría necesitará a Vox: juntos suman ciento ochenta y cinco.",[E('step',n=4),E('por',who='feijoo',label='PP 133',x=30,y=32,w=320),E('por',who='abascal',label='VOX 52',x=70,y=32,w=320),E('stat',tx='185',sub='MAYORÍA: 176',x=50,y=54,w=480,h=200,fs=120,at=1)]),
 ("¿Será Feijóo un buen presidente? Comenta.",[E('step',n=5),E('por',who='feijoo',x=50,y=30,w=380),E('big',tx='¿BUEN PRESIDENTE?',x=50,y=52,fs=100)])],
 '2026-11-30T00:40:00+01:00','Feijóo: «Hemos conseguido derribar el muro»','Menorca.info y El Diario de Madrid (discurso en Génova, 29N); resultados: Ministerio del Interior','#29N #Feijoo #PP',
 portada={'titulo':'Feijóo: «derribar el *muro*»','who':['feijoo'],'sello':'DISCURSO DE GÉNOVA'})
V4['slp_254_f3_izquierda']=fmt('slp_254_f3_izquierda','f3',[
 ("La noche más dura para la izquierda. Podemos se queda fuera del Congreso.",[E('stat',tx='PODEMOS: 0',sub='FUERA DEL CONGRESO',x=50,y=36,w=760,h=260,fs=130),E('por',who='montero',label='IRENE MONTERO',x=50,y=66,w=340)]),
 ("Irene Montero lo resume así: «una noche de tristeza, de rabia, de miedo».",[E('por',who='montero',x=50,y=34,w=420),E('stat',tx='«TRISTEZA, RABIA, MIEDO»',x=50,y=62,w=860,h=180,fs=74,at=1)]),
 ("Y anuncia que deja su escaño en el Parlamento Europeo y la política institucional.",[E('por',who='montero',x=50,y=34,w=420),E('stat',tx='DEJA LA POLÍTICA',sub='INSTITUCIONAL',x=50,y=62,w=760,h=220,fs=96,at=1)]),
 ("El Frente Amplio de Ada Colau consigue diez escaños.",[E('por',who='colau',label='FRENTE AMPLIO',x=50,y=36,w=420),E('stat',tx='10 ESCAÑOS',x=50,y=64,w=560,h=180,fs=100,at=1)]),
 ("Colau pide a la izquierda trabajar junta desde ya para ganar a lo que llama «la ola reaccionaria».",[E('por',who='colau',x=30,y=36,w=320),E('por',who='montero',x=70,y=36,w=320),E('stat',tx='«LA OLA REACCIONARIA»',x=50,y=64,w=820,h=180,fs=80,at=1)]),
 ("¿Se unirá la izquierda? Comenta.",[E('stat',tx='¿SE UNIRÁ?',x=50,y=44,w=700,h=260,fs=140)])],
 '2026-11-30T01:30:00+01:00','Podemos fuera del Congreso y Montero se va','El Cronista (29N) sobre Colau y Montero; resultados: Ministerio del Interior. Foto Montero: CC0','#29N #Podemos #FrenteAmplio',
 portada={'titulo':'Podemos, *fuera*','who':['montero','colau'],'sello':'MONTERO SE VA'})
for k,v in V4.items():print(k,'|',v)
