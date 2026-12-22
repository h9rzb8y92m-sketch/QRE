# Converte le pagine della dispensa in immagini AVIF e trova la posizione di ogni paragrafo: python3 pages.py dispensa.pdf
import pymupdf as fitz, io, json, base64, re, sys
from PIL import Image
from concurrent.futures import ProcessPoolExecutor
PDF=sys.argv[1]; OFF=16; N=188; CLIP=(56,40,592,806); W=1000
def one(p):
    d=fitz.open(PDF); c=fitz.Rect(*CLIP); z=W/c.width; x=d[OFF+p-1].get_pixmap(matrix=fitz.Matrix(z,z),clip=c); im=Image.frombytes('RGB',(x.width,x.height),x.samples)
    b=io.BytesIO(); im.save(b,'AVIF',quality=40,speed=7,max_threads=1); return p,[im.width,im.height,base64.b64encode(b.getvalue()).decode()]
if __name__=='__main__':
    d=fitz.open(PDF); T={l[1:].split('|')[0] for l in open('data/theory.txt') if l[0]=='@'}; A={}
    for p in range(1,185):
        for b in d[OFF+p-1].get_text('dict')['blocks']:
            for l in b.get('lines',[]):
                t=''.join(s['text'] for s in l['spans']).strip(); m=re.match(r'(\d+(?:\.\d+)+)(\s|$)',t)
                if m and max(s['size'] for s in l['spans'])>11.4 and l['bbox'][0]<90 and m[1] in T and m[1] not in A: A[m[1]]=[p,round((l['bbox'][1]-CLIP[1])/(CLIP[3]-CLIP[1]),4)]
    print('senza ancora:',sorted(T-set(A)))
    with ProcessPoolExecutor() as ex: P=dict(ex.map(one,range(1,N+1)))
    json.dump(dict(p={str(k):v for k,v in P.items()},a=A),open('build/pages.json','w')); print(len(P),round(sum(len(v[2]) for v in P.values())/1e6,2),'MB')
