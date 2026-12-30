from multiprocessing import Pool
from PIL import Image
def f(i): Image.open(f'w/f170/n-{i:02d}.png').convert('RGB').quantize(256).save(f'site/folha{i}.png',optimize=True)
if __name__=='__main__': Pool(4).map(f,range(1,48))
