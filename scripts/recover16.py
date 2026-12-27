"""Query control repeats and two editorial parallels without supplying shape labels."""
from runs16 import candidates,similarity,IDS,np,witnesses,Path,sys,put,read,getboxes
TESTS=[('K04.13','K08.01',5),('K04.12','K07.30',6),('K11.14','K12.10',5),
       ('K09.17','K10.24',2),('K06.14','K08.19',8),('K04.07','K07.25',3),
       ('K09.24','K15.01',5),('K08.01','K11.15',1),('K08.01','K04.13',1)]
def rank(m,i,j,n,allow):
    v=np.array([sum(m[i+t,u+t] for t in range(n))/n for u in allow])
    x=v[allow.index(j)]
    return [len(allow),int((v>x).sum())+1,IDS[allow[int(v.argmax())]],f'{x:.5f}']


def main(imgs):
    out=[];results=[]
    imgs=list(imgs)
    for size in (12,24,36):
        a,b=[similarity(im,boxes,size)for im,boxes in zip(imgs, getboxes())]
        for name,m in zip(('Y57','N25','等权'),(a,b,(a+b)/2)):
            for u,v,n in TESTS:
                for k,h in [(u,v),(v,u)]:
                    i=IDS.index(k);j=IDS.index(h)
                    avoid={e[:3]for e in IDS[i:i+n]}
                    eligible=[o for o in range(len(IDS)-n+1) if not any(e[:3]in avoid for e in IDS[o:o+n])]
                    out.append([size,name,k,h,n,*rank(m,i,j,n,eligible)])
            if size==24:
                raw=read('khitan.tsv')
                for i,k in enumerate(IDS):
                    pool=candidates(i,1)
                    hits=[j for j in pool if raw[i][1]==raw[j][1]]
                    if hits:
                        target=max(hits,key=lambda j:m[i,j])
                        results.append([name,k,raw[i][1],IDS[target],*rank(m,i,target,1,pool)])
    put('test16.tsv','边长 图本 起 他起 长 备选数 名次 首位 分值',out)
    put('recover16.tsv','图本 问位 初编 同组首选 总数 名次 首位 分值',results)


if __name__=='__main__':
    main(witnesses(*map(Path,sys.argv[1:])))
