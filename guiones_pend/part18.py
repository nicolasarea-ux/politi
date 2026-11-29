import sys;sys.path.insert(0,'engine')
from mk_fmt import fmt,E
v=fmt('slp_237_f2_participacion18','f2',[
 ("Ojo a este dato. A las seis de la tarde ya ha votado el sesenta y ocho por ciento.",[E('step',n=0),E('big',tx='68,1 %',x=50,y=30,fs=230),E('emo',e='🔥',x=50,y=50,fs=240,at=3)]),
 ("En 2023, a la misma hora, era el cincuenta y tres.",[E('step',n=1),E('stat',tx='2023: 53,1 %',x=50,y=30,w=760,h=200,fs=100),E('stat',tx='2026: 68,1 %',x=50,y=44,w=760,h=200,fs=100,at=3)]),
 ("Casi quince puntos más. Y varios medios ya lo llaman récord histórico.",[E('step',n=2),E('big',tx='+15 PUNTOS',x=50,y=32,fs=170),E('emo',e='📈',x=50,y=50,fs=240,at=3)]),
 ("A las dos ya iba más de cinco puntos por encima. Y por la tarde la diferencia se ha triplicado.",[E('step',n=3),E('card',title='PARTICIPACIÓN 2026 VS 2023',lines=[{'a':'14:00','b':'+5 pts'},{'a':'18:00','b':'+15 pts','hl':1}],x=50,y=34,w=840,h=360)]),
 ("Y aún quedan dos horas. Los colegios cierran a las ocho.",[E('step',n=4),E('stat',tx='CIERRE 20:00',x=50,y=32,w=700,h=220,fs=110),E('emo',e='⏰',x=50,y=50,fs=220,at=2)]),
 ("¿Has votado ya? Comenta sí o no. A las ocho, los primeros sondeos aquí.",[E('step',n=5),E('big',tx='¿HAS VOTADO?',x=50,y=34,fs=140),E('emo',e='🗳️',x=50,y=52,fs=240,at=3)])],
 '2026-11-29T18:50:00+01:00','Participación histórica: 68,1 % a las 18:00','Avance de participación de las 18:00 (Ministerio del Interior, vía Telecinco y Periodista Digital); 2023: Ministerio del Interior','#29N #participacion #historico',
 portada={'titulo':'Participación *histórica*','emo':'🔥','sello':'68,1 % A LAS 18:00'})
print(v)
