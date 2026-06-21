import streamlit as st
import pandas as pd
import joblib
import io
import hashlib

st.set_page_config(
    page_title="VitalPredict",
    page_icon="📊",
    layout="wide"
)

st.markdown("""
<style>
    .stApp {
        background-color: #F6F8FB;
    }

    .block-container {
        padding-top: 2rem;
        padding-left: 3rem;
        padding-right: 3rem;
        padding-bottom: 3rem;
        max-width: 1280px;
    }

    h1, h2, h3 {
        color: #0F172A;
        font-weight: 800;
    }

    [data-testid="stSidebar"] {
        background-color: #0F172A;
    }

    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3,
    [data-testid="stSidebar"] p,
    [data-testid="stSidebar"] label,
    [data-testid="stSidebar"] span {
        color: #F8FAFC !important;
    }

    [data-testid="stSidebar"] .stRadio {
        background-color: rgba(255,255,255,0.06);
        padding: 14px;
        border-radius: 16px;
    }

    [data-testid="stSidebar"] [data-testid="stFileUploader"] {
        background-color: rgba(255,255,255,0.05) !important;
        border: 1px dashed rgba(203,213,225,0.45) !important;
        border-radius: 18px !important;
        padding: 15px !important;
    }

    [data-testid="stSidebar"] [data-testid="stFileUploaderDropzone"] {
        background-color: rgba(255,255,255,0.03) !important;
        border: 1px dashed rgba(203,213,225,0.45) !important;
        border-radius: 16px !important;
    }

    [data-testid="stSidebar"] [data-testid="stFileUploaderDropzone"] button {
        background-color: #BFDBFE !important;
        color: #0F172A !important;
        border: none !important;
        border-radius: 12px !important;
        font-weight: 800 !important;
    }

    [data-testid="stSidebar"] [data-testid="stFileUploaderDropzone"] button * {
        color: #0F172A !important;
        fill: #0F172A !important;
        stroke: #0F172A !important;
    }

    [data-testid="stMetric"] {
        background-color: white;
        padding: 20px;
        border-radius: 18px;
        border: 1px solid #E2E8F0;
        box-shadow: 0 6px 18px rgba(15, 23, 42, 0.06);
    }

    [data-testid="stMetricLabel"] {
        color: #64748B !important;
        font-size: 14px;
        font-weight: 700;
    }

    [data-testid="stMetricValue"] {
        color: #0F172A !important;
        font-size: 30px;
        font-weight: 800;
    }

    .stButton > button {
        background-color: #BFDBFE;
        color: #0F172A !important;
        border: none;
        border-radius: 12px;
        font-weight: 800;
        padding: 0.65rem 1.4rem;
    }

    .stButton > button:hover {
        background-color: #DBEAFE;
        color: #0F172A !important;
    }

    .hero-card {
        background: linear-gradient(135deg, #0F172A 0%, #1E293B 70%, #334155 100%);
        padding: 30px;
        border-radius: 24px;
        margin-bottom: 28px;
        box-shadow: 0 12px 30px rgba(15, 23, 42, 0.18);
    }

    .hero-title {
        color: white;
        font-size: 34px;
        font-weight: 850;
        margin-bottom: 8px;
    }

    .hero-subtitle {
        color: #CBD5E1;
        font-size: 16px;
        line-height: 1.6;
    }

    .section-title {
        font-size: 21px;
        font-weight: 850;
        color: #0F172A;
        margin-top: 26px;
        margin-bottom: 14px;
    }

    .note-blue {
        background-color: #EFF6FF;
        border-left: 5px solid #93C5FD;
        color: #1E3A8A;
        padding: 16px 18px;
        border-radius: 14px;
        margin-bottom: 18px;
    }

    .note-green {
        background-color: #ECFDF5;
        border-left: 5px solid #6EE7B7;
        color: #065F46;
        padding: 16px 18px;
        border-radius: 14px;
        margin-bottom: 18px;
    }

    .note-yellow {
        background-color: #FFFBEB;
        border-left: 5px solid #FCD34D;
        color: #92400E;
        padding: 16px 18px;
        border-radius: 14px;
        margin-bottom: 18px;
    }

    footer, #MainMenu {
        visibility: hidden;
    }
         [data-testid="stTabs"] {
        margin-top: 10px;
    }

    [data-baseweb="tab-list"] {
        gap: 10px;
        background-color: #FFFFFF;
        padding: 8px;
        border-radius: 16px;
        border: 1px solid #E2E8F0;
        width: fit-content;
        box-shadow: 0 6px 18px rgba(15, 23, 42, 0.06);
    }

    [data-baseweb="tab"] {
        background-color: #F8FAFC;
        border: 1px solid #E2E8F0;
        border-radius: 12px;
        padding: 10px 22px;
        color: #0F172A !important;
        font-weight: 800 !important;
    }

    [data-baseweb="tab"] p {
        color: #0F172A !important;
        font-weight: 800 !important;
        font-size: 15px !important;
    }

    [data-baseweb="tab"][aria-selected="true"] {
        background-color: #BFDBFE !important;
        border: 1px solid #93C5FD !important;
        color: #0F172A !important;
    }

    [data-baseweb="tab"][aria-selected="true"] p {
        color: #0F172A !important;
    }

    [data-baseweb="tab-highlight"] {
        display: none !important;
    }
</style>
""", unsafe_allow_html=True)


def hero(title, subtitle):
    st.markdown(
        f"""
        <div class="hero-card">
            <div class="hero-title">{title}</div>
            <div class="hero-subtitle">{subtitle}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


def section(title):
    st.markdown(f"<div class='section-title'>{title}</div>", unsafe_allow_html=True)


def note_blue(text):
    st.markdown(f"<div class='note-blue'>{text}</div>", unsafe_allow_html=True)


def note_green(text):
    st.markdown(f"<div class='note-green'>{text}</div>", unsafe_allow_html=True)


def note_yellow(text):
    st.markdown(f"<div class='note-yellow'>{text}</div>", unsafe_allow_html=True)


@st.cache_resource
def load_model():
    return joblib.load("vitalpredict_xgboost_model.pkl")


model_bundle = load_model()

model = model_bundle["model"]
label_encoders = model_bundle["label_encoders"]
features_revenue = model_bundle["features_revenue"]
mae = model_bundle["mae"]
rmse = model_bundle["rmse"]
r2 = model_bundle["r2"]

st.sidebar.title("Growth Analytics")
st.sidebar.caption("Supplement Division")

page = st.sidebar.radio(
    "Menu Navigasi",
    ["Dashboard", "Predictions", "Reports"]
)

st.sidebar.markdown("---")
st.sidebar.markdown("### Upload Dataset")

uploaded_file = st.sidebar.file_uploader(
    "Upload file CSV penjualan",
    type=["csv"]
)

if uploaded_file is None:
    hero(
        "VitalPredict",
        "Aplikasi forecasting total revenue produk suplemen menggunakan algoritma XGBoost."
    )

    note_blue(
        "Silakan upload file CSV melalui sidebar untuk menjalankan aplikasi.<br><br>"
        "Kolom yang dibutuhkan: <b>Date, Product Name, Category, Units Sold, Price, Revenue, Discount, Units Returned, Location, Platform</b>."
    )

    st.stop()

file_bytes = uploaded_file.getvalue()
dataset_id = hashlib.md5(file_bytes).hexdigest()
dataset_name = uploaded_file.name

st.sidebar.success(f"Dataset aktif: {dataset_name}")
st.sidebar.caption(f"Dataset ID: {dataset_id[:10]}")

if "active_dataset_id" not in st.session_state:
    st.session_state["active_dataset_id"] = dataset_id

elif st.session_state["active_dataset_id"] != dataset_id:
    st.session_state["active_dataset_id"] = dataset_id

    if "latest_total_forecast" in st.session_state:
        del st.session_state["latest_total_forecast"]


def read_csv_flexible(file_source):
    try:
        data = pd.read_csv(file_source)
    except Exception:
        if hasattr(file_source, "seek"):
            file_source.seek(0)
        data = pd.read_csv(file_source, sep=";")

    data.columns = data.columns.str.strip()
    return data


@st.cache_data
def load_data(file_bytes, dataset_id):
    return read_csv_flexible(io.BytesIO(file_bytes))


def preprocess_dataset(data):
    df_raw = data.copy()
    df_raw.columns = df_raw.columns.str.strip()

    required_columns = [
        "Date",
        "Product Name",
        "Category",
        "Units Sold",
        "Price",
        "Revenue",
        "Discount",
        "Units Returned",
        "Location",
        "Platform"
    ]

    missing_columns = [col for col in required_columns if col not in df_raw.columns]

    if missing_columns:
        st.error(
            "Dataset tidak dapat diproses karena kolom berikut belum tersedia: "
            + ", ".join(missing_columns)
        )
        st.stop()

    initial_rows = len(df_raw)
    duplicate_count = df_raw.duplicated().sum()
    revenue_negative = (df_raw["Revenue"] < 0).sum()
    price_negative = (df_raw["Price"] < 0).sum()
    units_sold_negative = (df_raw["Units Sold"] < 0).sum()

    df_raw["Date"] = pd.to_datetime(df_raw["Date"])

    df_raw = df_raw.sort_values("Date")

    df_business = df_raw.copy()
    df_model = df_raw.copy()

    df_model["Year"] = df_model["Date"].dt.year
    df_model["Month"] = df_model["Date"].dt.month
    df_model["Week"] = df_model["Date"].dt.isocalendar().week.astype(int)
    df_model["Quarter"] = df_model["Date"].dt.quarter
    df_model["DayOfWeek"] = df_model["Date"].dt.dayofweek

    df_model["Revenue_Lag_1"] = df_model["Revenue"].shift(1)
    df_model["Revenue_Lag_4"] = df_model["Revenue"].shift(4)
    df_model["Revenue_MA4"] = df_model["Revenue"].rolling(4).mean()
    df_model["Revenue_MA8"] = df_model["Revenue"].rolling(8).mean()

    df_model = df_model.dropna()

    if len(df_model) == 0:
        st.error("Dataset tidak cukup untuk membentuk fitur historis revenue.")
        st.stop()

    categorical_cols = ["Product Name", "Category", "Location", "Platform"]

    for col in categorical_cols:
        allowed_values = set(label_encoders[col].classes_)
        uploaded_values = set(df_model[col].unique())
        unknown_values = uploaded_values - allowed_values

        if unknown_values:
            st.error(
                f"Terdapat nilai baru pada kolom {col} yang belum dikenali model: "
                + ", ".join(list(unknown_values))
            )
            st.info("Jika ingin memakai kategori baru, model perlu dilatih ulang.")
            st.stop()

        df_model[col] = label_encoders[col].transform(df_model[col])

    preprocessing_info = {
        "Jumlah Data Awal": initial_rows,
        "Jumlah Data Model Setelah Dropna": len(df_model),
        "Jumlah Data Duplikat Dicek": duplicate_count,
        "Revenue Negatif Dicek": revenue_negative,
        "Price Negatif Dicek": price_negative,
        "Units Sold Negatif Dicek": units_sold_negative,
        "Tanggal Awal": df_model["Date"].min(),
        "Tanggal Terakhir": df_model["Date"].max(),
        "Revenue_Lag_1": df_model["Revenue"].iloc[-1],
        "Revenue_Lag_4": df_model["Revenue"].iloc[-4],
        "Revenue_MA4": df_model["Revenue"].tail(4).mean(),
        "Revenue_MA8": df_model["Revenue"].tail(8).mean()
    }

    return df_business, df_model, preprocessing_info


raw_data = load_data(file_bytes, dataset_id)
df, df_model_ready, preprocessing_info = preprocess_dataset(raw_data)


def decode_forecast_data(forecast_df):
    decoded_df = forecast_df.copy()

    categorical_cols = ["Product Name", "Category", "Location", "Platform"]

    for col in categorical_cols:
        decoded_df[col] = label_encoders[col].inverse_transform(
            decoded_df[col].astype(int)
        )

    return decoded_df


def forecast_total_revenue(df_model, horizon_weeks=1):
    last_date = df_model["Date"].max()

    if horizon_weeks == 1:
        next_week_date = last_date + pd.DateOffset(weeks=1)

        future_week = df_model[df_model["Date"] == last_date].copy()

        future_week["Date"] = next_week_date

        future_week["Year"] = future_week["Date"].dt.year
        future_week["Month"] = future_week["Date"].dt.month
        future_week["Week"] = future_week["Date"].dt.isocalendar().week.astype(int)
        future_week["Quarter"] = future_week["Date"].dt.quarter
        future_week["DayOfWeek"] = future_week["Date"].dt.dayofweek

        future_week["Revenue_Lag_1"] = df_model["Revenue"].iloc[-1]
        future_week["Revenue_Lag_4"] = df_model["Revenue"].iloc[-4]
        future_week["Revenue_MA4"] = df_model["Revenue"].tail(4).mean()
        future_week["Revenue_MA8"] = df_model["Revenue"].tail(8).mean()

        X_future_week = future_week[features_revenue]

        future_week["Predicted_Revenue"] = model.predict(X_future_week)

        total_revenue_next_week = future_week["Predicted_Revenue"].sum()

        return total_revenue_next_week, future_week

    future_dates = pd.date_range(
        start=last_date + pd.DateOffset(weeks=1),
        periods=4,
        freq="W-MON"
    )

    future_month_list = []

    for future_date in future_dates:
        temp = df_model[df_model["Date"] == last_date].copy()

        temp["Date"] = future_date

        temp["Year"] = temp["Date"].dt.year
        temp["Month"] = temp["Date"].dt.month
        temp["Week"] = temp["Date"].dt.isocalendar().week.astype(int)
        temp["Quarter"] = temp["Date"].dt.quarter
        temp["DayOfWeek"] = temp["Date"].dt.dayofweek

        temp["Revenue_Lag_1"] = df_model["Revenue"].iloc[-1]
        temp["Revenue_Lag_4"] = df_model["Revenue"].iloc[-4]
        temp["Revenue_MA4"] = df_model["Revenue"].tail(4).mean()
        temp["Revenue_MA8"] = df_model["Revenue"].tail(8).mean()

        future_month_list.append(temp)

    future_month = pd.concat(future_month_list)

    X_future_month = future_month[features_revenue]

    future_month["Predicted_Revenue"] = model.predict(X_future_month)

    total_revenue_next_month = future_month["Predicted_Revenue"].sum()

    return total_revenue_next_month, future_month


default_week_forecast, _ = forecast_total_revenue(df_model_ready, horizon_weeks=1)
default_month_forecast, _ = forecast_total_revenue(df_model_ready, horizon_weeks=4)

total_revenue = df["Revenue"].sum()
average_revenue = df["Revenue"].mean()
total_data = len(df)
model_data = len(df_model_ready)
latest_date = df_model_ready["Date"].max()
total_units_sold = df["Units Sold"].sum()

top_product = df.groupby("Product Name")["Revenue"].sum().idxmax()
top_category = df.groupby("Category")["Revenue"].sum().idxmax()
top_platform = df.groupby("Platform")["Revenue"].sum().idxmax()
top_location = df.groupby("Location")["Revenue"].sum().idxmax()

debug_info = {
    "Dataset aktif": dataset_name,
    "Jumlah data awal": len(df),
    "Jumlah data model": len(df_model_ready),
    "Tanggal awal": df_model_ready["Date"].min(),
    "Tanggal terakhir": df_model_ready["Date"].max(),
    "Jumlah baris tanggal terakhir": len(df_model_ready[df_model_ready["Date"] == latest_date]),
    "Revenue_Lag_1": df_model_ready["Revenue"].iloc[-1],
    "Revenue_Lag_4": df_model_ready["Revenue"].iloc[-4],
    "Revenue_MA4": df_model_ready["Revenue"].tail(4).mean(),
    "Revenue_MA8": df_model_ready["Revenue"].tail(8).mean(),
    "Prediksi minggu depan": default_week_forecast,
    "Prediksi bulan depan": default_month_forecast
}


if page == "Dashboard":
    hero(
        "VitalPredict Dashboard",
        "Monitoring revenue historis dan forecasting total revenue produk suplemen berbasis XGBoost."
    )

    section("Ringkasan Bisnis")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Revenue Historis", f"{total_revenue:,.2f}")
    col2.metric("Average Revenue", f"{average_revenue:,.2f}")
    col3.metric("Total Units Sold", f"{total_units_sold:,.0f}")
    col4.metric("Jumlah Data", f"{total_data:,}")

    section("Ringkasan Forecasting")

    col1, col2, col3 = st.columns(3)

    col1.metric("Prediksi Minggu Depan", f"{default_week_forecast:,.2f}")
    col2.metric("Prediksi Bulan Depan", f"{default_month_forecast:,.2f}")
    col3.metric("Tanggal Data Terakhir", latest_date.strftime("%d %B %Y"))

    section("Highlight Performa Bisnis")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Top Product", top_product)
    col2.metric("Top Category", top_category)
    col3.metric("Top Platform", top_platform)
    col4.metric("Top Location", top_location)

    section("Tren Total Revenue")

    tab1, tab2 = st.tabs(["Mingguan", "Bulanan"])

    with tab1:
        weekly_revenue = (
            df.groupby("Date")["Revenue"]
            .sum()
            .reset_index()
            .sort_values("Date")
        )

        st.line_chart(weekly_revenue, x="Date", y="Revenue")

    with tab2:
        monthly_revenue = df.copy()
        monthly_revenue["Month_Period"] = monthly_revenue["Date"].dt.to_period("M").astype(str)

        monthly_revenue = (
            monthly_revenue.groupby("Month_Period")["Revenue"]
            .sum()
            .reset_index()
            .sort_values("Month_Period")
        )

        st.line_chart(monthly_revenue, x="Month_Period", y="Revenue")

    section("Analisis Revenue")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("#### Revenue Berdasarkan Platform")

        platform_revenue = (
            df.groupby("Platform")["Revenue"]
            .sum()
            .reset_index()
            .sort_values("Revenue", ascending=False)
        )

        st.bar_chart(platform_revenue, x="Platform", y="Revenue")

    with col2:
        st.markdown("#### Revenue Berdasarkan Category")

        category_revenue = (
            df.groupby("Category")["Revenue"]
            .sum()
            .reset_index()
            .sort_values("Revenue", ascending=False)
        )

        st.bar_chart(category_revenue, x="Category", y="Revenue")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("#### Top 10 Produk Berdasarkan Revenue")

        product_revenue = (
            df.groupby("Product Name")["Revenue"]
            .sum()
            .reset_index()
            .sort_values("Revenue", ascending=False)
            .head(10)
        )

        st.bar_chart(product_revenue, x="Product Name", y="Revenue")

    with col2:
        st.markdown("#### Revenue Berdasarkan Location")

        location_revenue = (
            df.groupby("Location")["Revenue"]
            .sum()
            .reset_index()
            .sort_values("Revenue", ascending=False)
        )

        st.bar_chart(location_revenue, x="Location", y="Revenue")

    section("Insight Bisnis")

    note_green(
        f"Berdasarkan data historis, total revenue produk suplemen mencapai <b>{total_revenue:,.2f}</b>. "
        f"Produk tertinggi adalah <b>{top_product}</b>, kategori tertinggi adalah <b>{top_category}</b>, "
        f"platform tertinggi adalah <b>{top_platform}</b>, dan lokasi tertinggi adalah <b>{top_location}</b>."
    )

    note_yellow(
        "Hasil forecasting digunakan sebagai alat bantu pengambilan keputusan. "
        "Keputusan bisnis tetap perlu mempertimbangkan faktor eksternal seperti tren pasar, promosi, dan perilaku konsumen."
    )

    with st.expander("Cek Debug Colab vs Streamlit"):
        st.write(debug_info)

    with st.expander("Cek Preprocessing"):
        preprocessing_df = pd.DataFrame({
            "Proses": list(preprocessing_info.keys()),
            "Nilai": list(preprocessing_info.values())
        })
        preprocessing_df["Nilai"] = preprocessing_df["Nilai"].astype(str)
        st.table(preprocessing_df)


elif page == "Predictions":
    hero(
        "Forecasting Total Revenue",
        "Pilih jenis prediksi untuk memperoleh estimasi total revenue minggu depan atau bulan depan."
    )

    note_blue(f"Tanggal terakhir pada dataset: <b>{latest_date.strftime('%d %B %Y')}</b>")

    with st.form("forecast_form"):
        section("Pilih Jenis Prediksi")

        forecast_type = st.selectbox(
            "Jenis Prediksi",
            ["Prediksi Minggu Depan", "Prediksi Bulan Depan"]
        )

        submitted = st.form_submit_button("Generate Forecast")

    if submitted:
        if forecast_type == "Prediksi Minggu Depan":
            horizon_weeks = 1
            period_label = "Minggu Depan"
        else:
            horizon_weeks = 4
            period_label = "Bulan Depan"

        total_forecast, forecast_df = forecast_total_revenue(
            df_model_ready,
            horizon_weeks
        )

        st.session_state["latest_total_forecast"] = {
            "Jenis Prediksi": period_label,
            "Tanggal Acuan": latest_date.strftime("%d %B %Y"),
            "Total Predicted Revenue": total_forecast
        }

        section("Hasil Forecasting")

        col1, col2 = st.columns([1, 2])

        col1.metric(f"Prediksi {period_label}", f"{total_forecast:,.2f}")

        with col2:
            note_green(
                f"Prediksi total revenue untuk <b>{period_label}</b> berhasil dibuat "
                "berdasarkan data historis yang telah diproses otomatis."
            )

        result_df = pd.DataFrame({
            "Keterangan": [
                "Jenis Prediksi",
                "Tanggal Terakhir Dataset",
                "Jumlah Minggu Diprediksi",
                "Prediksi Total Revenue"
            ],
            "Nilai": [
                period_label,
                latest_date.strftime("%d %B %Y"),
                horizon_weeks,
                f"{total_forecast:,.2f}"
            ]
        })

        result_df["Nilai"] = result_df["Nilai"].astype(str)

        section("Ringkasan Forecasting")
        st.table(result_df)

        decoded_forecast_df = decode_forecast_data(forecast_df)

        display_cols = [
            "Date",
            "Product Name",
            "Category",
            "Location",
            "Platform",
            "Price",
            "Discount",
            "Predicted_Revenue"
        ]

        section("Detail Prediksi")
        st.dataframe(decoded_forecast_df[display_cols])

        section("Top Predicted Revenue Berdasarkan Produk")

        top_product_forecast = (
            decoded_forecast_df.groupby("Product Name")["Predicted_Revenue"]
            .sum()
            .reset_index()
            .sort_values("Predicted_Revenue", ascending=False)
            .head(10)
        )

        st.bar_chart(top_product_forecast, x="Product Name", y="Predicted_Revenue")


elif page == "Reports":
    hero(
        "Business Reports",
        "Laporan performa revenue, produk, platform, lokasi, forecasting, dan evaluasi model."
    )

    section("Ringkasan Performa Bisnis")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Revenue", f"{total_revenue:,.2f}")
    col2.metric("Average Revenue", f"{average_revenue:,.2f}")
    col3.metric("Total Units Sold", f"{total_units_sold:,.0f}")
    col4.metric("Total Data", f"{total_data:,}")

    section("Ringkasan Forecasting")

    col1, col2 = st.columns(2)

    col1.metric("Prediksi Minggu Depan", f"{default_week_forecast:,.2f}")
    col2.metric("Prediksi Bulan Depan", f"{default_month_forecast:,.2f}")

    if "latest_total_forecast" in st.session_state:
        latest = st.session_state["latest_total_forecast"]

        section("Forecasting Terbaru")

        latest_df = pd.DataFrame({
            "Informasi": [
                "Jenis Prediksi",
                "Tanggal Acuan",
                "Prediksi Total Revenue"
            ],
            "Nilai": [
                latest["Jenis Prediksi"],
                latest["Tanggal Acuan"],
                f"{latest['Total Predicted Revenue']:,.2f}"
            ]
        })

        latest_df["Nilai"] = latest_df["Nilai"].astype(str)
        st.table(latest_df)

    section("Laporan Revenue")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("#### Top 10 Produk Berdasarkan Revenue")

        product_revenue = (
            df.groupby("Product Name")["Revenue"]
            .sum()
            .reset_index()
            .sort_values("Revenue", ascending=False)
            .head(10)
        )

        st.bar_chart(product_revenue, x="Product Name", y="Revenue")

    with col2:
        st.markdown("#### Revenue Berdasarkan Category")

        category_revenue = (
            df.groupby("Category")["Revenue"]
            .sum()
            .reset_index()
            .sort_values("Revenue", ascending=False)
        )

        st.bar_chart(category_revenue, x="Category", y="Revenue")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("#### Revenue Berdasarkan Platform")

        platform_revenue = (
            df.groupby("Platform")["Revenue"]
            .sum()
            .reset_index()
            .sort_values("Revenue", ascending=False)
        )

        st.bar_chart(platform_revenue, x="Platform", y="Revenue")

    with col2:
        st.markdown("#### Revenue Berdasarkan Location")

        location_revenue = (
            df.groupby("Location")["Revenue"]
            .sum()
            .reset_index()
            .sort_values("Revenue", ascending=False)
        )

        st.bar_chart(location_revenue, x="Location", y="Revenue")

    section("Insight dan Rekomendasi")

    note_green(
        f"Produk dengan revenue tertinggi adalah <b>{top_product}</b>. "
        f"Kategori dengan kontribusi terbesar adalah <b>{top_category}</b>. "
        f"Platform utama adalah <b>{top_platform}</b>, dan lokasi dengan revenue terbesar adalah <b>{top_location}</b>."
    )

    note_yellow(
        "Forecasting dapat digunakan untuk mendukung perencanaan penjualan dan pengelolaan stok, "
        "namun keputusan akhir tetap perlu mempertimbangkan kondisi pasar dan strategi promosi."
    )

    with st.expander("Preprocessing Otomatis"):
        preprocessing_df = pd.DataFrame({
            "Proses": list(preprocessing_info.keys()),
            "Nilai": list(preprocessing_info.values())
        })

        preprocessing_df["Nilai"] = preprocessing_df["Nilai"].astype(str)
        st.table(preprocessing_df)

    with st.expander("Evaluasi Model"):
        evaluation_df = pd.DataFrame({
            "Metrik": ["MAE", "RMSE", "R² Score"],
            "Nilai": [mae, rmse, r2],
            "Keterangan": [
                "Rata-rata selisih absolut antara nilai aktual dan prediksi",
                "Kesalahan prediksi yang sensitif terhadap error besar",
                "Kemampuan model dalam menjelaskan variasi revenue"
            ]
        })

        evaluation_df["Nilai"] = evaluation_df["Nilai"].astype(str)
        st.table(evaluation_df)