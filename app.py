from flask import Flask, render_template, request, redirect, url_for, flash, send_file
import os
import secrets

app = Flask(__name__)
app.secret_key = 'supersecretkey'  # for flash messages

PDF_FOLDER = 'pdfs'
if not os.path.exists(PDF_FOLDER):
    os.makedirs(PDF_FOLDER)

# Admin panel home
@app.route('/')
def index():
    files = os.listdir(PDF_FOLDER)
    return render_template('index.html', files=files)

# Upload PDF
@app.route('/upload', methods=['GET', 'POST'])
def upload():
    if request.method == 'POST':
        if 'pdf' not in request.files:
            flash('No file part')
            return redirect(request.url)
        file = request.files['pdf']
        if file.filename == '':
            flash('No selected file')
            return redirect(request.url)
        # Generate unique code if not provided
        code = request.form.get('code') or secrets.token_urlsafe(8)
        filename = f"{code}.pdf"
        file.save(os.path.join(PDF_FOLDER, filename))
        flash(f'PDF uploaded successfully! Code: {code}')
        return redirect(url_for('index'))
    return render_template('upload.html')

# Download route
@app.route('/t/<code>')
def download(code):
    path = os.path.join(PDF_FOLDER, f"{code}.pdf")
    if os.path.exists(path):
        return send_file(path, as_attachment=True)
    return "File not found", 404

if __name__ == "__main__":
    app.run(debug=True)
