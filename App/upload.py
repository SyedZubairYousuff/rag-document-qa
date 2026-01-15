from flask import Blueprint, request, render_template
import os
from PyPDF2 import PdfReader

from vectors import add_vectors, chunk_text

upload_bp = Blueprint('upload', __name__)
os.makedirs('uploads', exist_ok=True)

@upload_bp.route('/upload', methods=['POST'])
def upload():
    file = request.files.get('file')

    if not file:
        return render_template('index.html', error='No file selected')

    file_path = os.path.join('uploads', file.filename)
    file.save(file_path)

    reader = PdfReader(file_path)
    text = ''

    for page in reader.pages:
        if page.extract_text():
            text += page.extract_text()

    chunks = chunk_text(text)
    add_vectors(chunks)

    return render_template(
        'index.html',
        message='PDF uploaded successfully',
        total_chunks=len(chunks)
    )
