from flask import Flask, render_template

app = Flask (__name__)

@app.route('/ola')
@app.route('/')
def index():
    return 'ola mundo'

@app.route('/noticia')
def index():
    return  'ola mundo'


@app.route('/contato')
def index():
    return render_template('contato.html')

if __name__ == '__main__ ' :
    app.run()
    
    