from flask import Flask, render_template, request

app= Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/add', methods=['GET', 'POST'])
def add_note():
    if request.method == 'POST':
        note= request.form['note']

        with open('notes.txt', 'a', encoding='utf-8') as file:
            file.write(note + '\n')
        return 'Note saved successfully! <a href="/">Go back home</a>'
    return render_template('add_note.html')
    

@app.route('/notes')
def view_notes():
    with open('notes.txt', 'r', encoding='utf-8') as f:
        notes = f.readlines()
    return render_template('view_notes.html', notes=notes)

@app.route('/search', methods=['GET', 'POST'])
def search():
    results = []
    if request.method == 'POST':
        query = request.form['query'].lower()
        with open('notes.txt', 'r', encoding='utf-8') as f:
            notes = f.readlines()
        for n in notes:
            if query in n.lower():
                results.append(n)
    return render_template('search.html', results=results)



if __name__== '__main__':
    app.run(debug=True) 
