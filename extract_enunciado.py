import fitz
p = r'c:\Users\PC-DEV25\Downloads\enunciado.pdf'

doc = fitz.open(p)
lines = []
lines.append('pages ' + str(len(doc)))
for i in range(min(5, len(doc))):
    lines.append('--- page ' + str(i+1) + ' ---')
    lines.append(doc[i].get_text()[:2000])

with open(r'c:\Users\PC-DEV25\Downloads\enunciado_extracted.txt', 'w', encoding='utf-8') as f:
    f.write('\n'.join(lines))