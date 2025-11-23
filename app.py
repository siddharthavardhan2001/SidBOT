from flask import Flask, request, jsonify, send_from_directory
from gemini_api import get_gemini_response
from speech_to_text import transcribe_audio



app = Flask(__name__)  

@app.route("/ui")
def serve_ui():
    return send_from_directory("frontend", "index.html")

@app.route('/')
def index():
    return 'Voice Bot Backend Running'

@app.route('/upload_audio', methods=['POST'])
def upload_audio():
    audio_file = request.files.get('file')
    if not audio_file:
        return jsonify({'error': 'No audio file provided'}), 400
    transcript = transcribe_audio(audio_file)
    response = get_gemini_response(transcript)
    return jsonify({'transcript': transcript, 'response': response})


@app.route('/chat', methods=['POST'])
def chat():
    text_input = request.json.get('message')
    if not text_input:
        return jsonify({'error': 'No input provided'}), 400
    
    response = get_gemini_response(text_input)
    #speak_text(response)
    return jsonify({'response': response})


if __name__ == '__main__':
    app.run(debug=True)
