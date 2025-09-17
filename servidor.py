#importei o pacote para criar app web
from flask import *

#instanciei o objeto Flask
app = Flask(__name__)

#criando uma rota endpoint
@app.route('/')
def pagina_principal():
    return render_template('eliza.html')

@app.route('/maisinfo')
def saber_suino():
    return render_template('terceirodia.html')

@app.route('/verificar')
def verificar_convidado():
    nome= request.values.get('nomepessoa')
    convidados = ['tata', 'tete', 'tutu', 'titi', 'toto']

    if nome in convidados:
        return render_template('sortudinhos.html')
    else:
        return render_template('azaradinhos.html')

    print()



#executando o servidor
app.run()



