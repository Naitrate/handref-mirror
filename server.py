#!/usr/bin/env python3
import http.server
import os
import socketserver

ROOT = os.path.dirname(os.path.abspath(__file__))


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=ROOT, **kwargs)

    def do_POST(self):
        if self.path.startswith('/cdn-cgi/rum'):
            self.send_response(204)
            self.end_headers()
        else:
            self.send_error(501, 'Unsupported method (%r)' % self.command)


class Server(socketserver.ThreadingMixIn, http.server.HTTPServer):
    daemon_threads = True
    allow_reuse_address = True


if __name__ == '__main__':
    with Server(('0.0.0.0', 8082), Handler) as httpd:
        httpd.serve_forever()
