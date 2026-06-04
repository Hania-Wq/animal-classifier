import streamlit as st
import joblib
import pandas as pd

model = joblib.load('animal_model.pkl')

class_names = {1: 'Mammal', 2: 'Bird', 3: 'Reptile', 4: 'Fish', 5: 'Amphibian', 6: 'Bug', 7: 'Invertebrate'}

st.title('Animal Classifier')
st.write('Answer the questions below to identify the animal type.')

hair = st.selectbox('Does it have hair?', ['No', 'Yes'])
feathers = st.selectbox('Does it have feathers?', ['No', 'Yes'])
eggs = st.selectbox('Does it lay eggs?', ['No', 'Yes'])
milk = st.selectbox('Does it produce milk?', ['No', 'Yes'])
airborne = st.selectbox('Can it fly?', ['No', 'Yes'])
aquatic = st.selectbox('Is it aquatic?', ['No', 'Yes'])
predator = st.selectbox('Is it a predator?', ['No', 'Yes'])
toothed = st.selectbox('Does it have teeth?', ['No', 'Yes'])
backbone = st.selectbox('Does it have a backbone?', ['No', 'Yes'])
breathes = st.selectbox('Does it breathe air?', ['No', 'Yes'])
venomous = st.selectbox('Is it venomous?', ['No', 'Yes'])
fins = st.selectbox('Does it have fins?', ['No', 'Yes'])
legs = st.number_input('How many legs does it have?', min_value=0, max_value=8, step=1)
tail = st.selectbox('Does it have a tail?', ['No', 'Yes'])
domestic = st.selectbox('Is it a domestic animal?', ['No', 'Yes'])
catsize = st.selectbox('Is it cat-sized or bigger?', ['No', 'Yes'])

def yes_no(val):
    return 1 if val == 'Yes' else 0

if st.button('Predict'):
    features = pd.DataFrame([[
        yes_no(hair), yes_no(feathers), yes_no(eggs), yes_no(milk),
        yes_no(airborne), yes_no(aquatic), yes_no(predator), yes_no(toothed),
        yes_no(backbone), yes_no(breathes), yes_no(venomous), yes_no(fins),
        legs, yes_no(tail), yes_no(domestic), yes_no(catsize)
    ]], columns=['hair','feathers','eggs','milk','airborne','aquatic','predator',
                 'toothed','backbone','breathes','venomous','fins','legs','tail','domestic','catsize'])

    prediction = model.predict(features)[0]
    st.success(f'This animal is a: {class_names[prediction]}')