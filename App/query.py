from flask import Blueprint, request, jsonify
from transformers import pipeline

from vectors import get_context_for_question, has_documents

query_bp = Blueprint('query', __name__)

qa_model = pipeline(
    'question-answering',
    model='distilbert-base-cased-distilled-squad'
)

@query_bp.route('/query', methods=['POST'])
def query():
    question = request.form.get('question')

    if not question:
        return jsonify({'error': 'No question provided'}), 400

    if not has_documents():
        return jsonify({'error': 'No PDF uploaded yet'}), 400

    context_chunks = get_context_for_question(question, top_k=3)
    context = ' '.join(context_chunks)

    answer = qa_model(
        question=question,
        context=context
    )

    return jsonify({
        'question': question,
        'answer': answer['answer']
    })
