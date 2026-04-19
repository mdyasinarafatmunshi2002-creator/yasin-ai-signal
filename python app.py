import http.server
import socketserver
import os

# সিগন্যাল লজিক
def get_market_signal():
    return "SELL - 82% CONFIDENCE"

class MyHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.end_headers()
        
        signal = get_market_signal()
        html = f"""
        <html>
            <head><meta name="viewport" content="width=device-width, initial-scale=1"></head>
            <body style="background:#121212; color:#fff; text-align:center; padding:50px; font-family:sans-serif;">
                <h1 style="color:#00ff00;">AI Trading Signal Bot</h1>
                <div style="font-size:40px; color:yellow; margin:20px; border:2px solid yellow; padding:20px;">
                    {signal}
                </div>
                <p>সিস্টেম রেডি আছে। পরবর্তী সিগন্যালের জন্য অপেক্ষা করুন।</p>
            </body>
        </html>
        """
        self.wfile.write(html.encode())

# সার্ভার রান করা
PORT = int(os.environ.get("PORT", 8000))
with socketserver.TCPServer(("", PORT), MyHandler) as httpd:
    print(f"Server started at port {PORT}")
    httpd.serve_forever()
