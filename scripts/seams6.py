"""Bounded non-horizontal cut diagnostics in the publicly available 4th-edition strips."""
import numpy as np
from PIL import Image
from build import read, put, A

def tests():
    ims=np.array(Image.open(A/'strips.png').convert('L'))<128
    ims=ims.reshape(12,192,12,128).transpose(0,2,1,3).reshape(-1,192,128)
    prev={r[0]:r[1]for r in read('review5.tsv')}
    rows=[]; bands=[]; lanes=[]
    for j,(k,*marks) in enumerate(read('marks4.tsv')):
        for h,label in enumerate(['Y57','N25']):
            a,b=map(int,marks[2*h:2*h+2])
            for name,start in [('顶',a),('底',b)]:
                rows.append([k,prev.get(k,'四校暂取'),label,name,start])
                bands.append(ims[2*j+h])
                lanes.append(max(5,min(16,round((b-a)*.16))))
    rad=np.array(lanes)[:,None]
    y=np.array([r[4]for r in rows])[:,None]
    idx=np.arange(len(rows));off=np.arange(-16,17)[None,:]
    def cut(w,step,displacement):
        lo=(128-w)//2
        src=np.array(bands)[:,:,lo:lo+w]
        black=src[idx[:,None],y+off-1,:]&src[idx[:,None],y+off,:]
        # integers. cost of a black crossing = 100, 1 px slope = step,
        # distance from the old boundary per column = displacement * abs(offset)
        cost=100*black+displacement*abs(off[:,:,None])+1000000*(abs(off[:,:,None])>rad[:,:,None])
        acc=cost[:,:,0];ops=[]
        for i in range(1,w):
            a=np.pad(acc,((0,0),(1,1)),constant_values=1000000)
            opts=np.stack((acc,a[:,:-2]+step,a[:,2:]+step),axis=2)
            ops.append(np.array([0,-1,1])[opts.argmin(2)])
            acc=opts.min(2)+cost[:,:,i]
        pos=[acc.argmin(1)]
        for op in reversed(ops):pos.append(pos[-1]+op[idx,pos[-1]])
        path=np.stack(pos[::-1],axis=1)-16
        kept=black[idx[:,None],path+16,np.arange(w)].sum(1)
        return black[:,16,:].sum(1),kept,path
    old,ct,track=cut(96,54,4)
    _,other,t2=cut(96,90,7)
    _,small,t3=cut(72,54,4)
    for j,row in enumerate(rows):
        edge=np.abs(track[j])==lanes[j]
        shifts=abs(track[j]-t2[j])
        row.extend([lanes[j],int(old[j]),int(ct[j]),int(other[j]),int(small[j]),int(shifts.max()),int(edge.sum()),','.join(map(str,track[j]))])
    return rows

if __name__=='__main__':
    put('seams6.tsv','字位 原判 图源 边 原界 半径 直线跨列 曲线跨列 加罚跨列 窄幅跨列 最大变动 触限列 横向逐列偏移',tests())
