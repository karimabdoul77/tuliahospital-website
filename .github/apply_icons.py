import base64, json, os, glob
if os.path.exists('icons.json'):
    for name, b64 in json.load(open('icons.json')).items():
        open(name, 'wb').write(base64.b64decode(b64))
    os.remove('icons.json')
old = '<link rel="icon" href="/favicon.svg" type="image/svg+xml">'
new = ('<link rel="icon" href="/favicon.ico" sizes="48x48">\n'
       '<link rel="icon" href="/favicon.svg" type="image/svg+xml">\n'
       '<link rel="icon" href="/favicon-96x96.png" type="image/png" sizes="96x96">\n'
       '<link rel="icon" href="/favicon-192x192.png" type="image/png" sizes="192x192">\n'
       '<link rel="apple-touch-icon" href="/apple-touch-icon.png">\n'
       '<meta name="theme-color" content="#1b6fa8">\n'
       '<meta property="og:site_name" content="Tulia Hospital">')
for f in glob.glob('*.html'):
    s = open(f).read()
    if old in s and 'apple-touch-icon' not in s:
        s = s.replace(old, new, 1)
    if f == 'index.html':
        s = s.replace('"logo":"https://tuliahospital.co.ke/favicon.svg"', '"logo":"https://tuliahospital.co.ke/logo-512.png"')
        site = ('<script type="application/ld+json">{"@context":"https://schema.org","@type":"WebSite",'
                '"name":"Tulia Hospital","alternateName":["Tulia Hospital Isiolo","Tulia Hospital Kenya"],'
                '"url":"https://tuliahospital.co.ke/"}</script>\n')
        if '"@type":"WebSite"' not in s:
            s = s.replace('<link rel="stylesheet" href="https://cdnjs', site + '<link rel="stylesheet" href="https://cdnjs', 1)
    open(f, 'w').write(s)
print('done')
