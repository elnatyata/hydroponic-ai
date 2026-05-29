import streamlit as st
import requests
import random
import pandas as pd

# -------------------------
# PAGE SETUP
# -------------------------
st.set_page_config(page_title="Hydroponic AI Assistant", layout="centered")

st.title("🌱 Hydroponic AI Assistant")
st.write("AI-powered smart hydroponic monitoring system")

# -------------------------
# SESSION MEMORY
# -------------------------
if "history" not in st.session_state:
    st.session_state.history = []

# -------------------------
# LIVE SENSOR SIMULATION
# -------------------------
temperature = random.randint(24, 36)
humidity = random.randint(40, 80)
ph = round(random.uniform(4.5, 7.5), 2)
ec = round(random.uniform(1.0, 3.5), 2)

st.subheader("📡 Live Sensor Data (Simulated)")
st.write(f"🌡 Temperature: {temperature} °C")
st.write(f"💧 Humidity: {humidity} %")
st.write(f"⚗️ pH Level: {ph}")
st.write(f"🧪 EC Level: {ec}")

# -------------------------
# ANALYZE BUTTON
# -------------------------
if st.button("Analyze Farm"):

    with st.spinner("AI is analyzing your farm... 🤖"):

        prompt = f"""
You are a professional hydroponic farming AI assistant.

Analyze these conditions:

- Temperature: {temperature}°C (ideal 20–28)
- Humidity: {humidity}% (ideal 50–70)
- pH: {ph} (ideal 5.5–6.5)
- EC: {ec} (ideal 1.5–2.5)

Give:
1. Problem diagnosis
2. Risk level (Low / Medium / High)
3. Practical correction steps
"""

        try:
            response = requests.post(
                "http://localhost:11434/api/generate",
                json={
                    "model": "llama3",
                    "prompt": prompt,
                    "stream": False
                }
            )

            data = response.json()
            result = data.get("response", "No response from AI")

            st.subheader("🌿 AI Farm Analysis")
            st.success(result)

            # -------------------------
            # SAVE HISTORY
            # -------------------------
            st.session_state.history.append({
                "temp": temperature,
                "humidity": humidity,
                "ph": ph,
                "ec": ec
            })

            # -------------------------
            # AUTOMATION RULES
            # -------------------------
            st.subheader("🤖 Automation Suggestions")

            if temperature > 30:
                st.warning("Turn ON cooling system 🌬️")

            if ph < 5.5:
                st.warning("Add pH increaser ⚗️")

            if ec > 3:
                st.warning("Reduce nutrient concentration 🧪")

        except Exception as e:
            st.error(f"AI Error: {e}")

# -------------------------
# HISTORY + TABLE + CHARTS (FIXED)
# -------------------------
st.subheader("📜 Farm History")

if len(st.session_state.history) > 0:

    df = pd.DataFrame(st.session_state.history)

    st.dataframe(df)

    if len(df) > 1:
        st.subheader("📊 Farm Trends")
        st.line_chart(df[["temp", "ec", "ph"]])
    else:
        st.info("Click 'Analyze Farm' multiple times to generate trends.")

else:
    st.warning("No history yet. Click 'Analyze Farm' first.")