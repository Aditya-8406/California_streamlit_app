import streamlit as st
import joblib
obj=joblib.load('cal_dat.joblib')
st.title('California Prediction APP' )
model=obj['model']
cols=obj['columns']
In=[]
for i in cols:
    x=st.number_input(f'Enter {i} value :')
    In.append(x)

if st.button('Predict'):
    out=model.predict([In])
    st.success(f'Predicted Value : {out}')
