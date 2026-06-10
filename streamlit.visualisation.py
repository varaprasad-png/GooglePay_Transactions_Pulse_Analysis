import streamlit as st
import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
import plotly.express as px
import requests
import warnings
warnings.filterwarnings("ignore")
st.set_page_config(
    page_title="Phone pay Pulse",
    page_icon="📈",
    layout='wide'
)
st.title("Googlegit Pay Pulse Visualisation")
st.write("welcome To Dashboard Visualisation")
transactions = pd.read_csv("df_agg_transactions.csv")
insurance = pd.read_csv("df_agg_insurance.csv")
users = pd.read_csv("df_agg_users.csv")
tab1,tab2,tab3 = st.tabs(['Transactions','Insurance','Users'])
with tab1:

    st.sidebar.header(' Transaction Filters')
    selected_state = st.sidebar.multiselect(
        'select State',
        transactions['State'].unique().tolist(),
        default=transactions['State'].unique().tolist()
    )
    selected_year = st.sidebar.multiselect(
        'select Year',
        transactions['year'].unique().tolist(),
        default=transactions['year'].unique().tolist()
    )
    #fitered Transactions
    filtered_transactions = transactions[
        (transactions['State'].isin(selected_state)) &
        (transactions['year'].isin(selected_year))
    ]

    #Key Performance indicators--KPI
    Total_Amount = filtered_transactions['transaction_amount'].sum()
    Total_Count = filtered_transactions['transaction_count'].count()
    col1,col2 = st.columns(2)
    col1.metric("Total Amount", f"${Total_Amount:,}")
    col2.metric("Total Transactions", f"{Total_Count:,}")
    st.divider()

#================================
#Transaction Analysis
    st.subheader("Transaction Analysis By State")
    state_transactions = filtered_transactions.groupby('State')['transaction_amount'].sum().reset_index()
    st.write(state_transactions)
    # Draw a plot to visualise state wise Transactions
    fig1 = px.bar(
        state_transactions,
        x="State",
        y="transaction_amount",
        title="State Wise Transactions",
        text_auto=True
    )
    st.plotly_chart(fig1,use_container_width=True)

    #draw a pie chart
    st.subheader("Transaction Type Analysis")
    transaction_type = filtered_transactions.groupby('transaction_type')['transaction_amount'].sum().reset_index()
    fig2 = px.pie(
        transaction_type,
        names='transaction_type',
        values='transaction_amount',
        title="transaction type Wise analysis",
    )
    st.plotly_chart(fig2,use_container_width=True)
    #draw a line chart year wise transaction wise
    years_transactions = filtered_transactions.groupby('year')['transaction_amount'].sum().reset_index()
    fig3 = px.line(
        years_transactions,
        x='year',
        y='transaction_amount',
        title="year Wise analysis"

    )
    st.plotly_chart(fig3,use_container_width=True)
    #draw a map
    #import the raw data json file
    transactions['State'] = transactions['State'].str.replace("-"," ").str.strip()
    url = "https://raw.githubusercontent.com/geohacker/india/master/state/india_telengana.geojson"
    response = requests.get(url)
    india_states = response.json()
    geo_states = []
    for features in india_states['features']:
      geo_states.append(features['properties']['NAME_1'])
    print(geo_states)
    state_mapping = {
        'andaman & nicobar islands': 'Andaman and Nicobar',
        'andaman and nicobar islands': 'Andaman and Nicobar',
        'andhra pradesh': 'Andhra Pradesh',
        'arunachal pradesh': 'Arunachal Pradesh',
        'assam': 'Assam',
        'bihar': 'Bihar',
        'chandigarh': 'Chandigarh',
        'chhattisgarh': 'Chhattisgarh',
        'dadra & nagar haveli & daman & diu': 'Dadra and Nagar Haveli and Daman and Diu',
        'dadra and nagar haveli and daman and diu': 'Dadra and Nagar Haveli and Daman and Diu',
        'delhi': 'Delhi',
        'goa': 'Goa',
        'gujarat': 'Gujarat',
        'haryana': 'Haryana',
        'himachal pradesh': 'Himachal Pradesh',
        'jammu & kashmir': 'Jammu and Kashmir',
        'jammu and kashmir': 'Jammu and Kashmir',
        'jharkhand': 'Jharkhand',
        'karnataka': 'Karnataka',
        'kerala': 'Kerala',
        'ladakh': 'Ladakh',
        'lakshadweep': 'Lakshadweep',
        'madhya pradesh': 'Madhya Pradesh',
        'maharashtra': 'Maharashtra',
        'manipur': 'Manipur',
        'meghalaya': 'Meghalaya',
        'mizoram': 'Mizoram',
        'nagaland': 'Nagaland',
        'odisha': 'Odisha',
        'orissa': 'Odisha',
        'puducherry': 'Puducherry',
        'punjab': 'Punjab',
        'rajasthan': 'Rajasthan',
        'sikkim': 'Sikkim',
        'tamil nadu': 'Tamil Nadu',
        'telangana': 'Telangana',
        'tripura': 'Tripura',
        'uttar pradesh': 'Uttar Pradesh',
        'uttarakhand': 'Uttarakhand',
        'uttaranchal': 'Uttarakhand',
        'west bengal': 'West Bengal'
    }
    import plotly.express as px
    transactions['State'] = transactions['State'].map(state_mapping)
    fig1 = px.choropleth(
        transactions,
        geojson=india_states,
        featureidkey='properties.NAME_1',
        locations='State',
        color='transaction_amount',
        hover_name='State',
        color_continuous_scale='Reds',
        title='India State wise Transaction'
    )
    fig1.update_geos(
        fitbounds='locations',
        visible=False
    )
    st.plotly_chart(fig1, use_container_width=True)
with tab2:
    st.sidebar.header("Insurance Filters")
    selected_state = st.sidebar.multiselect(
        "select state",
        insurance['State'].unique().tolist(),
        default=insurance['State'].unique().tolist()
    )
    selected_year = st.sidebar.multiselect(
        "select Year",
        insurance['year'].unique().tolist(),
        default=insurance['year'].unique().tolist()
    )
    filtered_insurance = insurance[
        (insurance['State'].isin(selected_state)) &
        (insurance['year'].isin(selected_year))

    ]
    # Key Performance indicator
    col1,col2 = st.columns(2)
    col1.metric("Insurance Count", f"{int(insurance['insurance_count'].sum()):,}")
    col2.metric("Insurance Amount", f"₹ {insurance['insurance_amount'].sum():,.0f}")
    transactions_year = filtered_insurance.groupby('year')['insurance_amount'].sum().reset_index()
    #Transation Trends --> Line Chart
    fig1 = px.line(
        transactions_year,
        x='year',
        y='insurance_amount',
        title='Insurance Amount by Year'
    )
    st.plotly_chart(fig1,use_container_width=True)
#draw a bar plot --> State Wise Transactions
    state_transactions = filtered_insurance.groupby('State')['insurance_amount'].sum().reset_index()
    fig2 = px.bar(
        state_transactions,
        x='State',
        y='insurance_amount',
        title='Insurance Amount by State'
    )
    st.plotly_chart(fig2,use_container_width=True)
    transaction_type = filtered_insurance.groupby('insurance_name')['insurance_amount'].sum().reset_index()
    #draw a pie chart --> show the transactions Type
    insurance['insurance_name'] = insurance['insurance_name'].str.strip()
    fig3 = px.pie(
        transaction_type,
        names='insurance_name',
        values='insurance_amount',
        title='Insurance Amount by Type'
    )
    st.plotly_chart(fig3,use_container_width=True)
    #draw a map
    url = "https://raw.githubusercontent.com/geohacker/india/master/state/india_telengana.geojson"
    response = requests.get(url)
    india_states = response.json()
    geo_states = []
    for features in india_states['features']:
        geo_states.append(features["properties"]["NAME_1"])
        print(geo_states)

    state_mapping = {
        'andaman & nicobar islands': 'Andaman and Nicobar',
        'andaman and nicobar islands': 'Andaman and Nicobar',
        'andhra pradesh': 'Andhra Pradesh',
        'arunachal pradesh': 'Arunachal Pradesh',
        'assam': 'Assam',
        'bihar': 'Bihar',
        'chandigarh': 'Chandigarh',
        'chhattisgarh': 'Chhattisgarh',
        'dadra & nagar haveli & daman & diu': 'Dadra and Nagar Haveli and Daman and Diu',
        'dadra and nagar haveli and daman and diu': 'Dadra and Nagar Haveli and Daman and Diu',
        'delhi': 'Delhi',
        'goa': 'Goa',
        'gujarat': 'Gujarat',
        'haryana': 'Haryana',
        'himachal pradesh': 'Himachal Pradesh',
        'jammu & kashmir': 'Jammu and Kashmir',
        'jammu and kashmir': 'Jammu and Kashmir',
        'jharkhand': 'Jharkhand',
        'karnataka': 'Karnataka',
        'kerala': 'Kerala',
        'ladakh': 'Ladakh',
        'lakshadweep': 'Lakshadweep',
        'madhya pradesh': 'Madhya Pradesh',
        'maharashtra': 'Maharashtra',
        'manipur': 'Manipur',
        'meghalaya': 'Meghalaya',
        'mizoram': 'Mizoram',
        'nagaland': 'Nagaland',
        'odisha': 'Odisha',
        'orissa': 'Odisha',
        'puducherry': 'Puducherry',
        'punjab': 'Punjab',
        'rajasthan': 'Rajasthan',
        'sikkim': 'Sikkim',
        'tamil nadu': 'Tamil Nadu',
        'telangana': 'Telangana',
        'tripura': 'Tripura',
        'uttar pradesh': 'Uttar Pradesh',
        'uttarakhand': 'Uttarakhand',
        'uttaranchal': 'Uttarakhand',
        'west bengal': 'West Bengal'
    }
    insurance['State'] = insurance['State'].map(state_mapping)
    fig = px.choropleth(
        insurance,
        geojson=india_states,
        featureidkey='properties.NAME_1',
        locations='State',
        color='insurance_amount',
        hover_name='State',
        color_continuous_scale='Reds',
        title='India State wise Transaction'
    )
    fig1.update_geos(
        fitbounds='locations',
        visible=False
    )
    st.plotly_chart(fig,use_container_width=True)

    with tab3:
        st.sidebar.header("User Filters")

        selected_state = st.sidebar.multiselect(
            "Select State",
            users['user_state'].unique().tolist(),
            default=users['user_state'].unique().tolist()
        )

        selected_year = st.sidebar.multiselect(
            "Select Year",
            users['year_user'].unique().tolist(),
            default=users['year_user'].unique().tolist()
        )

        filtered_users = users[
            (users['user_state'].isin(selected_state)) &
            (users['year_user'].isin(selected_year))
            ]

        # KPI Cards
        col1, col2 = st.columns(2)

        col1.metric(
            "Registered Users",
            f"{int(filtered_users['reg_user'].sum()):,}"
        )

        col2.metric(
            "App Opens",
            f"{int(filtered_users['app_open'].sum()):,}"
        )

        st.divider()

        # Line Chart
        users_year = filtered_users.groupby(
            'year_user'
        )['reg_user'].sum().reset_index()

        fig1 = px.line(
            users_year,
            x='year_user',
            y='reg_user',
            title='Registered Users By Year',
            markers=True
        )

        st.plotly_chart(fig1, use_container_width=True)

        # Bar Chart
        state_users = filtered_users.groupby(
            'user_state'
        )['reg_user'].sum().reset_index()

        fig2 = px.bar(
            state_users,
            x='user_state',
            y='reg_user',
            title='Registered Users By State'
        )

        st.plotly_chart(fig2, use_container_width=True)

        # Pie Chart
        state_appopens = filtered_users.groupby(
            'user_state'
        )['app_open'].sum().reset_index()

        fig3 = px.pie(
            state_appopens,
            names='user_state',
            values='app_open',
            title='App Opens Distribution'
        )

        st.plotly_chart(fig3, use_container_width=True)

        # Map
        users['user_state'] = users['user_state'].map(state_mapping)

        fig4 = px.choropleth(
            users,
            geojson=india_states,
            featureidkey='properties.NAME_1',
            locations='user_state',
            color='reg_user',
            hover_name='user_state',
            color_continuous_scale='Blues',
            title='State Wise Registered Users'
        )

        fig4.update_geos(
            fitbounds='locations',
            visible=False
        )

        st.plotly_chart(fig4, use_container_width=True)