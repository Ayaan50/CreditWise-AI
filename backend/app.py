from flask import Flask

app = Flask(__name__)

# Home route
@app.route('/')
def home():
    return '''
    <h1>Backend Running</h1>
    <a href="/hello">Go to Hello</a><br>
    <a href="/test">Go to Test</a>
    '''

# Practice route 1
@app.route('/hello')
def hello():
    return "Hello Backend"

# Practice route 2
@app.route('/test')
def test():
    return "Testing backend"

if __name__ == '__main__':
    app.run(debug=True)