"""Trace six disputed boundaries back to both published plates, with adjacent context."""
import argparse
from pathlib import Path
import hashlib
from PIL import Image, ImageOps, ImageFilter
from pypdf import PdfReader
from build import A, PAPER, put, coord

N = '0355ec15f1399d5a896d5aa2358da69ff336c845ec11894232b6b8b9896b1bc4'
# K key, 1957 guide y, N5319 native pixel [x0,y0,x1,y1], reading
spans=[
    ('K05.20',885,1044,(885,928,958,1102),'山形下部合分'),
    ('K06.13',459,632,(818,511,890,694),'山形下部合分'),
    ('K07.24',857,1027,(743,913,810,1091),'日形下部合分'),
    ('K10.12',428,566,(540,470,615,634),'日形下部合分'),
    ('K09.04',124,249,(614,148,685,290),'年后短横'),
    ('K10.21',760,951,(539,834,612,1031),'白样部分与下方分笔')]
def main(y,n):
    assert hashlib.sha256(y.read_bytes()).hexdigest()==PAPER
    assert hashlib.sha256(n.read_bytes()).hexdigest()==N
    ya=PdfReader(y).pages[8].images[0].image.convert('L').transpose(Image.Transpose.ROTATE_90)
    nb=PdfReader(n).pages[5].images[0].image.convert('L')
    assert nb.size==(1267,1425)
    canvas=Image.new('L',(6*232,298),'white')
    info=[]
    for j,(l,lo,hi,box,reading) in enumerate(spans):
        ybox=coord(int(l[1:3]),lo,hi)
        info.append([l,reading,*ybox,*box])
        for k,(im,b) in enumerate([(ya,ybox),(nb,box)]):
            cut=ImageOps.invert(im.crop(b)).filter(ImageFilter.GaussianBlur([1.15,.40][k]))
            cut=cut.point(lambda a:255 if a>[145,129][k] else 0,mode='1')
            scale=min(100/cut.width,280/cut.height)
            cut=cut.resize((round(cut.width*scale),round(cut.height*scale)))
            canvas.paste(cut,(j*232+k*116+(116-cut.width)//2,(298-cut.height)//2))
    canvas.convert('1').save(A/'boundaries.png')
    put('witnesses.tsv','字位 问题 Y左 Y上 Y右 Y下 N左 N上 N右 N下',info)

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('article',type=Path)
    ap.add_argument('proposal',type=Path)
    a=ap.parse_args()
    main(a.article,a.proposal)
