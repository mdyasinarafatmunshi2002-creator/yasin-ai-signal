import http.server
import socketserver
import os

# সিগন্যালের লজিক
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
            <body style="background:#000; color:#fff; text-align:center; padding:50px; font-family:sans-serif;">
                <h1>Signal Bot</h1>
                <div style="font-size:40px; color:yellow; margin:20px;">{signal}</div>
                <p>এটি আপনার লাইভ সিগন্যাল ড্যাশবোর্ড</p>
            </body>
        </html>
        """
        self.wfile.write(html.encode())

# Render.com এর জন্য পোর্ট কনফিগারেশন
PORT = int(os.environ.get("PORT", 8000))
with socketserver.TCPServer(("", PORT), MyHandler) as httpd:
    print(f"Server started at port {PORT}")
    httpd.serve_forever()
    
