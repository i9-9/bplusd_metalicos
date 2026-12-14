import json,sys
d=json.load(open('framing.json'))
open('site/framing.js','w').write('window.BDF='+json.dumps(d,separators=(',',':'))+';\n')
print('framing.js written', list(d))
