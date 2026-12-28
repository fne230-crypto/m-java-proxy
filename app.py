from flask import Flask, request, Response

app = Flask(__name__)

@app.route('/')
def home():
    return "Server is running!"

@app.route('/proxy')
def proxy():
    # این بخش فعلاً برای تست است
    return "Proxy is active!"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
