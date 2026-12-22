# Unisce il question bank in inglese (data/bank_en.txt, estratto dal PDF) con traduzioni e sezioni in data/it_*.txt, più l'esame avanzato (data/exam_c.txt)
import re,json
SUP=str.maketrans('⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺','0123456789−+')
def norm(s):
    s=s.replace('Δ','∆').replace('μ','µ')
    s=re.sub('[⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺]+',lambda m:'^{'+m.group(0).translate(SUP)+'}',s)
    s=re.sub(r'\^\(([^()]*)\)',r'^{\1}',s)
    s=re.sub(r'\^\{([^{}]*)\}',lambda m:'^'+m.group(1) if len(m.group(1))==1 else m.group(0),s)
    s=s.replace('²','^2').replace('ⁿ','^n')
    R=[(r'Vds,sat|Vdsat','V_{ds,sat}'),(r'Vgs','V_{gs}'),(r'Vds','V_{ds}'),(r'\bVDD\b','V_{DD}'),(r'\bVCC\b|\bVcc\b','V_{CC}'),(r'\bVTH\b','V_{TH}'),(r'\|VT\|','|V_T|'),(r'\bVT\b','V_T'),(r'\bVg\b','V_g'),(r'tox','t_{ox}'),(r'Eox','E_{ox}'),(r'εox','ε_{ox}'),
       (r'\bNBD\b','N_{BD}'),(r'\bQBD\b','Q_{BD}'),(r'\btBD\b','t_{BD}'),(r'\bQp\b','Q_p'),(r'\(Nit\)','(N_{it})'),(r'so Not is','so N_{ot} is'),(r'∆Vot','∆V_{ot}'),(r'∆Not','∆N_{ot}'),(r'and Not ∝','and N_{ot} ∝'),(r'SiO2','SiO_2'),(r'HfO2','HfO_2'),(r'\bRs\b','R_s'),(r'\bRi\b','R_i'),(r'λs\b','λ_s'),(r'λi\b','λ_i'),(r'λN\b','λ_N'),(r'λS\b','λ_S'),
       (r'\bts = t1 \+ t2','t_s = t_1 + t_2'),(r'\bti\b','t_i'),(r'Σti','Σt_i'),(r'\btm\b','t_m'),(r'\btf\b','t_f'),(r'\bta\b','t_a'),(r'\bEa\b','E_a'),(r'\bTmax\b','T_{max}'),(r'\bTi\b','T_i'),(r'\bT0\b','T_0'),(r'\bTg\b','T_g'),(r'\bNf\b','N_f'),(r'\bCSi\b','C_{Si}'),(r'\bNSi\b','N_{Si}'),(r'level Si\b','level S_i'),
       (r'Isub','I_{sub}'),(r'\bId\b','I_d'),(r'\bgm\b','g_m'),(r'\bIOFF\b','I_{OFF}'),(r'\bIDDQ\b|\bIddq\b','I_{DDQ}'),(r'\bLth\b','L_{th}'),(r'πQ','π_Q'),(r'πE','π_E'),(r'πL','π_L'),(r'λG','λ_G'),(r'π_Q\)i\b','π_Q)_i'),(r'\bNi\b(?=·)','N_i'),(r'η2/η1 = \(A1/A2\)','α_2/α_1 = (A_1/A_2)'),(r'\bGB\b','G_B'),(r'ns\(t\)','n_s(t)'),(r'\bR0\b','R_0'),(r'SERcircuit','SER_{circuit}'),(r'SERi·AVFi·TVFi','SER_i·AVF_i·TVF_i'),(r'β̂|\u03b2\u0302','β'),(r'Fβ','F_β'),(r'β_upper','β_{upper}'),(r'β_lower','β_{lower}'),(r'x̄','x̄'),
       (r'NMOSFET','nMOSFET'),(r'PMOSFET','pMOSFET'),(r'\bNMOS\b','nMOS'),(r'\bPMOS\b','pMOS'),(r' -- ',' – '),(r'W/m²K|W/m\^2K','W/m^2K')]
    for a,b in R: s=re.sub(a,b,s)
    return s
MI=lambda s:re.sub(r'(?<![\w{\\])i(?= ?− ?0[.,][35]\)|/n\b|/\(n)',lambda m:'\\m{i}',s).replace('C(N,k)','C(N,\\m{k})')
raw=open('data/bank_en.txt').read(); lines=[]
for l in raw.split('\n'):
    l=l.replace('\f','')
    if re.match(r'\s*Quality & Reliability in Electronics · lecture',l) or re.match(r'\s*Lecture \d+ ·|\s*Answers · Lecture|\s*\d+ multiple choice',l): lines.append('');continue
    lines.append(l.strip())
E={};cur=None;mode=None
for l in lines:
    if not l: mode=None if mode=='w' else mode; continue
    m=re.match(r'(\d+\.\d+) → ([a-d](?:, [a-d])*)\s*(.*)',l)
    if m: cur=E[m[1]];cur['ans']=m[2].replace(', ','');cur['w']=m[3];mode='w';continue
    m=re.match(r'(\d+\.\d+) \(written\) model answer',l)
    if m: mode='skip';continue
    m=re.match(r'(\d+\.\d+) (.*)',l)
    if m and mode!='w' and (m[1] not in E): cur=E[m[1]]=dict(q=m[2],o=[]);mode='q';continue
    m=re.match(r'☐ ([a-d])\. (.*)',l)
    if m: cur['o'].append(m[2]);mode='o';continue
    if mode=='q': cur['q']+=' '+l
    elif mode=='o': cur['o'][-1]+=' '+l
    elif mode=='w': cur['w']+=' '+l
for k,x in E.items():
    m=re.search(r'\s*\[([^\]]*)\]\s*$',x['q']); x['tag']=re.sub(r'\s+',' ',m[1]); x['q']=x['q'][:m.start()]
P=[]
for f in 'abc':
    o=None
    for l in open(f'data/it_{f}.txt'):
        l=l.rstrip('\n')
        if l.startswith('@'): k,s,p=l[1:].split('|'); o=dict(id=k,s=s,p=int(p),o=[]);P.append(o)
        elif l[:2]=='q ': o['q']=l[2:]
        elif re.match('[a-d] ',l): assert l[0]=='abcd'[len(o['o'])],(k,l); o['o'].append(l[2:])
        elif l[:2]=='w ': o['w']=l[2:]
        elif l[:2]=='v ': o['v']=l[2:]
        elif l: raise SystemExit(l)
Q=[];TG={'example exam':'ex','mock 1':'m1','mock 2':'m2','mock 3':'m3','new':''}
for o in P:
    e=E[o['id']]; assert 'ans' in e,o['id']; assert len(e['o'])==len(o['o']),(o['id'],e['o'])
    why=o.get('v') or norm(e['w'].strip()); assert why,o['id']
    cap=lambda s:s[0].upper()+s[1:] if o['id'] in('9.1','2.1','10.1') else s
    Q.append(dict(id=o['id'],s=o['s'],p=o['p'],a=['abcd'.index(c) for c in e['ans']],t=TG[e['tag']],it=[o['q'],o['o'],o['w']],en=[norm(e['q']),[norm(x) for x in e['o']],why],own='v' in o))
o=None
for l in open('data/exam_c.txt'):
    l=l.rstrip('\n')
    if l.startswith('@'):
        k,s,p,a=l[1:].split('|'); o=dict(id=k,s=s,p=int(p),a=['abcd'.index(c) for c in a],t='c',it=['',[],''],en=['',[],''],own=True);Q.append(o)
    elif l:
        i,e=l[2:].split(' || ')
        if l[0]=='q': o['it'][0]=i;o['en'][0]=e
        elif l[0]=='w': o['it'][2]=i;o['en'][2]=e
        else: o['it'][1].append(i);o['en'][1].append(e)
for q in Q:
    for l in('it','en'): x=q[l];x[0]=MI(x[0]);x[1]=[MI(z) for z in x[1]];x[2]=MI(x[2])
json.dump(Q,open('data/mcq.json','w'),ensure_ascii=False)
if __name__=='__main__':
    from collections import Counter
    print(len(Q),Counter(q['t'] for q in Q),'mult',Counter(len(q['a']) for q in Q)); print('cap',sorted(Counter(int(q['s'].split('.')[0]) for q in Q).items()))
    missing=set(E)-{q['id'] for q in Q}; print('solo aperte:',sorted(missing,key=lambda x:[int(z) for z in x.split('.')]))
    print('lettere nei perché EN:',[q['id'] for q in Q if re.search(r'\([a-d]\)',q['en'][2]+q['it'][2])])
