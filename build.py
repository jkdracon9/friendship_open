"""app.html + SheetJS + 엑셀 양식 -> out/교우관계_시각화.html (단일 파일)"""
import base64, subprocess, sys, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
subprocess.run([sys.executable, 'make_template.py'], check=True)
html = open('app.html', encoding='utf-8').read()
lib = open('node_modules/xlsx/dist/xlsx.full.min.js', encoding='utf-8').read()
b64 = base64.b64encode(open('out/학생명단_관계입력.xlsx', 'rb').read()).decode('ascii')
html = html.replace('__SHEETJS_PLACEHOLDER__', lib).replace('__TEMPLATE_XLSX_BASE64__', b64)
assert '__SHEETJS_PLACEHOLDER__' not in html and '__TEMPLATE_XLSX_BASE64__' not in html
open('out/교우관계_시각화.html', 'w', encoding='utf-8').write(html)
print('built', len(html.encode()), 'bytes')
