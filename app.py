from flask import (
                Flask,
                redirect,
                request,
                render_template,
                abort
                )
from models import (
    increament_visit_count,
    DB_NAME,
    delete_url_by_code,
    insert_url,
    get_all_urls,
    get_url,
    init_db  
    )
from service import generate_short_code

app = Flask(__name__)
init_db()
PORT = 5000

@app.route('/', methods=['GET','POST'])
def index():
    if not request.method == 'POST':
        all_urls = get_all_urls()
        return render_template('index.html', all_urls = all_urls, port = PORT)
    
    original_url = request.form.get('url')
    short_code = generate_short_code()
    insert_url(original_url, short_code)
    return redirect('/')

@app.route('/about')
def about():
    return "url shortner built using flask"

@app.route('/delete/<short_code>',methods=['POST'])
def delete_record(short_code):
    delete_url_by_code(short_code)
    return redirect("/")

@app.route('/<short_code>')
def redirect_url(short_code):
    row = get_url(short_code)
    if not row:
        abort(404)
    increament_visit_count(short_code)
    original_url = row[1]
    return redirect(original_url)
@app.errorhandler(404)
def page_not_found(e):
    return render_template("404.html"), 404

if __name__ == "__main__":
    app.run(
        debug=True,
        port=PORT,
        host='0.0.0.0'
        )
