"""Scarica da Wikipedia/Wikimedia Commons le immagini mancanti (img/ e img/hd/).
Gira su GitHub Actions: lento e gentile, una richiesta alla volta."""
import io, json, os, sys, time, urllib.parse, urllib.request
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'sorgente'))
from data import P
UA = {'User-Agent': 'AtlanteDeiQuadri/1.0 (https://github.com/lorenzolucchini1991-ui/atlante-dei-quadri; study app, low volume)'}
FONTI = os.path.join(ROOT, 'sorgente', 'immagini_fonti.json')
fonti = json.load(open(FONTI)) if os.path.exists(FONTI) else {}
# File di Commons già scelti a mano (hanno la precedenza)
SCELTI = {
 'piero-flagellazione': 'Piero - The Flagellation.jpg',
 'raffaello-sposalizio': 'Raffaello - Spozalizio - Web Gallery of Art.jpg',
 'tiziano-assunta': 'Tizian 041.jpg',
 'elgreco-orgaz': 'El Greco - The Burial of the Count of Orgaz.JPG',
 'caravaggio-emmaus': 'Caravaggio - Cena in Emmaus.jpg',
 'monet-ninfee': 'Claude Monet - Water Lilies - 1906, Ryerson.jpg',
 'sargent-madamex': 'Madame X (Madame Pierre Gautreau), John Singer Sargent, 1884 (unfree frame crop).jpg',
 'rembrandt-tulp': 'Rembrandt - The Anatomy Lesson of Dr Nicolaes Tulp.jpg',
 'klimt-giuditta': 'Gustav Klimt 039.jpg',
}
SCELTI.update(fonti.get('_scelti', {}))
# Ricerche su Commons da usare al posto della pagina di Wikipedia
CERCA = {'fattori-rotonda': 'Fattori Rotonda Palmieri'}
CERCA.update(fonti.get('_cerca', {}))
FOTO = ('.jpg', '.jpeg', '.png', '.tif', '.tiff')

def get(url, tries=8):
    for k in range(tries):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120).read()
        except urllib.error.HTTPError as e:
            if e.code == 404: return None
            print('  attendo', e.code, flush=True); time.sleep(30 + 30 * k)
        except Exception as e:
            print('  errore', str(e)[:60], flush=True); time.sleep(20)
    return None

def api(site, **q):
    q.update(format='json', formatversion='2')
    d = get(f'https://{site}/w/api.php?' + urllib.parse.urlencode(q))
    return json.loads(d) if d else {}

def da_titolo(t):
    d = api('en.wikipedia.org', action='query', titles=t, redirects=1, prop='pageimages', piprop='name')
    pg = (d.get('query') or {}).get('pages') or []
    if pg and pg[0].get('pageimage'): return pg[0]['pageimage']
    d = api('en.wikipedia.org', action='query', generator='search', gsrsearch=t, gsrlimit=1, prop='pageimages', piprop='name')
    pg = (d.get('query') or {}).get('pages') or []
    return pg[0].get('pageimage') if pg else None

def cerca_commons(q):
    d = api('commons.wikimedia.org', action='query', list='search', srnamespace=6, srsearch=q, srlimit=10)
    for r in (d.get('query') or {}).get('search') or []:
        t = r['title'].split(':', 1)[1]
        if t.lower().endswith(FOTO): return t
    return None

def url_file(name):
    d = api('commons.wikimedia.org', action='query', titles='File:' + name, prop='imageinfo', iiprop='url|size', iiurlwidth=1600)
    pg = (d.get('query') or {}).get('pages') or []
    if not pg or not pg[0].get('imageinfo'):
        d = api('en.wikipedia.org', action='query', titles='File:' + name, prop='imageinfo', iiprop='url|size', iiurlwidth=1600)
        pg = (d.get('query') or {}).get('pages') or []
    if not pg or not pg[0].get('imageinfo'): return None
    ii = pg[0]['imageinfo'][0]
    return ii.get('thumburl') or ii.get('url')

def lista(x):
    return x if isinstance(x, list) else [x]

def scegli(i, titolo, artista):
    for n in lista(SCELTI.get(i, [])):
        u = url_file(n); time.sleep(3)
        if u: return n, u
    for q in lista(CERCA.get(i, [])):
        n = cerca_commons(q); time.sleep(3)
        if n:
            u = url_file(n); time.sleep(3)
            if u: return n, u
    if i in SCELTI or i in CERCA: return None, None
    n = da_titolo(titolo); time.sleep(3)
    if not n or not n.lower().endswith(FOTO):
        n = cerca_commons(titolo + ' ' + artista); time.sleep(3)
    if not n: return None, None
    return n, url_file(n)

nuove = 0
for p in P:
    i, titolo = p[0], p[1]
    if i.startswith('picasso'): continue  # opere ancora protette da diritto d'autore
    if os.path.exists(os.path.join(ROOT, 'img', i + '.jpg')) and os.path.exists(os.path.join(ROOT, 'img', 'hd', i + '.jpg')):
        continue
    name, u = scegli(i, titolo, p[3])
    if not u: print('NESSUNA IMMAGINE', i, flush=True); continue
    b = get(u)
    if not b: print('DOWNLOAD FALLITO', i, flush=True); continue
    im = Image.open(io.BytesIO(b)); im.load(); im = im.convert('RGB')
    for w, path, q in [(500, os.path.join(ROOT, 'img', i + '.jpg'), 85), (1280, os.path.join(ROOT, 'img', 'hd', i + '.jpg'), 88)]:
        x = im.copy()
        if x.width > w: x = x.resize((w, round(x.height * w / x.width)), Image.LANCZOS)
        x.save(path, 'JPEG', quality=q, optimize=True)
    fonti[i] = name; nuove += 1
    print('ok', i, '<-', name, im.size, flush=True)
    time.sleep(5)
json.dump(fonti, open(FONTI, 'w'), ensure_ascii=False, indent=1, sort_keys=True)
print('nuove immagini:', nuove)
