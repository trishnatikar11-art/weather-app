import requests
import streamlit as st
API_KEY="7db291445dcb96c347bdb940b032f106"

st.set_page_config(
    page_title="Weather App",
    page_icon="🌧️"
)
st.title("Weather App")
st.write("enter your city name and click the button to get the weather")
city=st.text_input("enter the city name")
API_URL=f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
if st.button("Fetch Weather Data"):
    response = requests.get(API_URL)
    if response.status_code == 200:
        st.success("Data Fetched successfully")
        data = response.json()
        name=data["name"]
        country=data["sys"]["country"]
        st.subheader(f"Weather data for {name},{country}")
        # Fetch data in variable
        temperature = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        weather = data["weather"][0]["main"]
        wind_speed = data["wind"]["speed"]
        col1,col2,col3,col4=st.columns(4)


        col1.metric("Temperature",f"🌡️{temperature}°C.")
        col2.metric("Humidity",f"💧{humidity}%")
    
        col3.metric("weather",f"🌤️{weather}")
        col4.metric("Wind Speed",f"🍃 {wind_speed}m/s")
    
    else:
        st.error("Invalid City Name")