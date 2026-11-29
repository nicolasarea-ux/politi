import sys;sys.path.insert(0,'engine')
from mk_fmt import fmt,E
POD=lambda:E('podios',x=50,y=80)
v=fmt('slp_233_f1_participacion14','f1',[
 ("Primer dato del día. Y ha subido. A las dos de la tarde ya ha votado el cuarenta y cinco coma sesenta y seis por ciento.",[E('big',tx='45,66 %',sub='PARTICIPACIÓN A LAS 14:00',x=50,y=36,fs=210,subfs=58,subc='#F7D23E'),POD()]),
 ("En 2023, a la misma hora, era el cuarenta coma cuarenta y ocho.",[E('stat',tx='2023: 40,48 %',x=50,y=34,w=760,h=200,fs=96),E('stat',tx='2026: 45,66 %',x=50,y=48,w=760,h=200,fs=96,at=4),POD()]),
 ("Más de cinco puntos más. Con un censo de treinta y ocho millones y medio, son cerca de dos millones de votos más a esta hora.",[E('big',tx='+5,2 PUNTOS',sub='≈ 2 MILLONES DE VOTOS MÁS',x=50,y=38,fs=150,subfs=56,subc='#F7D23E'),POD()]),
 ("¿Y eso a quién beneficia? Nadie lo sabe hasta que se cuenten los votos.",[E('emo',e='🤷',x=50,y=40,fs=320),POD()]),
 ("Quedan seis horas. Los colegios cierran a las ocho.",[E('hemi',x=50,y=45),E('stat',tx='CIERRE 20:00',x=50,y=62,w=560,h=180,fs=90,at=2)]),
 ("¿Tú ya has votado? Comenta sí o no. Y síguenos: a las seis, el siguiente dato.",[E('big',tx='¿YA HAS VOTADO?',x=50,y=36,fs=120),POD()])],
 '2026-11-29T15:00:00+01:00','La participación sube: 45,66 % a las 14:00','Primer avance de participación del 29-N (14:00), vía El Diario de Madrid; 2023: Ministerio del Interior','#29N #participacion #elecciones',
 portada={'titulo':'La participación *sube*','who':['feijoo','sanchez','abascal','colau'],'sello':'45,66 % A LAS 14:00'})
print(v)
