import base64
U={'arabic':'U+0600-06FF,U+0750-077F,U+200C-200E,U+FB50-FDFF,U+FE70-FEFC','latin':'U+0000-00FF,U+2000-200B,U+2010-206F'}
f=''
for k,n,ws in(('lalezar','Lalezar',(400,)),('zain','Zain',(400,700))):
  for w in ws:
    for u in U:
      d=base64.b64encode(open(f'fonts/{k}-{u}-{w}-normal.woff2','rb').read()).decode()
      f+=f'@font-face{{font-family:{n};font-weight:{w};src:url(data:font/woff2;base64,{d}) format("woff2");unicode-range:{U[u]}}}'
open('index.html','w').write(open('src.html').read().replace('/*FONT*/',f).replace('@@BABY@@','data:image/webp;base64,'+base64.b64encode(open('baby.webp','rb').read()).decode()))
