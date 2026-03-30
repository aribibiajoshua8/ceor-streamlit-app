import streamlit as st
import numpy as np
import joblib
#load trained model
model = joblib.load('rf_model.pkl')

st.set_page_config(page_title='CEOR RF Prediction', layout='centered')

st.title('CEOR - Recovery Factor Predictor for E-JUST')
st.write('Predict Recovery Factor Using Reservoir, Fluid, and Gel Properties')
#side inputs
st.sidebar.header('Input Parameters')

porosity = st.sidebar.slider('Porosity', 0.1, 0.4, 0.25)
permeability = st.sidebar.slider('Permeability', 50, 300, 150)
temperature = st.sidebar.slider('Temperature', 50, 90, 65)
pressure = st.sidebar.slider('Pressure', 2500, 4000, 3000)

viscosity = st.sidebar.slider('Oil Viscosity', 5, 30, 12)
salinity = st.sidebar.slider('Salinity', 10000, 70000, 20000)
ph = st.sidebar.slider('pH', 5.5, 9.0, 7.0)

polymer = st.sidebar.slider('Polymer', 0.1, 0.5, 0.2)
sulfactant = st.sidebar.slider('Sulfactant', 0.01, 0.15, 0.05)
rate = st.sidebar.slider('Injection Rate', 300, 700, 500)

gel_temp = st.sidebar.slider('Gelation Temp', 55, 80, 65)
gel_strength = st.sidebar.slider('Gel Strength', 80, 200, 120)
gel_time = st.sidebar.slider('Gelation Time', 2, 10, 6)
crosslinkers = st.sidebar.slider('Crosslinker', 0.01, 0.08, 0.03)

#prediction
if st.button('Predict Recovery Factor'):

    input_data = np.array([[porosity, permeability, temperature, pressure, viscosity, salinity, ph, polymer, sulfactant, rate, gel_temp, gel_strength, gel_time, crosslinkers]])
    
    prediction = model.predict(input_data)[0]
    st.success(f'Predicted Recovery Factor: {prediction:.2f} %')

    #interpretation
    if prediction > 40:
        st.info('High Recovery Efficiency')
    elif prediction > 30:
        st.info('Moderate Recovery')
    else:
        st.warning('Low Recovery - optimize parameters')
                    