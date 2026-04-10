from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/internships')
def internships():
    return render_template('internships.html')



@app.route('/refer')
def refer():
    return render_template('refer.html')

@app.route('/english-course')
def english_course():
    return render_template('pdf_view.html')

if __name__ == '__main__':
    app.run(debug=True)