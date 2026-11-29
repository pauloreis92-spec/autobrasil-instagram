import base64
s=open('../ep1/ep1.html').read()
head=s[:s.index('const D=')]
tail_end=s[s.index('</script>'):]
aguia=open('/home/claude/aguia/aguia.js').read()
code=open('render.js').read()
logo='data:image/png;base64,'+base64.b64encode(open('/home/claude/autobrasil-instagram/marca/logo_escuro.png','rb').read()).decode()
open('chave.html','w').write(head+aguia+code.replace('LOGO',logo)+tail_end)
