import os
import pickle as pk
import streamlit as st
import pandas as pd
import numpy as np


# --------------------------- LOAD MODEL ---------------------------
try:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    MODEL_PATH = os.path.join(BASE_DIR, "model.pkl")

    with open(MODEL_PATH, "rb") as file:
        model = pk.load(file)

except Exception as e:
    st.error("❌ ERROR: model.pkl not found or failed to load.")
    st.error(f"Details: {e}")
    st.stop()

# --------------------------- HEADER (LOGO + BIG TITLE) ---------------------------
# Fixed header: logo left, gradient text right, subtitle separate to avoid code-box rendering.
header_html = """
<div style="display:flex; align-items:center; gap:26px; margin:25px 0 5px 0; flex-wrap:wrap;">

  <!-- SVG CAR LOGO -->
  <div style="width:130px; flex:0 0 130px; display:flex; align-items:center;">
    <svg viewBox="0 0 120 36" xmlns="http://www.w3.org/2000/svg" style="width:100%; height:auto; display:block;">
      <g transform="translate(10,2)">
        <rect x="0" y="12" width="60" height="12" rx="5" fill="#00e6ff"/>
        <rect x="10" y="4" width="36" height="14" rx="5" fill="#0099ff"/>
        <circle cx="18" cy="28" r="7" fill="#06283d"/>
        <circle cx="46" cy="28" r="7" fill="#06283d"/>
        <animateTransform attributeName="transform" type="translate"
                          values="10,2;14,0;10,2"
                          dur="1.8s" repeatCount="indefinite"/>
      </g>
    </svg>
  </div>

  <!-- MAIN TITLE (BIG GRADIENT TEXT) -->
  <div style="display:flex; flex-direction:column; justify-content:center;">
    <h1 style="
        margin:0; padding:0;
        font-family:Poppins, Inter, sans-serif;
        font-weight:900;
        font-size:64px;
        background: linear-gradient(90deg,#00e6ff 0%,#7c3aed 100%);
        -webkit-background-clip: text;
        color: transparent;
    ">
      Car Price Prediction
    </h1>
  </div>

</div>
"""

# render header
st.markdown(header_html, unsafe_allow_html=True)

# Subtitle (separate — avoids rendering as CODE BLOCK)
st.markdown(
    """
    <div style="color:#cfcfcf; font-size:19px; margin-top:4px; margin-bottom:20px;">
        Enter your car details to estimate the selling price
    </div>
    """,
    unsafe_allow_html=True
)


# --------------------------- ENCODING HELPERS ---------------------------
brand_map = {
    'Maruti':1,'Skoda':2,'Honda':3,'Hyundai':4,'Toyota':5,'Ford':6,'Renault':7,
    'Mahindra':8,'Tata':9,'Chevrolet':10,'Datsun':11,'Jeep':12,'Mercedes-Benz':13,
    'Mitsubishi':14,'Audi':15,'Volkswagen':16,'BMW':17,'Nissan':18,'Lexus':19,
    'Jaguar':20,'Land':21,'MG':22,'Volvo':23,'Daewoo':24,'Kia':25,'Fiat':26,
    'Force':27,'Ambassador':28,'Ashok':29,'Isuzu':30,'Opel':31
}

owner_map = {
    'First Owner':1,'Second Owner':2,'Third Owner':3,
    'Fourth & Above Owner':4,'Test Drive Car':5
}

fuel_map = {'Diesel':1,'Petrol':2,'LPG':3,'CNG':4}
seller_map = {'Individual':1,'Dealer':2,'Trustmark Dealer':3}
transmission_map = {'Manual':1,'Automatic':2}


def encode(mapping, value):
    return mapping.get(value, 0)


def get_brand(x):
    try:
        return str(x).split(" ")[0].strip()
    except:
        return str(x)


# --------------------------- LOAD CSV ---------------------------
try:
    CSV_PATH = os.path.join(BASE_DIR, "cardetails.csv")
    cars_data = pd.read_csv(CSV_PATH)
except Exception as e:
    st.error("❌ ERROR: cardetails.csv missing or failed to load.")
    st.error(f"Details: {e}")
    st.stop()


cars_data["name"] = cars_data["name"].apply(get_brand)


# --------------------------- INPUT FORM ---------------------------
left, right = st.columns([2, 1])

with left:

    brand = st.selectbox("Car Brand", sorted(cars_data["name"].unique()))
    year = st.number_input("Manufacturing Year", 1990, 2025, 2018)
    km_driven = st.number_input("Kilometers Driven", 0, 2000000, 50000)

    fuel = st.selectbox("Fuel Type", cars_data["fuel"].unique())
    seller_type = st.selectbox("Seller Type", cars_data["seller_type"].unique())
    transmission = st.selectbox("Transmission", cars_data["transmission"].unique())
    owner = st.selectbox("Owner Type", cars_data["owner"].unique())

    st.markdown("---")
    st.write("### Numeric Inputs")

    col1, col2, col3 = st.columns(3)

    with col1:
        mileage = st.number_input("Mileage (kmpl)", 0.0, 100.0, 18.0)
        engine = st.number_input("Engine CC", 50, 8000, 1200)

    with col2:
        max_power = st.number_input("Max Power (bhp)", 0.0, 2000.0, 80.0)
        seats = st.number_input("Seats", 1, 10, 5)

    with col3:
        mileage_slider = st.slider("Mileage slider", 0.0, 100.0, float(mileage))
        engine_slider = st.slider("Engine slider", 50, 8000, int(engine))
        power_slider = st.slider("Power slider", 0.0, 2000.0, float(max_power))

    mileage = mileage_slider
    engine = engine_slider
    max_power = power_slider

    st.markdown("---")

    predict_btn = st.button("Predict Price")
    add_hist_btn = st.button("Save Input to History")


# --------------------------- PREVIEW + PREDICT ---------------------------
with right:

    encoded_row = pd.DataFrame([[

        encode(brand_map, brand),
        int(year),
        int(km_driven),
        encode(fuel_map, fuel),
        encode(seller_map, seller_type),
        encode(transmission_map, transmission),
        encode(owner_map, owner),
        float(mileage),
        int(engine),
        float(max_power),
        int(seats)

    ]], columns=[
        "name","year","km_driven","fuel","seller_type",
        "transmission","owner","mileage","engine","max_power","seats"
    ])

    st.write("### Model Input Preview")
    st.dataframe(encoded_row, height=230)

    if "history" not in st.session_state:
        st.session_state.history = pd.DataFrame(columns=list(encoded_row.columns) + ["predicted_price"])

    if predict_btn:

        if hasattr(model, "feature_names_in_"):
            encoded_row = encoded_row.reindex(model.feature_names_in_, axis=1, fill_value=0)

        price = model.predict(encoded_row)[0]

        st.markdown(
            f"""
            <div style="
                padding: 16px;
                background: linear-gradient(180deg, #00bcd4, #008cba);
                border-radius: 12px;
                color: white;
                text-align: center;
            ">
                <h3 style="margin: 0;">Predicted Car Selling Price</h3>
                <h2 style="margin: 5px 0;">₹ {price:,.2f}</h2>
            </div>
            """,
            unsafe_allow_html=True
        )

        row = encoded_row.copy()
        row["predicted_price"] = price
        st.session_state.history = pd.concat([st.session_state.history, row], ignore_index=True)

    if add_hist_btn:
        row = encoded_row.copy()
        row["predicted_price"] = np.nan
        st.session_state.history = pd.concat([st.session_state.history, row], ignore_index=True)
        st.success("Saved input to history!")

    st.markdown("### Prediction History")
    st.dataframe(st.session_state.history, height=230)

    if not st.session_state.history.empty:
        st.download_button(
            "Download CSV",
            st.session_state.history.to_csv(index=False).encode("utf-8"),
            "history.csv"
        )


st.markdown("---")
st.write("Use number inputs for accuracy. Sliders are optional for quick adjustments.")
