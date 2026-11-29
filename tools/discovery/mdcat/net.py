"""HTTP helper: public pages and APIs only, with backoff on 429/5xx. Never gets around
authentication, captchas, paywalls or DRM: on 401/403 it stops and reports."""
import time, urllib.error, urllib.request

UA = {'User-Agent': 'MicDropCatalog/1.0 (editorial research; contact via project owner)'}

class Blocked(Exception): pass

class _HttpsRedirect(urllib.request.HTTPRedirectHandler):
    """Redirects to http:// become https:// (in this environment only HTTPS goes through the proxy)."""
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        if newurl.startswith('http://'): newurl = 'https://' + newurl[7:]
        return super().redirect_request(req, fp, code, msg, headers, newurl)

_OPENER = urllib.request.build_opener(_HttpsRedirect)

def get(url, timeout=60, tries=3, headers=None):
    # In this environment only HTTPS goes through the proxy; plain http:// URLs (e.g. BBC feeds) fail on DNS.
    # Try https:// first (same resource; most hosts redirect) and fall back to http:// if that fails.
    if url.startswith('http://'):
        try: return get('https://' + url[7:], timeout, tries, headers)
        except Blocked: raise
        except Exception: pass
    h = dict(UA, **(headers or {}))
    for k in range(tries):
        try:
            return _OPENER.open(urllib.request.Request(url, headers=h), timeout=timeout).read()
        except urllib.error.HTTPError as e:
            if e.code in (401, 403): raise Blocked(f'{e.code} {url[:80]}')   # access control: stop, don't retry
            if e.code not in (429, 500, 502, 503, 504) or k == tries - 1: raise
            time.sleep(2 * (k + 1))
        except urllib.error.URLError:
            if k == tries - 1: raise
            time.sleep(2 * (k + 1))
