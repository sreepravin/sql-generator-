from flask import Flask, request, jsonify
from flask_cors import CORS
from controller import process
import sys
import os

app = Flask(__name__)
CORS(app, resources={r"/api/*": {"origins": "*"}})  # Enable CORS for all origins

@app.route('/api/query', methods=['POST'])
def query():
    try:
        data = request.get_json()
        question = data.get('question', '')
        
        if not question:
            return jsonify({'error': 'Question is required'}), 400
        
        sql, result = process(question)
        
        # Convert DataFrame to dict for JSON serialization
        if hasattr(result, 'to_dict'):
            result_data = result.to_dict('records')
        else:
            result_data = str(result)
        
        return jsonify({
            'sql': sql,
            'result': result_data,
            'success': True
        })
    
    except Exception as e:
        return jsonify({
            'error': str(e),
            'success': False
        }), 500

@app.route('/api/health', methods=['GET'])
def health():
    return jsonify({'status': 'ok'})

if __name__ == '__main__':
    app.run(debug=False, port=5000, use_reloader=False)
