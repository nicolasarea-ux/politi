import sys;sys.path.insert(0,'engine')
from mk_fmt import fmt,E
v=fmt('slp_239_f3_escrutinio','f3',[
 ("A las nueve salen los primeros resultados. Y pueden engañarte.",[E('stat',tx='21:00',sub='PRIMEROS RESULTADOS',x=50,y=36,w=760,h=280,fs=150),E('por',who='feijoo',x=20,y=70,w=230,at=1),E('por',who='sanchez',x=40,y=70,w=230,at=1),E('por',who='abascal',x=60,y=70,w=230,at=1),E('por',who='colau',x=80,y=70,w=230,at=1)]),
 ("Las mesas con menos papeletas terminan antes de contar. Y no votan igual que las grandes.",[E('card',title='ORDEN DEL RECUENTO',lines=[{'a':'Mesas pequeñas','b':'primero','hl':1},{'a':'Mesas grandes','b':'después'}],x=50,y=46,w=860,h=360)]),
 ("En 2023, con el diez por ciento escrutado, el PSOE iba primero: ciento veintinueve contra ciento veintidós.",[E('card',title='23J · 10 % ESCRUTADO',lines=[{'a':'PSOE','b':'129','hl':1},{'a':'PP','b':'122'}],x=50,y=46,w=820,h=360),E('por',who='sanchez',label='PSOE',x=70,y=72,w=320,at=1),E('por',who='feijoo',label='PP',x=30,y=72,w=320,at=1)]),
 ("A las diez menos siete, con la mitad contada, el PP le adelantó.",[E('card',title='23J · 21:53 · 53 %',lines=[{'a':'PP','b':'131','hl':1},{'a':'PSOE','b':'130'}],x=50,y=46,w=820,h=360),E('por',who='sanchez',label='PSOE',x=70,y=72,w=320,at=1),E('por',who='feijoo',label='PP',x=30,y=72,w=320,at=1)]),
 ("Y acabó la noche con ciento treinta y seis contra ciento veintidós.",[E('card',title='23J · FINAL DE LA NOCHE',lines=[{'a':'PP','b':'136','hl':1},{'a':'PSOE','b':'122'}],x=50,y=46,w=820,h=360),E('por',who='sanchez',label='PSOE',x=70,y=72,w=320,at=1),E('por',who='feijoo',label='PP',x=30,y=72,w=320,at=1)]),
 ("PP y Vox pasaron de ciento cincuenta y tres a ciento sesenta y nueve.",[E('stat',tx='153 → 169',sub='PP + VOX EN 2023',x=50,y=40,w=800,h=280,fs=140),E('por',who='feijoo',label='PP',x=30,y=70,w=320,at=1),E('por',who='abascal',label='VOX',x=70,y=70,w=320,at=1)]),
 ("Así que no celebres ni llores con el primer dato. Síguenos: te contamos el escrutinio en directo.",[E('stat',tx='NO TE FÍES',sub='DEL PRIMER DATO',x=50,y=46,w=800,h=280,fs=130,c='#E30613')])],
 '2026-11-29T21:05:00+01:00','No te fíes del primer resultado','Demócrata, «Por qué pueden engañar los primeros resultados del escrutinio» (análisis de Santiago Calvo López sobre 2023); Ministerio del Interior','#29N #escrutinio #resultados',
 portada={'titulo':'No te fíes del *primer dato*','who':['feijoo','sanchez'],'sello':'LO QUE PASÓ EN 2023'})
print(v)
