# import google.genai as genai
import streamlit as st
from openai import OpenAI as OpenAI

# GOOGLE_API_KEY = "AQ.Ab8RN6IhRTc1x1eKsbEgAogFMyZPLZ1mhyR-7VceSSaOxD3Vyw"  # Replace with your actual API key

NVIDIA_API_KEY = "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"  # Replace with your actual API key

# client = genai.Client(api_key=GOOGLE_API_KEY) # Establishes the connection with Gemini AI

client = OpenAI(
    api_key=NVIDIA_API_KEY,
    base_url="https://integrate.api.nvidia.com/v1"
)

st.title("BMI Calculator with AI Nutritionist")

wt = st.number_input("Enter your weight in kilograms: ")
ht = st.number_input("Enter your height in meters: ")

bmi = wt / (ht ** 2)
st.write(f"Your BMI is: {bmi:.2f}")

prompt = f"Act like an expert nutritionist, comment on the BMI with the following data: height as {ht}, weight as {wt}, bmi as {bmi}"

if st.button('Analyze your bmi with AI'):
    st.write("Analyzing your BMI with AI...")
    # response = client.models.generate_content(
    #     model="gemini-3.5-flash",
    #     contents=prompt
    # )
    response = client.chat.completions.create(
        model="nvidia/nemotron-3-ultra-550b-a55b",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )
    st.write(response.choices[0].message.content)