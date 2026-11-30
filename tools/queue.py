import json,sys
L=json.loads(sys.argv[1]);nota=sys.argv[2] if len(sys.argv)>2 else ''
P=json.load(open('publicaciones.json'));C=json.load(open('cola.json'))
for i,f in L:
    g=json.load(open(f'guiones/{i}.json'));cp=g['caption']
    P['reels']=[r for r in P['reels'] if r['id']!=i]+[{'id':i,'fecha':f,'estado':'pendiente','copy':cp}]
    C['videos']=[v for v in C['videos'] if v['id']!=i]+[{'id':i,'tipo':'actualidad','formato':'cine','estilo':'cine','estado':'programado','fecha':f,'fecha_reels':f,'nota':nota,'copy':cp}]
json.dump(P,open('publicaciones.json','w'),ensure_ascii=False,indent=1);json.dump(C,open('cola.json','w'),ensure_ascii=False,indent=1);print('ok',len(L))
