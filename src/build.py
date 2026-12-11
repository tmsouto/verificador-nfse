import sys
t=open(__import__('os').path.join(__import__('os').path.dirname(__file__),'template.html')).read()
nm='/tmp/jt/node_modules/'
parts={'__PDFJS__':nm+'pdfjs-dist/build/pdf.min.js','__PDFW__':nm+'pdfjs-dist/build/pdf.worker.min.js','__XLSX__':nm+'xlsx/dist/xlsx.mini.min.js'}
for k,p in parts.items():
    s=open(p).read(); assert '</script' not in s.lower(); t=t.replace(k,s,1)
t=t.replace('__DATA__',open(__import__('os').path.join(__import__('os').path.dirname(__file__),'nbs.json')).read(),1)
open(sys.argv[1],'w').write(t)
