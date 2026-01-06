###############################################################################
# File Name: assignment_11.py
#
# Description: This program implements a simple Flask web application that 
# converts temperatures between Celsius and Fahrenheit based on user input 
# from an HTML form and displays the result on the homepage.
#
# Record of Revisions (Date | Author | Change):
# 04/20/2025 | Rhys DeLoach | Initial creation
###############################################################################

from flask import Flask,render_template,request

app = Flask(__name__)


@app.route('/')
def home():
    return render_template('home.html')

@app.route('/Prediction',methods=['POST','GET'])
def predict():
    if request.method == 'POST':
        unit = request.form.get('unit')
        temp = request.form.get('tempValue')
        if unit == 'Centigrade':
            if temp == '':
                return render_template('home.html')
            else:
                prediction = f'{temp} deg C is {int((int(temp) * (9/5)) + 32)} deg F'
                return render_template('home.html', prediction = prediction)

        elif unit == 'Fahrenheit':
            if temp == '':
                return render_template('home.html')
            else:
                prediction = f'{temp} deg C is {int((int(temp) - 32) * (5/9))} deg F'
                return render_template('home.html', prediction = prediction)
        else:
            return render_template('home.html')
    return render_template('home.html')


app.run(debug=True)