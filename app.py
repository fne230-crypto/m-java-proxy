from flask import Flask, request, Response
import urllib.request
import urllib.parse
import re

app = Flask(__name__)

@app.route('/')
def home():
    return """
    <h2>J2ME Proxy Server is Running!</h2>
    <p>Use /search?q=YOUR_QUERY to search via Google.</p>
    """

@app.route('/search')
def search():
    query = request.args.get('q', '')
    if not query:
        return "Please provide a search term using ?q=keyword"
    
    # آدرس جستجوی سبک برای گوشی‌های قدیمی
    url = f"https://lite.duckduckgo.com/lite/?q={urllib.parse.quote(query)}"
    
    req = urllib.request.Request(
        url,
        headers={'User-Agent': 'Mozilla/5.0 (J2ME/MIDP)'}
    )
    
    try:
        with urllib.request.urlopen(req) as response:
            html = response.read().decode('utf-8', errors='ignore')
            
        # پاکسازی لینک‌ها برای اینکه گوشی جاوا راحت‌تر باز کند
        # تبدیل لینک‌های نسبی به مطلق
        html = html.replace('href="//', 'href="https://')
        
        return Response(html, content_type='text/html; charset=utf-8')
    except Exception as e:
        return f"Error fetching data: {str(e)}"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
