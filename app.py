from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    crop = request.form['crop']
    return f"Recommended fertilizer for {crop} is NPK Mix (Dummy Output)"

if __name__ == "__main__":
    app.run(debug=True)