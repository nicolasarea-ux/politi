import sys,json;sys.path.insert(0,'engine')
from mk_fmt import fmt,E
V={}
# ---------- HOY 1-D 14:00 (actualidad): calendario ----------
V['slp_267_f3_cuando_gobierno']=fmt('slp_267_f3_cuando_gobierno','f3',[
 ("¿Cuándo tendrá España nuevo Gobierno? Ya hay fechas. Y la última depende de Vox.",[E('stat',tx='¿CUÁNDO?',sub='NUEVO GOBIERNO',x=50,y=38,w=760,h=260,fs=140),E('por',who='feijoo',label='PP 132',x=30,y=66,w=300),E('por',who='abascal',label='VOX 52',x=70,y=66,w=300,at=8)]),
 ("Primero, esta semana, el escrutinio general: ahí entra el voto de los españoles en el extranjero.",[E('card',title='1 · ESTA SEMANA',lines=[{'a':'ESCRUTINIO GENERAL','b':'','hl':1},{'a':'VOTO DEL EXTRANJERO','b':'2,7 M'}],x=50,y=44)]),
 ("Segundo: el veintitrés de diciembre se constituyen las Cortes.",[E('stat',tx='23-D',sub='SE CONSTITUYEN LAS CORTES',x=50,y=40,w=760,h=260,fs=150)]),
 ("Sánchez sigue en funciones hasta entonces y más allá: hasta que haya investidura.",[E('stat',tx='EN FUNCIONES',sub='HASTA LA INVESTIDURA',x=50,y=38,w=800,h=240,fs=100),E('por',who='sanchez',label='PEDRO SÁNCHEZ',x=50,y=66,w=320,at=3)]),
 ("Y tercero: el PP habla de investidura en la primera quincena de enero.",[E('stat',tx='ENERO',sub='INVESTIDURA (SEGÚN EL PP)',x=50,y=40,w=760,h=260,fs=150),E('por',who='feijoo',x=50,y=66,w=300,at=5)]),
 ("Necesita ciento setenta y seis síes, o en segunda votación más síes que noes. PP y Vox suman ciento ochenta y cuatro.",[E('stat',tx='176',sub='MAYORÍA ABSOLUTA',x=30,y=40,w=440,h=240,fs=130),E('stat',tx='184',sub='PP + VOX',x=70,y=40,w=440,h=240,fs=130,at=12,c='#C8F53C'),E('por',who='feijoo',x=30,y=68,w=280,at=14),E('por',who='abascal',x=70,y=68,w=280,at=14)]),
 ("¿Habrá Gobierno antes de Reyes? Comenta sí o no.",[E('stat',tx='¿ANTES DE REYES?',sub='SÍ O NO',x=50,y=44,w=820,h=260,fs=100)])],
 '2026-12-01T14:00:00+01:00','¿Cuándo habrá Gobierno? Las 3 fechas','The Objective (1-12-2026), Infobae (1-12-2026), El Debate (30-11-2026); Constitución, art. 99','#investidura #Feijoo #Gobierno',
 portada={'titulo':'¿Cuándo habrá *Gobierno*?','who':['feijoo','abascal'],'sello':'LAS 3 FECHAS'})
# ---------- ATEMPORALES ----------
V['slp_268_f3_en_funciones']=fmt('slp_268_f3_en_funciones','f3',[
 ("Sánchez ya está en funciones. Y hay cosas que, desde hoy, la ley no le deja hacer.",[E('stat',tx='EN FUNCIONES',x=50,y=36,w=800,h=240,fs=110),E('por',who='sanchez',label='PEDRO SÁNCHEZ',x=50,y=66,w=340)]),
 ("Lo dice la Ley del Gobierno, artículo veintiuno.",[E('stat',tx='LEY 50/1997',sub='ARTÍCULO 21',x=50,y=40,w=760,h=260,fs=120)]),
 ("No puede aprobar los Presupuestos ni mandar leyes nuevas al Congreso.",[E('card',title='NO PUEDE',lines=[{'a':'APROBAR PRESUPUESTOS','b':'✕','hl':1},{'a':'PRESENTAR LEYES','b':'✕'}],x=50,y=44)]),
 ("Tampoco puede disolver las Cortes, convocar un referéndum ni pedir una cuestión de confianza.",[E('card',title='TAMPOCO',lines=[{'a':'DISOLVER LAS CORTES','b':'✕','hl':1},{'a':'CONVOCAR REFERÉNDUM','b':'✕'},{'a':'CUESTIÓN DE CONFIANZA','b':'✕'}],x=50,y=44)]),
 ("Solo el despacho ordinario de los asuntos públicos, salvo urgencias o interés general.",[E('stat',tx='DESPACHO ORDINARIO',sub='SALVO URGENCIA',x=50,y=40,w=860,h=240,fs=90),E('por',who='sanchez',x=50,y=66,w=300,at=2)]),
 ("Y así hasta que haya un nuevo presidente investido. ¿Te parece bien este límite? Comenta sí o no.",[E('stat',tx='¿BIEN ESTE LÍMITE?',sub='SÍ O NO',x=50,y=44,w=860,h=260,fs=96)])],
 '2026-12-02T14:00:00+01:00','Lo que Sánchez ya NO puede hacer','Ley 50/1997 del Gobierno, art. 21 (BOE); Infobae (1-12-2026)','#Sanchez #Gobierno #enfunciones',
 portada={'titulo':'Lo que ya *no puede* hacer','who':['sanchez'],'sello':'EN FUNCIONES'})
V['slp_269_f3_si_falla']=fmt('slp_269_f3_si_falla','f3',[
 ("¿Y si Feijóo no consigue ser investido? Pues podríamos volver a votar.",[E('stat',tx='¿OTRA VEZ',sub='A VOTAR?',x=50,y=36,w=760,h=260,fs=130),E('por',who='feijoo',label='ALBERTO NÚÑEZ FEIJÓO',x=50,y=66,w=340)]),
 ("Primera votación: necesita mayoría absoluta, ciento setenta y seis.",[E('stat',tx='1.ª VOTACIÓN',sub='176 SÍES',x=50,y=40,w=760,h=260,fs=120)]),
 ("Si no llega, cuarenta y ocho horas después le basta con más síes que noes.",[E('stat',tx='48 H DESPUÉS',sub='MÁS SÍES QUE NOES',x=50,y=40,w=820,h=260,fs=110)]),
 ("Y si falla también, empieza a correr un reloj de dos meses.",[E('stat',tx='2 MESES',sub='DESDE LA 1.ª VOTACIÓN',x=50,y=40,w=760,h=260,fs=150)]),
 ("Si en ese plazo nadie es investido, el Rey disuelve las Cortes y hay elecciones. Lo dice el artículo noventa y nueve de la Constitución.",[E('stat',tx='NUEVAS ELECCIONES',sub='CONSTITUCIÓN, ART. 99',x=50,y=40,w=860,h=260,fs=96)]),
 ("Ya pasó en 2019: Sánchez falló en julio y se repitieron en noviembre.",[E('por',who='sanchez',label='2019',x=50,y=34,w=380),E('stat',tx='28-A → 10-N',sub='ELECCIONES REPETIDAS',x=50,y=62,w=780,h=220,fs=100,at=3)]),
 ("¿Habrá que repetir elecciones? Comenta sí o no.",[E('stat',tx='¿REPETIR?',sub='SÍ O NO',x=50,y=44,w=760,h=260,fs=130)])],
 '2026-12-02T20:00:00+01:00','¿Y si la investidura falla?','Constitución Española, art. 99; Congreso de los Diputados (investidura fallida de julio de 2019)','#investidura #Feijoo #Constitucion',
 portada={'titulo':'¿Y si *falla*?','who':['feijoo'],'sello':'INVESTIDURA'})
V['slp_270_f3_gestora']=fmt('slp_270_f3_gestora','f3',[
 ("Sánchez se va y el PSOE queda en manos de una gestora. ¿Qué es eso?",[E('stat',tx='GESTORA',sub='EL PSOE SIN LÍDER',x=50,y=36,w=760,h=260,fs=140),E('por',who='sanchez',label='PEDRO SÁNCHEZ',x=50,y=66,w=340)]),
 ("Sánchez anunció que deja la secretaría general y que no recogerá su acta de diputado.",[E('por',who='sanchez',x=50,y=32,w=380),E('card',title='SÁNCHEZ',lines=[{'a':'SECRETARÍA GENERAL','b':'DEJA','hl':1},{'a':'ACTA DE DIPUTADO','b':'NO'}],x=50,y=60,at=3)]),
 ("La gestora es una dirección provisional. Su misión: organizar las primarias y el congreso.",[E('stat',tx='PROVISIONAL',sub='PRIMARIAS + CONGRESO',x=50,y=40,w=820,h=260,fs=120)]),
 ("Y tiene un límite: no puede durar más de noventa días.",[E('stat',tx='90 DÍAS',sub='MÁXIMO',x=50,y=40,w=760,h=260,fs=150)]),
 ("Mientras, Sánchez sigue de presidente en funciones hasta que haya investidura.",[E('por',who='sanchez',label='EN FUNCIONES',x=50,y=40,w=420)]),
 ("¿Volverá el PSOE a ganar unas elecciones pronto? Comenta sí o no.",[E('stat',tx='¿VOLVERÁ A GANAR?',sub='SÍ O NO',x=50,y=44,w=860,h=260,fs=96)])],
 '2026-12-02T23:00:00+01:00','El PSOE sin Sánchez: qué es una gestora','Infobae (30-11 y 1-12-2026); El Español (1-12-2026)','#PSOE #Sanchez #gestora',
 portada={'titulo':'PSOE: ¿qué es una *gestora*?','who':['sanchez'],'sello':'90 DÍAS'})
V['slp_271_f6_voto_cera']=fmt('slp_271_f6_voto_cera','f6',[
 ("Faltan votos por contar del veintinueve-N. Y pueden mover algún escaño.",[E('tape',tx='FALTAN VOTOS',x=50,y=16,fs=100),E('stat',tx='2,7 M',sub='ELECTORES EN EL EXTRANJERO',x=50,y=40,w=760,h=260,fs=150)]),
 ("Es el voto CERA: españoles que viven fuera. Más de dos millones setecientos mil inscritos.",[E('tape',tx='VOTO CERA',x=50,y=16,fs=100),E('stat',tx='2.769.645',sub='INSCRITOS',x=50,y=40,w=820,h=240,fs=120,at=3)]),
 ("No se cuentan la noche electoral, sino en el escrutinio general, días después.",[E('tape',tx='NO ENTRAN EL 29-N',x=50,y=16,fs=86),E('stat',tx='ESCRUTINIO GENERAL',x=50,y=40,w=860,h=220,fs=90,at=6)]),
 ("Solo cambian algo si el último escaño de una provincia se decidió por pocos votos.",[E('tape',tx='¿CAMBIA ALGO?',x=50,y=16,fs=96),E('stat',tx='SOLO SI ES',sub='POR POCOS VOTOS',x=50,y=40,w=760,h=240,fs=110)]),
 ("Y hasta que no se publique en el BOE, el resultado no es oficial.",[E('tape',tx='OFICIAL = BOE',x=50,y=16,fs=100),E('por',who='feijoo',label='PP 132',x=30,y=42,w=320),E('por',who='sanchez',label='PSOE',x=70,y=42,w=320)]),
 ("¿Crees que cambiará algún escaño? Comenta sí o no.",[E('tape',tx='¿CAMBIARÁ ALGO?',x=50,y=17,fs=96),E('stat',tx='SÍ O NO',x=50,y=42,w=600,h=220,fs=120)])],
 '2026-12-03T09:00:00+01:00','Los votos del 29-N que aún no se han contado','El Debate (30-11-2026), con datos de La Moncloa; LOREG','#votoCERA #escrutinio #resultados',
 portada={'titulo':'Votos *sin contar*','who':['feijoo','sanchez'],'sello':'VOTO CERA'})
V['slp_272_f5_presidencia_congreso']=fmt('slp_272_f5_presidencia_congreso','f5',[
 ("El veintitrés de diciembre hay otra votación antes de la investidura. Y PP y Vox se juegan algo.",[E('vs',x=50,y=58,keep=1),E('pill',tx='PP',x=25,y=20,keep=1),E('pill',tx='VOX',x=75,y=20,bg='#E30613',keep=1),E('por',who='feijoo',x=25,y=40,w=360),E('por',who='abascal',x=75,y=40,w=360)]),
 ("Se elige la presidencia del Congreso: la tercera autoridad del Estado.",[E('stat',tx='PRESIDENCIA',sub='DEL CONGRESO',x=50,y=40,w=760,h=220,fs=100)]),
 ("En la primera votación hace falta mayoría absoluta. Si nadie la logra, se vota entre los dos más votados.",[E('stat',tx='1.ª: 176',x=25,y=64,w=400,h=190,fs=90),E('stat',tx='2.ª: LOS 2 MÁS VOTADOS',x=75,y=64,w=440,h=190,fs=56,at=8)]),
 ("Según fuentes del PP citadas por The Objective, el PP descarta ceder esa presidencia.",[E('por',who='feijoo',x=25,y=40,w=360),E('stat',tx='NO LA CEDE',sub='(FUENTES DEL PP)',x=25,y=66,w=420,h=190,fs=70,at=4)]),
 ("Vox tiene cincuenta y dos escaños. Sin sus votos, el PP no suma mayoría.",[E('por',who='abascal',x=75,y=40,w=360),E('stat',tx='52',sub='ESCAÑOS',x=75,y=66,w=360,h=190,fs=110,at=2)]),
 ("¿Debe Vox tener la presidencia del Congreso? Comenta sí o no.",[E('big',tx='¿PRESIDENCIA PARA VOX?',sub='SÍ O NO',x=50,y=40,fs=90,clear=1)])],
 '2026-12-03T14:00:00+01:00','23-D: la otra votación de PP y Vox','Reglamento del Congreso, art. 37; The Objective (1-12-2026); resultados: Ministerio del Interior','#Congreso #PP #Vox',
 portada={'titulo':'23-D: la *otra* votación','who':['feijoo','abascal'],'sello':'PRESIDENCIA DEL CONGRESO'})
V['slp_273_f6_coalicion']=fmt('slp_273_f6_coalicion','f6',[
 ("¿Un Gobierno de coalición PP y Vox? En democracia, el primero no llegó hasta 2020.",[E('tape',tx='¿COALICIÓN?',x=50,y=16,fs=110),E('por',who='feijoo',label='PP',x=30,y=40,w=380),E('por',who='abascal',label='VOX',x=70,y=40,w=380)]),
 ("Enero de 2020: PSOE y Unidas Podemos, con Pablo Iglesias de vicepresidente. En 2023 se repitió con Sumar.",[E('tape',tx='ENERO 2020',x=50,y=16,fs=110),E('por',who='sanchez',label='PSOE + UP',x=50,y=42,w=440)]),
 ("En una coalición, el socio pequeño tiene ministros. En un acuerdo de investidura, solo apoya desde fuera.",[E('tape',tx='DENTRO O FUERA',x=50,y=16,fs=100),E('stat',tx='COALICIÓN = MINISTROS',x=50,y=38,w=860,h=170,fs=70),E('stat',tx='INVESTIDURA = APOYO',x=50,y=52,w=860,h=170,fs=70,at=10)]),
 ("Feijóo no puede gobernar solo: tiene ciento treinta y dos escaños y la mayoría está en ciento setenta y seis.",[E('tape',tx='132 / 176',x=50,y=16,fs=120),E('por',who='feijoo',label='PP 132',x=50,y=42,w=440)]),
 ("Abascal, de momento, no aclara si quiere entrar en el Gobierno.",[E('tape',tx='¿ABASCAL MINISTRO?',x=50,y=16,fs=96),E('por',who='abascal',label='VOX 52',x=50,y=42,w=440)]),
 ("¿Prefieres coalición o apoyo desde fuera? Comenta: coalición o fuera.",[E('tape',tx='¿COALICIÓN O FUERA?',x=50,y=17,fs=90),E('por',who='feijoo',x=30,y=40,w=340),E('por',who='abascal',x=70,y=40,w=340)])],
 '2026-12-03T20:00:00+01:00','Coalición o apoyo desde fuera: las 2 opciones','La Moncloa (Gobierno de coalición, 13-1-2020); Infobae (30-11-2026); resultados: Ministerio del Interior','#PP #Vox #coalicion',
 portada={'titulo':'¿*Coalición* PP-Vox?','who':['feijoo','abascal'],'sello':'2 OPCIONES'})
json.dump(V,open('/tmp/claude-0/-home-claude-politi/fb06f357-e12f-5cfc-9e4b-ae2a09493198/scratchpad/voces.json','w'),ensure_ascii=False)
for k,v in V.items():print(k,len(v.split()),'|',v)
