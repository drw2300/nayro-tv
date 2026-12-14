import json, time, os
OUT = '/home/claude/out'
os.makedirs(OUT, exist_ok=True)
s = open('/home/claude/pp/tpl.html').read()
img = json.load(open('/home/claude/pp/imgs.json'))
for k, v in img.items():
    s = s.replace('{{' + k + '}}', v)
open('/home/claude/signage.html', 'w').write(s)  # artifact preview

V = time.strftime('%Y%m%d%H%M', time.localtime())
HIDE = '<style>.hd .mode,.hd .allb{display:none}</style>'
app_html = s.replace('<head>', '<head>' + HIDE, 1)

def js_str(x):
    return json.dumps(x, ensure_ascii=False).replace('</', '<\\/')

open(OUT + '/nayro-tv-app.js', 'w').write('window.NAYRO_APP={v:"' + V + '",html:' + js_str(app_html) + '};\n')

SHARES = ['file://192.168.0.189/공유폴더/대기실 영상/nayro-tv-app.js',
          'file://상담실/공유폴더/대기실 영상/nayro-tv-app.js']

def loader(mode, left, right, bottom):
    head = ('<script>window.NAYRO_MODE=' + json.dumps(mode) + ';window.NAYRO_LEFT=' + str(left) +
            ';window.NAYRO_RIGHT=' + str(right) + ';window.NAYRO_BOTTOM=' + str(bottom) +
            ';window.NAYRO_CUR_V="' + V + '";window.NAYRO_SHARES=' + json.dumps(SHARES, ensure_ascii=False) + ';</script>')
    return app_html.replace('<head>', '<head>' + head, 1)

open(OUT + '/NAYRO AI TV 대기실.html', 'w').write(loader('w', 0, 0, 0))
open(OUT + '/NAYRO AI TV 진료실.html', 'w').write(loader('r', 110, 110, 50))
print(V, [(f, os.path.getsize(OUT + '/' + f) // 1024) for f in os.listdir(OUT)])

# ---- web (GitHub Pages) ----
WEB = '/home/claude/nayro-tv'
def web(mode, left, right, bottom):
    head = ('<script>window.NAYRO_MODE=' + json.dumps(mode) + ';window.NAYRO_LEFT=' + str(left) +
            ';window.NAYRO_RIGHT=' + str(right) + ';window.NAYRO_BOTTOM=' + str(bottom) +
            ';window.NAYRO_WEB_V="' + V + '";</script>')
    return app_html.replace('<head>', '<head>' + head, 1)
open(WEB + '/index.html', 'w').write(web('w', 0, 0, 0))
open(WEB + '/room.html', 'w').write(web('r', 110, 110, 50))
open(WEB + '/version.json', 'w').write('{"v":"' + V + '"}\n')
open(WEB + '/.nojekyll', 'w').write('')
print('web', V)
