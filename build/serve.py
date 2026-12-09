import http.server, os, sys
os.chdir(sys.argv[1])
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
    def translate_path(self, p):
        p2 = p.split('?')[0]
        fs = super().translate_path(p2)
        if not os.path.exists(fs) and os.path.exists(fs + '.html'): return fs + '.html'
        return fs
http.server.ThreadingHTTPServer(('127.0.0.1', 8765), H).serve_forever()
