import sys;sys.path.insert(0,'engine')
from mk_fmt import fmt,E
H=[E('vs',x=50,y=58,keep=1),E('pill',tx='2023',x=25,y=20,keep=1),E('pill',tx='SONDEO',x=75,y=20,bg='#5b5fe0',keep=1)]
def row(who,lab,a,b,c='#fff'):
    return [E('por',who=who,label=lab,x=50,y=36,w=380),E('stat',tx=a,x=25,y=66,w=380,h=190,fs=110),E('stat',tx=b,x=75,y=66,w=380,h=190,fs=110,at=2)]
v=fmt('slp_240_f5_sondeo_vs_2023','f5',[
 ("Así cambiaría el Congreso según el sondeo de SocioMétrica. Comparado con 2023.",H+[E('por',who='feijoo',x=25,y=40,w=360),E('por',who='sanchez',x=75,y=40,w=360)]),
 ("El PP: en 2023 sacó ciento treinta y siete. El sondeo le da los mismos, ciento treinta y siete.",row('feijoo','PP','137','137')),
 ("El PSOE: de ciento veintiuno a ciento quince. Perdería seis.",row('sanchez','PSOE','121','115')),
 ("Vox: el gran salto. De treinta y tres a cincuenta y tres. Veinte más.",row('abascal','VOX','33','53')),
 ("El Frente Amplio, entre cuatro y ocho escaños.",row('colau','FRENTE AMPLIO','—','4–8')),
 ("PP y Vox sumarían ciento noventa. Catorce por encima de la mayoría absoluta.",[E('por',who='feijoo',label='PP',x=30,y=36,w=360),E('por',who='abascal',label='VOX',x=70,y=36,w=360),E('stat',tx='190',sub='PP + VOX (SONDEO)',x=50,y=68,w=560,h=240,fs=140,at=2)]),
 ("Pero es un sondeo, no un resultado. Los votos reales, aquí, en directo. Síguenos.",[E('big',tx='SONDEO ≠ RESULTADO',x=50,y=40,fs=90,clear=1),E('big',tx='SÍGUENOS',x=50,y=54,fs=110,at=3)])],
 '2026-11-29T21:20:00+01:00','Sondeo 29N vs 2023: Vox +20','Sondeo de SocioMétrica para El Español al cierre de las urnas, vía Demócrata; 2023: Ministerio del Interior','#29N #sondeo #elecciones',
 portada={'titulo':'Vox *+20* según el sondeo','who':['feijoo','sanchez','abascal'],'sello':'SONDEO VS 2023'})
print(v)
