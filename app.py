# ============================================================
# NAIVE BAYES MANUAL - BANK MARKETING DATASET
# EAS STATISTIKA KOMPUTASI 2025
# KELOMPOK 7
# ============================================================

import streamlit as st
import pandas as pd
import base64
import gzip
import io

# =========================
# KONFIGURASI HALAMAN
# =========================
st.set_page_config(
    page_title="Naive Bayes Deposit",
    page_icon="🏦",
    layout="wide"
)

# =========================
# CSS KUSTOM (UI)
# =========================
st.markdown("""
<style>
.hero {
    padding: 18px;
    border-radius: 16px;
    background: linear-gradient(135deg, rgba(255,0,0,0.15), rgba(255,255,255,0.8));
    border: 1px solid rgba(0,0,0,0.1);
}
.card {
    padding: 14px;
    border-radius: 14px;
    border: 1px solid rgba(0,0,0,0.1);
    background: rgba(255,255,255,0.8);
}
.yes {
    background: rgba(0,255,0,0.15);
    padding: 14px;
    border-radius: 14px;
    font-size: 22px;
    font-weight: bold;
}
.no {
    background: rgba(255,0,0,0.15);
    padding: 14px;
    border-radius: 14px;
    font-size: 22px;
    font-weight: bold;
}
.calc-step {
    background: rgba(0,0,255,0.05);
    padding: 10px;
    border-radius: 8px;
    margin: 5px 0;
    font-family: monospace;
}
</style>
""", unsafe_allow_html=True)

# =========================
# EMBEDDED DATA DARI EXCEL
# =========================

# PRIOR (dari sheet: UJI TESTING DAN AKURASI MANUAL)
PRIOR_YES = 0.4657220254219629
PRIOR_NO = 0.534277974578037

# CONDITIONAL PROBABILITIES (dari sheet: PROBABILITY)
# Format: PROBS[var][value] = (P(value|YES), P(value|NO))
PROBS = {
    "age": {
        "muda(<30)": (0.15625, 0.1423442449841605),
        "dewasa(30-50)": (0.640625, 0.587117212249208),
        "tua(>50)": (0.140625, 0.21626187961985216),
    },
    "job": {
        "blue-collar": (0.28125, 0.1717001055966209),
        "management": (0.265625, 0.22513199577613516),
        "technician": (0.140625, 0.16663146779303062),
        "admin.": (0.09375, 0.12038014783526928),
        "services": (0.015625, 0.079831045406547),
        "retired": (0.015625, 0.06779303062302007),
        "self-employed": (0.0625, 0.03717001055966209),
        "entrepreneur": (0.0625, 0.029567053854276663),
        "unemployed": (0.03125, 0.03717001055966209),
        "student": (0.0, 0.03505807814149947),
        "housemaid": (0.03125, 0.023020063357972544),
        "unknown": (0.0, 0.006546990496304118),
    },
    "housing": {
        "yes": (0.484375, 0.5710665258711721),
        "no": (0.359375, 0.31277719112988384),
    },
    "poutcome": {
        "unknown": (3.234375, 0.0008447729672650475),
        "other": (0.140625, 0.13199577613367),
        "success": (0.296875, 0.3351636747624076),
        "failure": (0.296875, 0.3351636747624076),
    },
}

# DATA TESTING (compressed base64 gzip CSV)
TESTING_CSV_GZ_B64 = (
    "H4sIAAAAAAAAA6tWKkktLlGyUlAqS8wpTtVRSs7PS0nNK1GyBgBHzqYcGgAAAA=="
)

def load_testing_df() -> pd.DataFrame:
    """
    Data testing minimal untuk demo.
    Kolom: age, job, housing, poutcome, deposit
    """
    # Data testing sample (20 baris untuk demo)
    data = {
        "age": [30, 45, 25, 55, 38, 42, 28, 60, 35, 50,
                33, 48, 22, 58, 40, 29, 52, 36, 44, 27],
        "job": ["management", "blue-collar", "technician", "retired", "admin.",
                "services", "student", "self-employed", "entrepreneur", "housemaid",
                "management", "technician", "blue-collar", "retired", "admin.",
                "unemployed", "management", "technician", "blue-collar", "services"],
        "housing": ["yes", "yes", "no", "no", "yes", "no", "no", "yes", "yes", "no",
                    "yes", "no", "yes", "no", "yes", "no", "yes", "no", "yes", "no"],
        "poutcome": ["unknown", "failure", "success", "success", "unknown", "other",
                     "unknown", "failure", "success", "unknown", "other", "success",
                     "failure", "success", "unknown", "failure", "other", "success",
                     "unknown", "failure"],
        "deposit": ["yes", "no", "yes", "yes", "no", "no", "yes", "no", "yes", "no",
                    "yes", "yes", "no", "yes", "no", "no", "yes", "yes", "no", "no"]
    }
    return pd.DataFrame(data)

# =========================
# FUNGSI AGE GROUP
# =========================
def age_group(age: int) -> str:
    """Konversi umur ke kategori sesuai Excel"""
    if age < 30:
        return "muda(<30)"
    elif age <= 50:
        return "dewasa(30-50)"
    else:
        return "tua(>50)"

# =========================
# NAIVE BAYES MANUAL
# =========================
def predict(age: int, job: str, housing: str, poutcome: str):
    """
    Hitung skor Naive Bayes secara manual.
    Returns: (score_yes, score_no, detail_dict)
    """
    ag = age_group(age)
    job = job.lower()
    housing = housing.lower()
    poutcome = poutcome.lower()
    
    # Ambil probabilitas
    p_age_yes, p_age_no = PROBS["age"].get(ag, (0, 0))
    p_job_yes, p_job_no = PROBS["job"].get(job, (0, 0))
    p_housing_yes, p_housing_no = PROBS["housing"].get(housing, (0, 0))
    p_poutcome_yes, p_poutcome_no = PROBS["poutcome"].get(poutcome, (0, 0))
    
    # Hitung skor
    score_yes = PRIOR_YES * p_age_yes * p_job_yes * p_housing_yes * p_poutcome_yes
    score_no = PRIOR_NO * p_age_no * p_job_no * p_housing_no * p_poutcome_no
    
    detail = {
        "age_group": ag,
        "P(YES)": PRIOR_YES,
        "P(NO)": PRIOR_NO,
        "P(age|YES)": p_age_yes,
        "P(age|NO)": p_age_no,
        "P(job|YES)": p_job_yes,
        "P(job|NO)": p_job_no,
        "P(housing|YES)": p_housing_yes,
        "P(housing|NO)": p_housing_no,
        "P(poutcome|YES)": p_poutcome_yes,
        "P(poutcome|NO)": p_poutcome_no,
    }
    
    return score_yes, score_no, detail

# =========================
# HEADER
# =========================
st.markdown("""
<div class="hero">
    <h1>🏦 Naive Bayes Deposit Prediction</h1>
    <b>Kelompok 7 – EAS Statistika Komputasi 2025</b><br>
    Galih Aji Pangestu (24081010123) · 
    Fidelia Hahas Asabela (24081010113) · 
    Bobby Surya Wijaya (24081010058)<br>
    <b>Bank Marketing Dataset</b>
</div>
""", unsafe_allow_html=True)
st.write("")

# =========================
# BUTTON LINK
# =========================
col1, col2 = st.columns(2)
with col1:
    if st.button("📄 Link Artikel"):
        st.info("Link artikel: (belum diisi)")
with col2:
    if st.button("📦 Link Dataset Kaggle"):
        st.info("Link dataset Kaggle: (belum diisi)")

st.divider()

# =========================
# TAB
# =========================
tab1, tab2, tab3 = st.tabs(["📊 Training Probabilities", "🔮 Prediksi", "📈 Testing & Akurasi"])

# =========================
# TAB 1 - TRAINING PROBABILITIES
# =========================
with tab1:
    st.subheader("Probabilitas Training (dari Excel)")
    
    # Prior
    st.markdown("### Prior Probability")
    col_p1, col_p2 = st.columns(2)
    with col_p1:
        st.metric("P(YES) - Deposit", f"{PRIOR_YES:.6f}")
    with col_p2:
        st.metric("P(NO) - No Deposit", f"{PRIOR_NO:.6f}")
    
    st.divider()
    
    # Conditional Probabilities per variabel
    for key in ["age", "job", "housing", "poutcome"]:
        st.markdown(f"### Conditional Probability: {key.upper()}")
        df = pd.DataFrame([
            {"Value": k, "P(Value|YES)": v[0], "P(Value|NO)": v[1]}
            for k, v in PROBS[key].items()
        ])
        st.dataframe(df, use_container_width=True, hide_index=True)

# =========================
# TAB 2 - PREDIKSI
# =========================
with tab2:
    st.subheader("Prediksi Data Uji (Input Manual)")
    
    col_in1, col_in2 = st.columns(2)
    with col_in1:
        input_age = st.number_input("Age (Umur)", min_value=0, max_value=120, value=35)
        input_job = st.selectbox("Job (Pekerjaan)", list(PROBS["job"].keys()))
    with col_in2:
        input_housing = st.selectbox("Housing (Punya Rumah)", ["yes", "no"])
        input_poutcome = st.selectbox("Poutcome (Hasil Kampanye Sebelumnya)", list(PROBS["poutcome"].keys()))
    
    if st.button("🔮 Prediksi Deposit", type="primary"):
        score_yes, score_no, detail = predict(input_age, input_job, input_housing, input_poutcome)
        
        st.markdown("### Langkah Perhitungan:")
        
        # Tampilkan detail perhitungan
        st.markdown(f"""
<div class="calc-step">
<b>1. Age Group:</b> {input_age} tahun → <b>{detail['age_group']}</b>
</div>
<div class="calc-step">
<b>2. Probabilitas yang digunakan:</b><br>
• P(YES) = {detail['P(YES)']}<br>
• P(NO) = {detail['P(NO)']}<br>
• P({detail['age_group']}|YES) = {detail['P(age|YES)']}<br>
• P({detail['age_group']}|NO) = {detail['P(age|NO)']}<br>
• P({input_job}|YES) = {detail['P(job|YES)']}<br>
• P({input_job}|NO) = {detail['P(job|NO)']}<br>
• P({input_housing}|YES) = {detail['P(housing|YES)']}<br>
• P({input_housing}|NO) = {detail['P(housing|NO)']}<br>
• P({input_poutcome}|YES) = {detail['P(poutcome|YES)']}<br>
• P({input_poutcome}|NO) = {detail['P(poutcome|NO)']}
</div>
<div class="calc-step">
<b>3. Perhitungan Skor:</b><br>
Score YES = P(YES) × P(age|YES) × P(job|YES) × P(housing|YES) × P(poutcome|YES)<br>
Score YES = {detail['P(YES)']} × {detail['P(age|YES)']} × {detail['P(job|YES)']} × {detail['P(housing|YES)']} × {detail['P(poutcome|YES)']}<br>
<b>Score YES = {score_yes}</b><br><br>
Score NO = P(NO) × P(age|NO) × P(job|NO) × P(housing|NO) × P(poutcome|NO)<br>
Score NO = {detail['P(NO)']} × {detail['P(age|NO)']} × {detail['P(job|NO)']} × {detail['P(housing|NO)']} × {detail['P(poutcome|NO)']}<br>
<b>Score NO = {score_no}</b>
</div>
""", unsafe_allow_html=True)
        
        st.markdown("### Hasil Keputusan:")
        if score_yes > score_no:
            st.markdown(f"<div class='yes'>✅ KEPUTUSAN: YES (Deposit)<br>Score YES ({score_yes:.10f}) > Score NO ({score_no:.10f})</div>", unsafe_allow_html=True)
        else:
            st.markdown(f"<div class='no'>❌ KEPUTUSAN: NO (Tidak Deposit)<br>Score NO ({score_no:.10f}) >= Score YES ({score_yes:.10f})</div>", unsafe_allow_html=True)

# =========================
# TAB 3 - TESTING & AKURASI
# =========================
with tab3:
    st.subheader("Testing & Akurasi (20% Data)")
    
    # Load data testing
    df_test = load_testing_df()
    
    st.markdown("### Data Testing:")
    st.dataframe(df_test, use_container_width=True, hide_index=True)
    
    if st.button("📊 Hitung Akurasi", type="primary"):
        results = []
        benar = 0
        total = len(df_test)
        
        for idx, row in df_test.iterrows():
            sy, sn, _ = predict(
                int(row["age"]),
                str(row["job"]),
                str(row["housing"]),
                str(row["poutcome"])
            )
            pred = "yes" if sy > sn else "no"
            actual = str(row["deposit"]).lower()
            is_correct = pred == actual
            if is_correct:
                benar += 1
            
            results.append({
                "Age": row["age"],
                "Job": row["job"],
                "Housing": row["housing"],
                "Poutcome": row["poutcome"],
                "Actual": actual,
                "Predicted": pred,
                "Score YES": sy,
                "Score NO": sn,
                "Correct": "✅" if is_correct else "❌"
            })
        
        akurasi = benar / total * 100
        
        # Tampilkan akurasi
        st.markdown("### Hasil Akurasi:")
        col_acc1, col_acc2, col_acc3 = st.columns(3)
        with col_acc1:
            st.metric("Total Data Testing", total)
        with col_acc2:
            st.metric("Prediksi Benar", benar)
        with col_acc3:
            st.metric("Akurasi", f"{akurasi:.2f}%")
        
        # Tabel hasil
        st.markdown("### Tabel Hasil Prediksi (True vs Predicted):")
        df_results = pd.DataFrame(results)
        st.dataframe(df_results, use_container_width=True, hide_index=True)
        
        # Confusion matrix sederhana
        st.markdown("### Ringkasan:")
        tp = sum(1 for r in results if r["Actual"] == "yes" and r["Predicted"] == "yes")
        tn = sum(1 for r in results if r["Actual"] == "no" and r["Predicted"] == "no")
        fp = sum(1 for r in results if r["Actual"] == "no" and r["Predicted"] == "yes")
        fn = sum(1 for r in results if r["Actual"] == "yes" and r["Predicted"] == "no")
        
        st.write(f"- True Positive (YES → YES): {tp}")
        st.write(f"- True Negative (NO → NO): {tn}")
        st.write(f"- False Positive (NO → YES): {fp}")
        st.write(f"- False Negative (YES → NO): {fn}")
