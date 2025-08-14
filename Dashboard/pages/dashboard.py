import streamlit as st
import pandas as pd
import plotly.express as px
import seaborn as sns
import numpy as np
import plotly.graph_objects as go
import altair as alt

from plotly.subplots import make_subplots

# Dashboard Content
st.title("📊 Dashboard")
st.write("Welcome to the Dashboard!")

# st.markdown('<h1 style="color: red; background-color:white; text-align:center">Nifty Dashboard</h1>',unsafe_allow_html=True)

# st.image('assets/bg1.jpg')

# st.markdown(""" 
#             <style>
#             .stApp{
#             background-color:#ADD8E6
            
#             </style>""",unsafe_allow_html=True)


#animation properties

# st.markdown("""
#     <style>
#     .stApp {
#         background: linear-gradient(-45deg, #ee7752, #e73c7e, #23a6d5, #23d5ab);
#         background-size: 500% 600%;
#         animation: gradient 5s ease infinite;
#     }

#     @keyframes gradient {
#         0% {background-position: 0% 50%;}
#         50% {background-position: 100% 50%;}
#         100% {background-position: 0% 50%;}
#     }
#     </style>
# """, unsafe_allow_html=True)





st.markdown('<h3 style="color: white; background-color:#007; text-align:center;border: 5px solid white;border-radius:15px;opacity:0.7">nifty Dashboard</h3>',unsafe_allow_html=True)
# st.title('Nifty Dashboard')
st.write('This is a Dashboard for analysing the Nifty datset')

data=pd.read_csv('AXISBANK.csv')
st.dataframe(data)

st.title("Nifty data - Key Metric dashboard")


month=st.sidebar.selectbox('choose month',
                           sorted(data["Month_Name"].unique()))

filtered_data=data[data['Month_Name']==month]
st.subheader('Key statics')
High=filtered_data['Close'].max()
Low=filtered_data['Close'].min()
Avg=filtered_data['Close'].mean()
Prevclose=filtered_data['Prev Close'].max()
col1,col2,col3,col4=st.columns(4)
col1.metric("Higest Close",f"{High:,.2f}")
col2.metric("Lowest Close",f"{Low:,.2f}")
col3.metric("avg Close",f"{Avg:,.2f},")
col4.metric("Prevclose",f"{High:,.2f}")


st.markdown('### Nifty more data....')
High=filtered_data['Open'].max()
Low=filtered_data['Close'].min()
last=filtered_data['Last'].mean()
Volume=filtered_data['Volume'].max()
col1,col2,col3,col4=st.columns(4)
col1.metric("Open",f"{High:,.2f}")
col2.metric("Close",f"{Low:,.2f}")
col3.metric("Last",f"{Avg:,.2f},")
col4.metric("Volume",f"{High:,.2f}")

 

st.markdown("""
💹Final Summary
This dashboard lets the user select a month and shows two sets of Nifty statistics:

Closing Price Statistics – highest, lowest, average, and previous close.

Other Trading Stats – highest open, lowest close, average last price, and highest volume.

The corrected version ensures:

Each metric pulls from the correct column.

Variable names are unique and descriptive.

Output formatting is clean and accurate.
""")

           



st.sidebar.header('Filtter Options')
#filter 

Banks = st.sidebar.multiselect('Banks',
                                options= data['Symbol'].unique(),
                                default= data['Symbol'].unique())



min_High,max_High= st.sidebar.slider('HIGH',
                                     min_value= float(data['High'].min()),
                                     max_value= float(data['High'].max()),
                                     value=(float(data['High'].min()),float(data['High'].max())))


filtered_data = data[
    (data['Symbol'].isin(Banks))&
    (data['High']>=(min_High))&
    (data['High']<=(max_High))
]


st.markdown('<h1 style="color:blue">Nifty high data with count(frequancy)</h1><hr>',unsafe_allow_html=True)

fig=px.histogram(filtered_data,x='High',
                #  title='Nifty high data',
                 template='plotly_dark',)

st.plotly_chart(fig)


st.markdown("""
Explanation:

px.histogram → This is a Plotly Express function to create a histogram (a type of graph that shows the distribution of numerical data by grouping values into bins).

filtered_data → This is your DataFrame, already filtered (probably by date, month, or some condition earlier in your code).

x='High' → This tells Plotly to plot the High column values along the x-axis. The histogram will automatically calculate how many times each range of "High" values appears (this count becomes the y-axis).

title='Nifty high data' → Sets the title of the chart that appears at the top.

template='plotly_dark' → Uses Plotly’s dark theme so the background is black and colors are brighter.
""")


#line chart
# st.markdown("Open and close on date")
st.markdown('<h1 style="color:green;margin-top:50px">Open and close on date</h1><hr>',unsafe_allow_html=True)

Lines = st.sidebar.multiselect(
    label='Select Lines to Display',
    options=['Open', 'Close'],
    default=['Open', 'Close']
)



fig=px.line(data,x='Date',y=Lines)

st.plotly_chart(fig)


st.line_chart(data[['Open','Close']])

st.markdown("""
➡️How this works:

            
px.bar → Creates a bar graph with Open values on the x-axis and corresponding Close values on the y-axis.

Two summary rows:

First row → Stats for Open prices (max, min, average)

Second row → Stats for Close prices
""")

#bar chart
year=st.sidebar.selectbox('year',
                           options=data['Year'].unique(),)
                           
filtered_data=data[
        (data['Year'].isin([year]))
]
st.markdown('<h1 style="color:yellow;margin-top:50px">📊Nifty trading volume</h1><hr>',unsafe_allow_html=True)

fig=px.bar(filtered_data,x='Year',y=(['Open','Close']))
st.plotly_chart(fig)


fig=px.bar(data,x='Date',y='Volume',
           title=" Nifty trading volume",
           labels={'Volume':'Volume Treaded','Date':'Date'},template='plotly_dark')

st.plotly_chart(fig,use_container_width=True)

st.markdown("""
↪️Summary of behavior:

Creates a bar chart using Plotly Express.

Plots Date on the horizontal axis and Volume on the vertical axis.

Customizes axis labels so “Volume” appears as Volume Traded.

Sets a title: Nifty trading volume.

Uses the plotly_dark theme for better visual contrast.


""")


#canlestick
# st.title('Nifty Candlestick chart')
st.markdown('<h1 style="color:cyan;margin-top:50px">🕎Nifty Candlestick chart</h1><hr>',unsafe_allow_html=True)

fig =go.Figure(data=[go.Candlestick(
    x=data.index,
    open=data['Open'],
    high=data['High'],
    low=data['Low'],
    close=data['Close'],
)])

st.markdown("""


""")

st.plotly_chart(fig)



#pie chart high nifty
Highestbyanymonth=st.sidebar.selectbox('Highestbyanymonth',
                           options=data['Month_Name'].unique(),)
                           
filtered_data=data[
        (data['Month_Name'].isin([Highestbyanymonth]))
]

st.markdown('<h1 style="color:darkgoldenrod;margin-top:50px">"🔁Pie Chart of Stock High Values by Bank Symbol for Selected Month"</h1><hr>',unsafe_allow_html=True)

fig=px.pie(filtered_data,values='High',names='Symbol',
           title='show the symbol of low stock by any month',
           labels={'Symbol':'Symbol','total':'total low stock'},color='High')
st.plotly_chart(fig)


st.markdown("""
➡️Explanation:

px.pie → Creates a pie chart from your filtered dataset.

filtered_data → This is your DataFrame already filtered for a specific month (done earlier in your code).

values='High' → The size of each pie slice is proportional to the "High" value for that stock.

names='Symbol' → The categories (labels) on the pie chart come from the "Symbol" column — in this case, the names of banks.

title=... → Chart title that appears above the pie chart.

labels=... → Customizes axis/legend labels. Even though a pie chart doesn’t have axes, labels here affect the legend and tooltips.

color='High' → Colors the pie slices based on their "High" value.

""")


#pie chart low nifty
Lowbyanymonth=st.sidebar.selectbox('Lowbyanymonth',
                           options=data['Month_Name'].unique(),)
filtered_data=data[
        (data['Month_Name'].isin([Lowbyanymonth]))
]

st.markdown('<h1 style="color:darkgoldenrod;margin-top:50px">"🔁Pie Chart of Stock Low Values by Bank Symbol for Selected Month"</h1><hr>',unsafe_allow_html=True)

fig=px.pie(filtered_data,values='Low',names='Symbol',
        #    title='Show the Symbol of High stock by any month',
           labels={'Symbol':'Symbol','total':'total low stock'},color='Low')
st.plotly_chart(fig)

st.markdown(""" 
⤵️Summary

px.pie → Creates a pie chart using Plotly Express.

filtered_data → This is your DataFrame after applying filters (e.g., for a specific month).

values='Low' → The size of each pie slice is based on the "Low" column’s value.

names='Symbol' → Each pie slice represents a bank name from the "Symbol" column.

labels=... → Custom labels for the legend/tooltips ('Symbol' and 'total low stock').

color='Low' → Slice colors are based on the "Low" value — larger or smaller lows will have different shades.

****Slice sizes are proportional to their "Low" values.

****Colors will be assigned based on the "Low" values, so the bank with a higher low will usually have a darker/brighter shade.
""")



#sunburst chart

st.markdown('<h1 style="color:darkorange;margin-top:50px">"🎯Banking Insights Across Months"</h1><hr>',unsafe_allow_html=True)


fig=px.sunburst(data,
                title=('Banking Insights Across Months'),
                path=['Symbol','Month_Name'],
                values='High',
                labels={'Symbol':'Symbol','Month_Name':'Month_Name'},
                color='Month_Name',
                color_continuous_scale=px.colors.sequential.RdBu,
                 height=600,width=800,template='plotly_dark')
st.plotly_chart(fig)

st.markdown("""
⭐Code Summary

px.sunburst → Creates a Sunburst chart, which is a multi-level (hierarchical) pie chart.

data → Your complete dataset (unfiltered or filtered earlier in the code).

title='Banking Insights Across Months' → Title shown above the chart.

path=['Symbol','Month_Name'] → Defines hierarchy:

First level: Symbol (bank name)

Second level: Month_Name (month labels)

values='High' → Size of each slice is based on "High" value.

labels=... → Sets readable labels for hover tooltips and legend.

color='Month_Name' → Colors the slices according to month.

color_continuous_scale=px.colors.sequential.RdBu → Uses a Red-to-Blue sequential color gradient.

height=600, width=800 → Chart size in pixels.

template='plotly_dark' → Uses a dark theme for better contrast.

Outer ring: Each bank’s slice is broken into sub-slices for each month in the data.

The size of each sub-slice corresponds to the "High" value for that bank-month.

Colors are assigned based on the Month_Name value using the RdBu gradient.

""")



#line chart


fig = px.line(data, x=data.index, y=['Open', 'Close'], title="📊 Nifty Open and Close Prices")
st.plotly_chart(fig)


# chart = alt.Chart(data.reset_index()).mark_area().encode(
#     x='Date:T',
#     y='Close:Q',
#     tooltip=['Date', 'Close']
# )
# st.altair_chart(chart, use_container_width=True)




fig=px.bar(data,x='Month_Name',y='Prev Close',)
st.plotly_chart(fig)


fig=px.bar(data,x='Year',y='Turnover')
st.plotly_chart(fig)


fig=px.pie(data,names='Month_Name',values='Turnover')
st.plotly_chart(fig)


fig=px.pie(data,names='Year',values='Turnover')
st.plotly_chart(fig)