from flask import *

app = Flask(__name__)

@app.route('/')
def pagina_inicial():
    return render_template('niverzinho.html')


@app.route('/saberano', methods=['post'])
def saber_ano():
    idade_user = request.form.get('idade')
    ano = 2025 - int(idade_user)
    return render_template('dataniverzinho.html', ano_user=ano)

@app.route('/saberdate', methods=['post'])
def saber_dat_nascimento():
    data = request.form.get('datadenascimento')
    mes = int (data.split('-')[1])
    dia = int(data.split('-')[2])
    if (mes >= 1 and mes <= 6):
        return 'Você vai ser bombeiro(a)'

    else:
        return 'Você vai ser sofredor... ops, professor'



app.run()