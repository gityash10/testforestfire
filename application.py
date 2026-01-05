import pickle
from flask import Flask, render_template, request
import numpy as np

application = Flask(__name__)
app = application  # deployment compatibility


# Load model and scaler
ridge_model = pickle.load(open('models/ridge.pkl', 'rb'))
standard_scaler = pickle.load(open('models/scaler.pkl', 'rb'))


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/predictdata', methods=['GET', 'POST'])
def predict_datapoint():
    if request.method == 'POST':
        try:
            Temperature = float(request.form.get('Temperature'))
            RH = float(request.form.get('RH'))
            Ws = float(request.form.get('Ws'))
            Rain = float(request.form.get('Rain'))
            FFMC = float(request.form.get('FFMC'))
            DMC = float(request.form.get('DMC'))
            ISI = float(request.form.get('ISI'))
            classes = float(request.form.get('classes'))
            Region = float(request.form.get('Region'))

            input_data = [[
                Temperature, RH, Ws, Rain,
                FFMC, DMC, ISI,
                classes, Region
            ]]

            new_data_scaled = standard_scaler.transform(input_data)
            result = ridge_model.predict(new_data_scaled)

            return render_template('home.html', prediction=result[0])

        except Exception as e:
            return f"Error occurred: {e}"

    return render_template('home.html')


if __name__ == '__main__':
    app.run(debug=True)
