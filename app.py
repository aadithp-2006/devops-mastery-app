from flask import Flask

app = Flask(__name__)
visit_count = 0

@app.route('/')
def home():
    global visit_count
    visit_count += 1


    return f"<h1>Welcome to my DevOps App</h1><p>Page refresh count: {visit_count}</p>"


@app.route('/health')
def health():
    return {"status": "UP"}, 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
