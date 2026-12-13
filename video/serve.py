import threading, http.server, functools, socketserver, os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def start(port=8771):
    h=functools.partial(http.server.SimpleHTTPRequestHandler, directory=ROOT)
    h.log_message=lambda *a,**k:None
    socketserver.TCPServer.allow_reuse_address=True
    s=socketserver.ThreadingTCPServer(("127.0.0.1",port),h)
    threading.Thread(target=s.serve_forever,daemon=True).start()
    return s
