import numpy as np
import joblib
import pandas as pd
from flask import Flask, request, jsonify
import os

superkart_api = Flask("SuperKart")

current_dir = os.path.dirname(os.path.abspath(__file__))
model_path = os.path.join(current_dir, "superkart_model.joblib")
model = joblib.load(model_path)

@superkart_api.route('/', methods=['GET'])
def home():
    return "Welcome to the SuperKart System"

@superkart_api.route('/v1/predict', methods=['POST'])
def predict_sales():
    data = request.get_json(force=True)
    sample = {
        'Product_Weight': data['Product_Weight'],
        'Product_Sugar_Content': data['Product_Sugar_Content'],
        'Product_Allocated_Area': data['Product_Allocated_Area'],
        'Product_MRP': data['Product_MRP'],
        'Store_Size': data['Store_Size'],
        'Store_Location_City_Type': data['Store_Location_City_Type'],
        'Store_Type': data['Store_Type'],
        'Product_Id_char': data['Product_Id_char'],
        'Store_Age_Years': data['Store_Age_Years'],
        'Product_Type_Category': data['Product_Type_Category']
    }
    input_data = pd.DataFrame([sample])
    prediction = model.predict(input_data).tolist()[0]
    return jsonify({'Sales': prediction})

@superkart_api.route('/v1/predictbatch', methods=['POST'])
def predict_sales_batch():
    file = request.files['file']
    input_data = pd.read_csv(file)
    predictions = model.predict(input_data).tolist()
    output_dict = {str(i): round(pred, 2) for i, pred in enumerate(predictions)}
    return jsonify(output_dict)

if __name__ == '__main__':
    superkart_api.run(host='0.0.0.0', port=7860, debug=True)
