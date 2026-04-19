from flask import Flask, render_template_string
import time

app = Flask(__name__)

# এখানে আপনার SMC লজিক থাকবে
def get_signal():
    # লজিক অনুযায়ী সিগন্যাল রিটার্ন করবে
    return "SELL - Strong Confirmation"

@app.route('/')
def index():
    signal = get_signal()
    html = f"""
    <html>
        <body style="background:#121212; color:white; text-align:center; padding:50px;">
            <h1>Live Signal Dashboard</h1>
            <div style="font-size:50px; color:yellow;">{signal}</div>
            <p>প্রতি ১ মিনিট পর রিফ্রেশ করুন</p>
        </body>
    </html>
    """
    return render_template_string(html)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
