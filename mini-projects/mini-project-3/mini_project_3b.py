###############################################################################
# File Name: mini_project_03b.py
#
# Description: This program creates a Flask web app that takes user input for 
# Test and Group, feeds it into a previously saved machine learning pipeline, 
# and displays the predicted class on the homepage. It uses joblib to load the 
# pipeline and ensures the input is formatted as a DataFrame for compatibility.
#
# Record of Revisions (Date | Author | Change):
# 04/20/2025 | Rhys DeLoach | Initial creation
###############################################################################

# Import Libraries
from flask import Flask,render_template,request
import joblib
import pandas as pd

app = Flask(__name__) # Initialize App

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/Prediction',methods=['POST','GET'])
def predict():
    if request.method == 'POST':
        pipeline = joblib.load('static/models/model_pipeline.pkl') # Load the pipeline

        group = request.form.get('group') # Get group value
        test = request.form.get('testValue') # Get test value

        input = pd.DataFrame({'Test': [float(test)],'Group': [group]}) # Convert into valid input format

        prediction = pipeline.predict(input) # Make prediction with pipeline
        return render_template('home.html', prediction = prediction)
    
    return render_template('home.html')


app.run(debug=True)