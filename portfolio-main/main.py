#Импорт
from flask import Flask, render_template,request, redirect



app = Flask(__name__)

#Запуск страницы с контентом
@app.route('/', methods=['GET', 'POST'])
def index():
    button_python = False
    button_tg = False
    button_html = False
    button_db = False
    if request.method == 'POST':
        button_python = request.form.get('button_python')
        button_tg = request.form.get('button_tg')

    return render_template(
        'index.html',
        button_python=button_python,
        button_tg=button_tg,

    )




if __name__ == "__main__":
    app.run(debug=True)