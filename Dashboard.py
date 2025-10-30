from bs4 import BeautifulSoup
import pandas as pd
import plotly.express as px
import requests
import streamlit as st
import warnings

warnings.filterwarnings('ignore')

def number_format(value,prefix=''):
    for unit in ['','mil']:
        if value < 1000:
            return f'{prefix}{value:.2f}{unit}'
        value /= 1000
    return f'{prefix}{value:.2f} millones'


st.title("Dashboard")

url = 'https://ahcamachod.github.io/productos'

response = requests.get(url)
soup = BeautifulSoup(response.content, 'html.parser')
data = pd.read_json(soup.pre.contents[0])

col1,col2 = st.columns(2)

with col1:
    #st.metric('Billing', data['Precio'].sum())
    st.metric('Billing', number_format(data['Precio'].sum()))

with col2:
    #st.metric('Sales Amount', data.shape[0])
    st.metric('Sales Amount', number_format(data.shape[0]))


st.dataframe(data)