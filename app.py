import streamlit as st
import fastf1
import pandas as pd

fastf1.Cache.enable_cache('cache')

st.title("🏎️ F1 Race Results Dashboard")

season = st.selectbox("Select Season", [2021, 2022, 2023, 2024, 2025])
race_name = st.text_input("Enter Race Name (e.g., Monaco, Silverstone)")

if st.button("Get Race Results"):
    try:
        session = fastf1.get_session(season, race_name, 'Race')
        session.load()

        results = session.results

        table = results[['Position', 'FullName', 'TeamName', 'Points']]
        st.dataframe(table)

    except:
        st.error("Invalid race name or data not available")
