import sys;sys.path.insert(0,'engine')
from mk_fmt import fmt,E
POD=lambda hl=None:E('podios',x=50,y=80,hl=hl)
v=fmt('slp_238_f1_sondeos','f1',[
 ("Cierran los colegios. Y los primeros sondeos dan ganador al PP.",[E('big',tx='20:00',sub='SONDEOS A PIE DE URNA',x=50,y=36,fs=200,subfs=60,subc='#F7D23E'),POD('pp')]),
 ("Según SocioMétrica y Sigma Dos, PP y Vox juntos rondarían o superarían los ciento setenta y seis escaños. La mayoría absoluta.",[E('hemi',x=50,y=42),E('stat',tx='PP + VOX > 176',sub='SEGÚN LOS SONDEOS',x=50,y=60,w=700,h=220,fs=96,at=3)]),
 ("Pero cuidado. Esto no es un resultado. Es una estimación.",[E('stat',tx='SONDEO ≠ RESULTADO',x=50,y=40,w=820,h=220,fs=76),POD()]),
 ("En 2023, el sondeo de las ocho daba al PP ciento cincuenta escaños. Sacó ciento treinta y siete.",[E('card',title='2023: SONDEO VS RESULTADO',lines=[{'a':'PP sondeo GAD3','b':'150'},{'a':'PP resultado','b':'137','hl':1},{'a':'PP + Vox sondeo','b':'181'},{'a':'PP + Vox resultado','b':'170','hl':1}],x=50,y=40,w=880,h=520),POD('pp')]),
 ("Y PP más Vox, que según aquel sondeo pasaban de la mayoría, se quedaron en ciento setenta.",[E('big',tx='181 → 170',sub='PP + VOX EN 2023',x=50,y=38,fs=170,subfs=60,subc='#F7D23E'),POD()]),
 ("A las nueve empiezan los resultados reales del Ministerio del Interior. Síguenos: te los traemos aquí en cuanto salgan.",[E('big',tx='21:00',sub='RESULTADOS REALES',x=50,y=36,fs=200,subfs=64,subc='#F7D23E'),POD()])],
 '2026-11-29T20:30:00+01:00','Sondeos: PP gana, pero ojo con 2023','Sondeos de SocioMétrica (El Español) y Sigma Dos (El Mundo) de las 20:00, vía Fuentes Informadas; 2023: Infobae y Ministerio del Interior, vía Mapa Electoral','#29N #sondeos #resultados',
 portada={'titulo':'Los sondeos dan ganador al *PP*','who':['feijoo','sanchez','abascal','colau'],'sello':'OJO CON 2023'})
print(v)
