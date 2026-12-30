import sys
from PIL import Image
n=sys.argv[2].split(',');c=int(sys.argv[3]) if len(sys.argv)>3 else 2;I=[Image.open(f'w/{sys.argv[1]}-{i}.png').convert('RGB') for i in n];w,h=I[0].size;m=Image.new('RGB',(w*c,h*-(-len(I)//c)))
for i,x in enumerate(I): m.paste(x,(i%c*w,i//c*h))
k=min(1,1700/(w*c));m.resize((int(m.width*k),int(m.height*k))).save('w/folha.png')
