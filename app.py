import streamlit as st
import requests

st.set_page_config(page_title="IP Address Lookup", layout="centered")

st.title("🌐 IP Address Lookup Tool")
st.write("Enter an IP address to get information about its location and network.")

ip = st.text_input("Enter IP Address (e.g. 8.8.8.8)")

if ip:
    try:
        response = requests.get(f"http://ip-api.com/json/{ip}")
        data = response.json()

        if data["status"] == "success":
            st.success("IP Found!")
            col1, col2 = st.columns(2)
            col1.metric("Country", data["country"])
            col2.metric("Region", data["regionName"])
            col1.metric("City", data["city"])
            col2.metric("ISP", data["isp"])
            col1.metric("Latitude", data["lat"])
            col2.metric("Longitude", data["lon"])
            col1.metric("Timezone", data["timezone"])
            col2.metric("ZIP Code", data["zip"])

            st.markdown("### 🗺️ Map Location")
            st.map({"lat": [data["lat"]], "lon": [data["lon"]]})
        else:
            st.error("Invalid IP address. Please try again.")
    except:
        st.error("Something went wrong. Check your internet connection.")