import base64, json, os, glob
if os.path.exists('icons.json'):
    for name, b64 in json.load(open('icons.json')).items():
        open(name, 'wb').write(base64.b64decode(b64))
    os.remove('icons.json')
FB = 'https://www.facebook.com/profile.php?id=61597525721813'
social = ('<div class="social"><a href="' + FB + '" target="_blank" rel="noopener" '
          'aria-label="Tulia Hospital on Facebook"><i class="fa-brands fa-facebook-f"></i>Facebook</a></div>')
for f in glob.glob('*.html'):
    s = open(f).read()
    s = s.replace('<div class="social"></div>', social, 1)
    if f == 'index.html' and '"sameAs"' not in s:
        s = s.replace('"emergencyService":true}', '"emergencyService":true,"sameAs":["' + FB + '"]}', 1)
    open(f, 'w').write(s)
print('done')
