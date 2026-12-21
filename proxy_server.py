#!/usr/bin/env python3
"""IPTV Home - pelayan setempat + proksi.

Jalankan:  python proxy_server.py        (atau klik dua kali Mula-IPTV.bat di Windows)
Buka:      http://127.0.0.1:8080

Pelayan ini menghidangkan index.html dan membantu memainkan saluran yang
memerlukan pengepala "Referer" (cth. TV1, TV2, Okey, Berita RTM) dengan
menghantar pengepala yang dinyatakan oleh senarai M3U itu sendiri.
Ia hanya perlu dijalankan pada komputer anda (IP Malaysia).

Pilihan:  --lan   benarkan telefon pada WiFi yang sama membuka  http://IP-PC:8080
          --port 9000   tukar port
"""
import os, re, sys, time, socket, threading, webbrowser
import urllib.request, urllib.error
from urllib.parse import urlparse, parse_qs, quote, urljoin
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler

HERE = os.path.dirname(os.path.abspath(__file__))
UA = ('Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 '
      '(KHTML, like Gecko) Chrome/124.0 Safari/537.36')


def log(code, url):
    print('[%s] %s  %s' % (time.strftime('%H:%M:%S'), code, url[:110]), flush=True)


def proxied(url, ref):
    return '/proxy?url=' + quote(url, safe='') + '&ref=' + quote(ref, safe='')


def rewrite(text, base, ref):
    out = []
    for line in text.splitlines():
        s = line.strip()
        if not s:
            out.append(line)
        elif s.startswith('#'):
            out.append(re.sub(r'URI="([^"]+)"',
                              lambda m: 'URI="' + proxied(urljoin(base, m.group(1)), ref) + '"', line))
        else:
            out.append(proxied(urljoin(base, s), ref))
    return '\n'.join(out) + '\n'


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def _send(self, code, body=b'', ctype='text/plain; charset=utf-8', extra=None):
        self.send_response(code)
        self.send_header('Content-Type', ctype)
        self.send_header('Content-Length', str(len(body)))
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Connection', 'close')
        for k, v in (extra or {}).items():
            self.send_header(k, v)
        self.end_headers()
        if self.command != 'HEAD':
            self.wfile.write(body)

    def do_OPTIONS(self):
        self.send_response(204)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Headers', '*')
        self.send_header('Connection', 'close')
        self.end_headers()

    def do_GET(self):
        p = urlparse(self.path)
        if p.path in ('/', '/index.html'):
            try:
                with open(os.path.join(HERE, 'index.html'), 'rb') as f:
                    self._send(200, f.read(), 'text/html; charset=utf-8')
            except OSError:
                self._send(404, b'index.html tidak ditemui di folder yang sama.')
        elif p.path == '/__ping':
            self._send(200, b'iptv-proxy')
        elif p.path == '/proxy':
            self.proxy(parse_qs(p.query))
        else:
            self._send(404, b'Not found')

    do_HEAD = do_GET

    def proxy(self, q):
        url = (q.get('url') or [''])[0]
        ref = (q.get('ref') or [''])[0]
        if not re.match(r'^https?://', url, re.I):
            return self._send(400, b'URL tidak sah')
        headers = {'User-Agent': UA, 'Accept': '*/*'}
        if ref:
            headers['Referer'] = ref
            o = urlparse(ref)
            if o.scheme and o.netloc:
                headers['Origin'] = '%s://%s' % (o.scheme, o.netloc)
        if self.headers.get('Range'):
            headers['Range'] = self.headers['Range']
        try:
            resp = urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=25)
        except urllib.error.HTTPError as e:
            log('DITOLAK %s' % e.code, url)
            return self._send(e.code, ('Pelayan asal membalas %s' % e.code).encode())
        except Exception as e:
            log('GAGAL SAMBUNG (%s)' % e, url)
            return self._send(502, ('Gagal menyambung: %s' % e).encode())
        if '.m3u8' in url.split('?')[0].lower():
            log('OK %s' % resp.status, url)
        ctype = resp.headers.get('Content-Type', 'application/octet-stream')
        final = resp.geturl()
        is_pl = '.m3u8' in final.split('?')[0].lower() or 'mpegurl' in ctype.lower()
        if is_pl:
            body = resp.read(5 * 1024 * 1024)
            resp.close()
            text = body.decode('utf-8', 'ignore')
            if text.lstrip().startswith('#EXTM3U'):
                return self._send(200, rewrite(text, final, ref).encode(),
                                  'application/vnd.apple.mpegurl')
            return self._send(200, body, ctype)
        self.send_response(resp.status)
        self.send_header('Content-Type', ctype)
        for h in ('Content-Length', 'Content-Range', 'Accept-Ranges'):
            if resp.headers.get(h):
                self.send_header(h, resp.headers[h])
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Connection', 'close')
        self.end_headers()
        try:
            while True:
                chunk = resp.read(64 * 1024)
                if not chunk:
                    break
                self.wfile.write(chunk)
        except (BrokenPipeError, ConnectionResetError, OSError):
            pass
        finally:
            resp.close()


def check(src):
    """Uji setiap saluran dalam senarai M3U dari komputer ini."""
    if re.match(r'^https?://', src, re.I):
        text = urllib.request.urlopen(urllib.request.Request(src, headers={'User-Agent': UA}), timeout=25).read().decode('utf-8', 'ignore')
    else:
        text = open(src, encoding='utf-8', errors='ignore').read()
    chans, m = [], None
    for l in (x.strip() for x in text.splitlines()):
        if l.startswith('#EXTINF'):
            m = {'name': l.split(',', 1)[-1].strip(), 'ref': ''}
        elif m and re.match(r'^#EXTVLCOPT:\s*http-(referrer|referer)\s*=', l, re.I):
            m['ref'] = l.split('=', 1)[1].strip()
        elif l and not l.startswith('#') and m:
            m['url'] = l
            chans.append(m)
            m = None
    print('Menguji %d saluran dari komputer ini...\n' % len(chans))
    for c in chans:
        h = {'User-Agent': UA}
        if c['ref']:
            h['Referer'] = c['ref']
        try:
            r = urllib.request.urlopen(urllib.request.Request(c['url'], headers=h), timeout=15)
            head = r.read(400).decode('utf-8', 'ignore').lstrip()
            r.close()
            if head.startswith('#EXTM3U'):
                res = 'BOLEH (HLS)'
            elif head.startswith('<'):
                res = 'ADA tetapi format DASH/lain (tidak disokong)'
            else:
                res = 'ADA tetapi bukan senarai strim'
        except urllib.error.HTTPError as e:
            res = 'DITOLAK %s' % e.code
        except Exception as e:
            res = 'GAGAL SAMBUNG (%s)' % str(e)[:60]
        print('%-34s %s%s' % (c['name'][:34], res, '   [perlu referrer]' if c['ref'] else ''))
    print('\nSalin keputusan ini dan hantar kepada saya jika masih bermasalah.')


def lan_ip():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(('8.8.8.8', 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except OSError:
        return '127.0.0.1'


def main():
    if '--check' in sys.argv:
        i = sys.argv.index('--check')
        check(sys.argv[i + 1] if len(sys.argv) > i + 1 else 'https://iptv-org.github.io/iptv/countries/my.m3u')
        return
    port = 8080
    if '--port' in sys.argv:
        port = int(sys.argv[sys.argv.index('--port') + 1])
    lan = '--lan' in sys.argv
    srv = ThreadingHTTPServer(('0.0.0.0' if lan else '127.0.0.1', port), Handler)
    print('IPTV Home berjalan.')
    print('  Komputer ini : http://127.0.0.1:%d' % port)
    if lan:
        print('  Telefon (WiFi sama) : http://%s:%d' % (lan_ip(), port))
    print('Tutup tetingkap ini untuk berhenti.')
    if '--no-browser' not in sys.argv:
        threading.Timer(1.0, lambda: webbrowser.open('http://127.0.0.1:%d' % port)).start()
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == '__main__':
    main()
