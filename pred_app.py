from flask import Flask, request, render_template,jsonify
import joblib

app = Flask(__name__)

# Load your machine learning model
model = joblib.load('crop_model')

# Define a function to predict crop based on input features
def predict_crop(input_features):
    prediction = model.predict([input_features])
    return prediction[0]

@app.route('/')
def hello(name=None):
    return render_template('crop_pred.html', name=name)

@app.route('/results', methods=["POST"])
def get_value():
    if request.method == "POST":
        data = request.get_json()
        N = float(data['nitrogen'])
        P = float(data['phosphorous'])
        K = float(data['potassium'])
        temperature = float(data['temperature'])
        humidity = float(data['humidity'])
        ph = float(data['ph'])
        rainfall = float(data['rainfall'])
        
        # Make prediction
        input_features = [N, P, K, temperature, humidity, ph, rainfall]
        predicted_crop = predict_crop(input_features)
        
        return jsonify({'prediction': predicted_crop})

if __name__ == "__main__":
    app.run(debug=True)


# from flask import Flask, request, render_template, redirect, url_for
# import pickle

# app = Flask(__name__)

# # Load the machine learning model
# with open('crop_model', 'rb') as f:
#     model = pickle.load(f)

# # Define a function to perform prediction
# def predict_crop(input_features):
#     # Perform prediction using the loaded model
#     predicted_crop = model.predict([input_features])
#     return predicted_crop[0]

# @app.route('/')
# def index():
#     return render_template('crop_pred.html')

# @app.route('/predict', methods=['POST'])
# def predict():
#     if request.method == 'POST':
#         # Obtain input data from the form
#         N = float(request.form['nitrogen'])
#         P = float(request.form['phosphorous'])
#         K = float(request.form['potassium'])
#         temperature = float(request.form['temperature'])
#         humidity = float(request.form['humidity'])
#         ph = float(request.form['ph'])
#         rainfall = float(request.form['rainfall'])
        
#         # Make prediction
#         input_features = [N, P, K, temperature, humidity, ph, rainfall]
#         predicted_crop = predict_crop(input_features)
        
#         # Redirect to the result page with the predicted crop as parameter
#         return redirect(url_for('result', predicted_crop=predicted_crop))

# @app.route('/result')
# def result():
#     predicted_crop = request.args.get('predicted_crop')
#     return render_template('result.html', predicted_crop=predicted_crop)

# if __name__ == '__main__':
#     app.run(debug=True)
