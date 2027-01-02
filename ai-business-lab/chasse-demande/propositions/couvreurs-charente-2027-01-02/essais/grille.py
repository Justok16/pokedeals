import sys; from PIL import Image
n,k,c,l=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); a=Image.open(f'{n}-00.png'); h=round(a.height*l/a.width)
W=Image.new('RGB',(c*(l+8),-(-k//c)*(h+8)),(90,90,90))
for i in range(k): W.paste(Image.open(f'{n}-{i:02d}.png').resize((l,h)),((i%c)*(l+8),(i//c)*(h+8)))
W.save(n+'.png')
