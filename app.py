from flask import Flask, render_template, request, jsonify
from datetime import datetime
import os

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 8 * 1024 * 1024

PILLARS = {
 'jana': {'name':'JanaSahayak','tag':'Civic services','intro':'Understand public-service forms and prepare before you visit an office.','prompts':['Explain a government form','Prepare a document checklist','Draft an application']},
 'dukaan': {'name':'DukaanDost','tag':'Small business','intro':'Keep simple voice-first records for sales, credit and stock.','prompts':['Record a sale','Track customer udhaar','Check low stock']},
 'namma': {'name':'NammaCare','tag':'Everyday access','intro':'Make everyday digital information easier to understand and act on.','prompts':['Explain a message','Make a reminder','Guide me through a phone task']}
}

@app.get('/')
def home():
    return render_template('index.html')

@app.get('/health')
def health():
    return jsonify(status='ok', app='Sahayak AI', time=datetime.utcnow().isoformat()+'Z')

@app.post('/api/assist')
def assist():
    data = request.get_json(silent=True) or {}
    pillar = data.get('pillar','jana')
    text = (data.get('text') or '').strip()
    if pillar not in PILLARS:
        return jsonify(error='Unknown assistant'), 400
    if not text:
        return jsonify(error='Please enter or speak a question.'), 400
    answer = respond(pillar, text)
    return jsonify(pillar=PILLARS[pillar]['name'], answer=answer, demo_mode=True)

def respond(pillar, text):
    q = text.lower()
    if pillar == 'jana':
        if any(w in q for w in ['document','ಬೇಕಾದ','ದಾಖಲೆ','papers','checklist']):
            return 'ಸಾಮಾನ್ಯವಾಗಿ ಗುರುತಿನ ಚೀಟಿ, ವಿಳಾಸದ ದಾಖಲೆ, ಅರ್ಜಿ ಮತ್ತು ಸಂಬಂಧಿತ ಪ್ರಮಾಣಪತ್ರಗಳನ್ನು ಸಿದ್ಧವಾಗಿಡಿ. ಯಾವ ಯೋಜನೆ ಅಥವಾ ಅರ್ಜಿ ಎಂದು ತಿಳಿಸಿದರೆ ಪಟ್ಟಿಯನ್ನು ಇನ್ನಷ್ಟು ಸ್ಪಷ್ಟಪಡಿಸಬಹುದು.\n\nಸೂಚನೆ: ಇದು ಸಾಮಾನ್ಯ ಮಾರ್ಗದರ್ಶನ ಮಾತ್ರ. ಅಧಿಕೃತ ಪಟ್ಟಿಯನ್ನು ಸಂಬಂಧಿಸಿದ ಸರ್ಕಾರಿ ಕಚೇರಿ ಅಥವಾ ಪೋರ್ಟಲ್‌ನಲ್ಲಿ ಪರಿಶೀಲಿಸಿ.'
        if any(w in q for w in ['aadhaar','ಆಧಾರ್','address','ವಿಳಾಸ']):
            return 'ಈ ಅರ್ಜಿಯಲ್ಲಿ ಆಧಾರ್ ಸಂಖ್ಯೆಯನ್ನು ಕೇಳಿದ್ದರೆ, ಅದನ್ನು ಅಧಿಕೃತ ಅರ್ಜಿಯಲ್ಲಿರುವ ಸೂಚನೆಯಂತೆ ಮಾತ್ರ ನಮೂದಿಸಿ. ವಿಳಾಸದ ವಿವರಗಳನ್ನು ನಿಮ್ಮ ಮಾನ್ಯ ದಾಖಲೆಗಳೊಂದಿಗೆ ಹೊಂದಿಸಿ. OTP ಅಥವಾ ಸಂಪೂರ್ಣ ಗುರುತಿನ ಸಂಖ್ಯೆಯನ್ನು ಇಲ್ಲಿ ಹಂಚಿಕೊಳ್ಳಬೇಡಿ.'
        return 'ಈ ಅರ್ಜಿಯನ್ನು ಅರ್ಥಮಾಡಿಕೊಳ್ಳಲು ಮೊದಲು ಅದರ ಹೆಸರು ಮತ್ತು ಯಾವ ಸೇವೆಗೆ ಬಳಸಲಾಗುತ್ತದೆ ಎಂಬುದನ್ನು ತಿಳಿದುಕೊಳ್ಳೋಣ. ಪ್ರತಿಯೊಂದು ಕ್ಷೇತ್ರದ ಶೀರ್ಷಿಕೆಯನ್ನು ಇಲ್ಲಿ ಟೈಪ್ ಮಾಡಿ ಅಥವಾ ಓದಿ. ನಾನು ಸರಳ ಕನ್ನಡದಲ್ಲಿ ಅದರ ಅರ್ಥ ಮತ್ತು ಸಾಮಾನ್ಯವಾಗಿ ಯಾವ ಮಾಹಿತಿ ಬೇಕಾಗುತ್ತದೆ ಎಂದು ವಿವರಿಸುತ್ತೇನೆ.\n\nಗಮನಿಸಿ: ನಾನು ಅರ್ಜಿಯನ್ನು ಸರ್ಕಾರಿ ಪೋರ್ಟಲ್‌ಗೆ ಸಲ್ಲಿಸುವುದಿಲ್ಲ; ನಿಯಮಗಳು ಮತ್ತು ಅರ್ಹತೆಯನ್ನು ಅಧಿಕೃತ ಮೂಲದಲ್ಲಿ ಪರಿಶೀಲಿಸಿ.'
    if pillar == 'dukaan':
        if any(w in q for w in ['udhaar','credit','ಬಾಕಿ','ಸಾಲ']):
            return 'ಗ್ರಾಹಕರ ಬಾಕಿ ದಾಖಲಿಸಲು: ಗ್ರಾಹಕರ ಹೆಸರು, ದಿನಾಂಕ, ಒಟ್ಟು ಮೊತ್ತ ಮತ್ತು ಈಗಾಗಲೇ ಪಾವತಿಸಿದ ಮೊತ್ತವನ್ನು ಬರೆಯಿರಿ. ಬಾಕಿ = ಒಟ್ಟು ಮೊತ್ತ − ಪಾವತಿಸಿದ ಮೊತ್ತ. ಗ್ರಾಹಕರ ಅನುಮತಿಯಿಲ್ಲದೆ ಅವರ ವೈಯಕ್ತಿಕ ಮಾಹಿತಿಯನ್ನು ಹಂಚಿಕೊಳ್ಳಬೇಡಿ.'
        if any(w in q for w in ['stock','ಸ್ಟಾಕ್','ಕಡಿಮೆ','inventory']):
            return 'ಕಡಿಮೆ ಸ್ಟಾಕ್ ಪರಿಶೀಲನೆಗೆ: ವಸ್ತುವಿನ ಹೆಸರು, ಈಗಿರುವ ಪ್ರಮಾಣ ಮತ್ತು ಕನಿಷ್ಠ ಬೇಕಾದ ಪ್ರಮಾಣವನ್ನು ದಾಖಲಿಸಿ. ಈಗಿರುವ ಪ್ರಮಾಣ ಕನಿಷ್ಠ ಮಟ್ಟಕ್ಕಿಂತ ಕಡಿಮೆ ಅಥವಾ ಸಮನಾದರೆ ಮರುಆರ್ಡರ್ ಮಾಡಲು ನೆನಪಿಡಿ.'
        return 'ಮಾರಾಟ ದಾಖಲಿಸಲು ವಸ್ತುವಿನ ಹೆಸರು, ಪ್ರಮಾಣ, ಪ್ರತಿ ಘಟಕದ ಬೆಲೆ ಮತ್ತು ಪಾವತಿ ವಿಧಾನವನ್ನು ದಾಖಲಿಸಿ. ಒಟ್ಟು = ಪ್ರಮಾಣ × ಘಟಕದ ಬೆಲೆ. ಇದು ಪ್ರದರ್ಶನ ಮಾದರಿ; ಈ ಡೆಮೋ ನಿಮ್ಮ ದಾಖಲೆಗಳನ್ನು ಶಾಶ್ವತವಾಗಿ ಉಳಿಸುವುದಿಲ್ಲ.'
    if any(w in q for w in ['remind','ನೆನಪಿಸು','reminder']):
        return 'ನೆನಪಿಗಾಗಿ ಕೆಲಸದ ಹೆಸರು, ದಿನಾಂಕ ಮತ್ತು ಸಮಯವನ್ನು ನಮೂದಿಸಿ. ಈ ಪ್ರೋಟೋಟೈಪ್ ನೆನಪಿನ ಪಠ್ಯವನ್ನು ಸಿದ್ಧಪಡಿಸುತ್ತದೆ; ಬ್ರೌಸರ್ ಮುಚ್ಚಿದ ನಂತರವೂ ಸೂಚನೆ ಕಳುಹಿಸುವುದಿಲ್ಲ.'
    if any(w in q for w in ['message','sms','ಸಂದೇಶ','explain']):
        return 'ಸಂದೇಶದ ಪಠ್ಯವನ್ನು ಇಲ್ಲಿ ಅಂಟಿಸಿ. ನಾನು ಅದನ್ನು ಸರಳ ಭಾಷೆಯಲ್ಲಿ ಅರ್ಥೈಸಲು ಸಹಾಯ ಮಾಡುತ್ತೇನೆ. ಬ್ಯಾಂಕ್ OTP, ಪಾಸ್‌ವರ್ಡ್ ಅಥವಾ ಸಂಪೂರ್ಣ ಖಾತೆ ಸಂಖ್ಯೆಯನ್ನು ಅಂಟಿಸಬೇಡಿ.'
    return 'ನೀವು ಮಾಡಬೇಕಾದ ಕೆಲಸವನ್ನು ಒಂದು ವಾಕ್ಯದಲ್ಲಿ ವಿವರಿಸಿ. ನಾನು ಅದನ್ನು ಸಣ್ಣ, ಕ್ರಮಬದ್ಧ ಹಂತಗಳಾಗಿ ವಿವರಿಸುತ್ತೇನೆ. ಈ ಡೆಮೋ ಸಾಮಾನ್ಯ ಮಾರ್ಗದರ್ಶನ ನೀಡುತ್ತದೆ; ನಿಮ್ಮ ಫೋನ್‌ನಲ್ಲಿ ನೇರವಾಗಿ ಕ್ರಮ ಕೈಗೊಳ್ಳುವುದಿಲ್ಲ.'

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.getenv('PORT','5000')), debug=False)
