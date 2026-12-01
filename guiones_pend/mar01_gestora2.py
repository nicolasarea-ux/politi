import sys,json;sys.path.insert(0,'engine')
from mk_fmt import fmt,E
v=fmt('slp_270_f3_gestora','f3',[
 ("El PSOE elige este sábado una gestora tras la marcha de Sánchez. ¿Qué es eso?",[E('stat',tx='GESTORA',sub='SÁBADO 5-D (PREVISTO)',x=50,y=36,w=760,h=260,fs=140),E('por',who='sanchez',label='PEDRO SÁNCHEZ',x=50,y=66,w=340)]),
 ("Una dirección provisional. La propone la Ejecutiva y la aprueba el Comité Federal.",[E('card',title='CÓMO SE ELIGE',lines=[{'a':'PROPONE','b':'EJECUTIVA','hl':1},{'a':'APRUEBA','b':'COMITÉ FEDERAL'}],x=50,y=44)]),
 ("Tendrá noventa días para convocar un congreso extraordinario. Y ese plazo se puede prorrogar.",[E('stat',tx='90 DÍAS',sub='PRORROGABLES',x=50,y=40,w=760,h=260,fs=150)]),
 ("Ya pasó en 2016: Sánchez perdió una votación en el Comité Federal y dimitió.",[E('por',who='sanchez',label='OCTUBRE 2016',x=50,y=34,w=380),E('stat',tx='DIMITE',sub='TRAS PERDER EN EL COMITÉ',x=50,y=62,w=760,h=220,fs=110,at=4)]),
 ("Aquella gestora llevó al PSOE a abstenerse en la investidura de Rajoy.",[E('stat',tx='ABSTENCIÓN',sub='INVESTIDURA DE RAJOY',x=50,y=40,w=820,h=260,fs=110)]),
 ("Y en las primarias de 2017, Sánchez volvió a ganar con el cincuenta coma dos por ciento.",[E('por',who='sanchez',label='MAYO 2017',x=50,y=34,w=380),E('stat',tx='50,2 %',sub='VUELVE A GANAR',x=50,y=62,w=620,h=220,fs=130,at=5)]),
 ("¿Volverá Sánchez algún día? Comenta sí o no.",[E('stat',tx='¿VOLVERÁ?',sub='SÍ O NO',x=50,y=44,w=760,h=260,fs=130)])],
 '2026-12-02T23:00:00+01:00','El PSOE sin Sánchez: qué es una gestora','Telecinco y Aragón Play (1-12-2026); precedentes de 2016 y 2017: PSOE','#PSOE #Sanchez #gestora',
 portada={'titulo':'PSOE: ¿qué es una *gestora*?','who':['sanchez'],'sello':'90 DÍAS'})
print(json.dumps(v,ensure_ascii=False))
