#!/usr/bin/env python3
# Copyright (C) 2026 Ga Hing Woo <gahing@gahingwoo.com>
#
# This program is free software; you can redistribute it and/or modify it under
# the terms of the GNU General Public License version 2 as published by the
# Free Software Foundation.
#
# This program is distributed in the hope that it will be useful, but WITHOUT
# ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
# FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License along with
# this program; if not, see <https://www.gnu.org/licenses/>.
"""Drive headless Chrome over the DevTools protocol. Standard library only:
it speaks the protocol over a minimal WebSocket client. From edk2-webflash's
tests/browser.py, by the same author.

    python3 tools/browser.py shot URL OUT.png [JS]    run JS (optional) and save a PNG

tools/test_download.py uses its Page as a module.

CHROME names the browser (default: google-chrome, chromium). The page is
loaded with a 1280x900 window; WIDTH and HEIGHT change it. FULL=1 takes the
whole page, not only the window. PROFILE_DIR is where the browser's
throwaway profile goes (a snap Chromium cannot use /tmp).
"""
import base64
import json
import os
import shutil
import socket
import struct
import subprocess
import sys
import tempfile
import time
import urllib.request


class WS:
    def __init__(self, url):
        host_port, path = url[len('ws://'):].split('/', 1)
        host, port = host_port.split(':')
        self.s = socket.create_connection((host, int(port)))
        key = base64.b64encode(os.urandom(16)).decode()
        self.s.sendall((f'GET /{path} HTTP/1.1\r\nHost: {host_port}\r\nUpgrade: websocket\r\nConnection: Upgrade\r\n'
                        f'Sec-WebSocket-Key: {key}\r\nSec-WebSocket-Version: 13\r\n\r\n').encode())
        head = b''
        while b'\r\n\r\n' not in head:
            head += self.s.recv(1)
        if b' 101 ' not in head.split(b'\r\n')[0]:
            raise RuntimeError(head.decode(errors='replace'))
        self.id = 0

    def _recv(self, n):
        b = b''
        while len(b) < n:
            c = self.s.recv(n - len(b))
            if not c:
                raise EOFError
            b += c
        return b

    def send(self, obj):
        data = json.dumps(obj).encode()
        mask = os.urandom(4)
        n = len(data)
        hdr = bytes([0x81]) + (bytes([0x80 | n]) if n < 126 else bytes([0x80 | 126]) + struct.pack('>H', n) if n < 65536
                               else bytes([0x80 | 127]) + struct.pack('>Q', n))
        self.s.sendall(hdr + mask + bytes(c ^ mask[i % 4] for i, c in enumerate(data)))

    def recv(self):
        msg = b''
        while True:
            b0, b1 = self._recv(2)
            n = b1 & 0x7f
            if n == 126:
                n = struct.unpack('>H', self._recv(2))[0]
            elif n == 127:
                n = struct.unpack('>Q', self._recv(8))[0]
            msg += self._recv(n)
            if b0 & 0x80:
                return json.loads(msg)

    def call(self, method, **params):
        self.id += 1
        self.send({'id': self.id, 'method': method, 'params': params})
        while True:
            m = self.recv()
            if m.get('id') == self.id:
                if 'error' in m:
                    raise RuntimeError(f'{method}: {m["error"]}')
                return m.get('result', {})


def chrome():
    for c in [os.environ.get('CHROME'), 'google-chrome', 'chromium', 'chromium-browser']:
        if c and shutil.which(c):
            return c
    raise SystemExit('no Chrome found; set CHROME')


class Page:
    """A headless Chrome with one page, width x height (default WIDTH x
    HEIGHT)."""

    def __init__(self, width=None, height=None):
        self.port = 9300 + os.getpid() % 500
        self.prof = tempfile.mkdtemp(prefix='site-chrome-', dir=os.environ.get('PROFILE_DIR'))
        self.width = width or int(os.environ.get('WIDTH', '1280'))
        self.height = height or int(os.environ.get('HEIGHT', '900'))
        self.proc = subprocess.Popen(
            [chrome(), '--headless=new', '--no-sandbox', '--disable-gpu', '--no-first-run',
             '--hide-scrollbars', f'--remote-debugging-port={self.port}', f'--user-data-dir={self.prof}',
             f'--window-size={self.width},{self.height}', 'about:blank'],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        for _ in range(100):
            try:
                with urllib.request.urlopen(f'http://127.0.0.1:{self.port}/json/list') as r:
                    pages = [t for t in json.load(r) if t['type'] == 'page']
                if pages:
                    break
            except OSError:
                pass
            time.sleep(0.2)
        else:
            self.proc.kill()
            raise SystemExit('Chrome did not start')
        self.ws = WS(pages[0]['webSocketDebuggerUrl'])
        self.ws.call('Page.enable')
        self.ws.call('Runtime.enable')
        # A window narrower than Chrome allows is still laid out at WIDTH.
        self.ws.call('Emulation.setDeviceMetricsOverride', width=self.width, height=self.height,
                     deviceScaleFactor=1, mobile=self.width < 600)

    def open(self, url, timeout=30):
        """Load url and wait for its load event."""
        self.ws.call('Page.navigate', url=url)
        deadline = time.time() + timeout
        while time.time() < deadline:
            if self.evaluate('document.readyState') == 'complete' and self.evaluate('location.href') != 'about:blank':
                return
            time.sleep(0.2)
        raise RuntimeError(f'{url} did not load in {timeout} s')

    def evaluate(self, js):
        r = self.ws.call('Runtime.evaluate', expression=js, awaitPromise=True, returnByValue=True)
        if 'exceptionDetails' in r:
            raise RuntimeError(json.dumps(r['exceptionDetails'])[:2000])
        return r['result'].get('value')

    def shot(self, out, full=False):
        params = {'format': 'png'}
        if full:
            params['captureBeyondViewport'] = True
            m = self.ws.call('Page.getLayoutMetrics')['cssContentSize']
            params['clip'] = {'x': 0, 'y': 0, 'width': m['width'], 'height': m['height'], 'scale': 1}
        data = self.ws.call('Page.captureScreenshot', **params)['data']
        with open(out, 'wb') as f:
            f.write(base64.b64decode(data))

    def close(self):
        try:
            self.ws.call('Browser.close')
        except Exception:
            self.proc.kill()
        self.proc.wait()
        shutil.rmtree(self.prof, ignore_errors=True)


def main(argv):
    if len(argv) < 4 or argv[1] != 'shot':
        raise SystemExit(__doc__)
    page = Page()
    try:
        page.open(argv[2])
        time.sleep(float(os.environ.get('WAIT', '1')))
        if len(argv) > 4:
            page.evaluate(argv[4])
            time.sleep(1)
        page.shot(argv[3], full=os.environ.get('FULL') == '1')
        return 0
    finally:
        page.close()


if __name__ == '__main__':
    sys.exit(main(sys.argv))
