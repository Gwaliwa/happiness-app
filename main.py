import streamlit as st
import pandas as pd
import plotly.express as px

st.title("In Search For Happiness")
option_x = st.selectbox("Select the data for X- Axis",("GDP", "Happiness", "Generosity") )
option_y = st.selectbox("Select the data for Y- Axis",("GDP", "Happiness", "Generosity"))

#load the data
df = pd.read_csv("happy.csv")

#Match cases for first option one
match option_x:
    case "GDP":
        x_axis = df["gdp"]
    case "Happiness":
        x_axis = df["happiness"]
    case "Generosity":
        x_axis = df["generosity"]

#Match case for option two
match option_y:
    case "GDP":
        y_axis = df["gdp"]
    case "Happiness":
        y_axis = df["happiness"]
    case "Generosity":
        y_axis = df["generosity"]

st.subheader(f"{option_x} and {option_y}")

#ploting the graph
figure = px.scatter(x=x_axis, y=y_axis, labels={"x": option_x, "y": option_y})
st.plotly_chart(figure)