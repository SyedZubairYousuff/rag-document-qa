from flask import Flask, render_template
from upload import upload_bp
from query import query_bp

app = Flask(__name__)
app.register_blueprint(upload_bp)
app.register_blueprint(query_bp)

@app.route('/')
def home():
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)
