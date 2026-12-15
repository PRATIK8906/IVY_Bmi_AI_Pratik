
# import google.genai as genai
import streamlit as st
from openai import OpenAI as OpenAI

# GOOGLE_API_KEY = "YOUR_GOOGLE_API_KEY"  # Replace with your actual API key

NVIDIA_API_KEY = st.secrets["NVIDIA_API_KEY"]

# client = genai.Client(api_key=GOOGLE_API_KEY) # Establishes the connection with Gemini AI

client = OpenAI(
    api_key=NVIDIA_API_KEY,
    base_url="https://integrate.api.nvidia.com/v1"
)

st.title("BMI Calculator with AI Nutritionist")

wt = st.number_input("Enter your weight in kilograms: ")
ht = st.number_input("Enter your height in meters: ")

if ht > 0 and wt > 0:

    bmi = wt / (ht ** 2)
    st.write(f"Your BMI is: {bmi:.2f}")

    prompt = f"Act like an expert nutritionist, comment on the BMI with the following data: height as {ht}, weight as {wt}, bmi as {bmi}"

    if st.button('Analyze your bmi with AI'):

        st.write("Analyzing your BMI with AI...")

        response = client.chat.completions.create(
            model="nvidia/nemotron-3-ultra-550b-a55b",
            messages=[
                {"role": "user", "content": prompt}
            ]
        )

        st.write(response.choices[0].message.content)

else:
    st.warning("Please enter a valid weight and height.")
