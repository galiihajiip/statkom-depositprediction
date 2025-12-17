# ============================================================
# NAIVE BAYES MANUAL - BANK MARKETING DATASET
# EAS STATISTIKA KOMPUTASI 2025
# KELOMPOK 7
# ============================================================

import streamlit as st
import pandas as pd

# =========================
# KONFIGURASI HALAMAN
# =========================
st.set_page_config(
    page_title="Naive Bayes Deposit",
    page_icon="�"",
    layout="wide"
)

# =========================
# CSS KUSTOM (TEMA HIJAU & POHON)
# =========================
st.markdown("""
<style>
/* Background gradient hijau */
.stApp {
    background: linear-gradient(180deg, #e8f5e9 0%, #c8e6c9 50%, #a5d6a7 100%);
}

/* Hero section */
.hero {
    padding: 24px;
    border-radius: 20px;
    background: linear-gradient(135deg, #2e7d32 0%, #43a047 50%, #66bb6a 100%);
    border: 3px solid #1b5e20;
    color: white;
    text-align: center;
    box-shadow: 0 8px 32px rgba(46, 125, 50, 0.3);
}
.hero h1 {
    color: white !important;
    text-shadow: 2px 2px 4px rgba(0,0,0,0.2);
}
.hero b, .hero span {
    color: #e8f5e9;
}

/* Cards */
.card {
    padding: 16px;
    border-radius: 16px;
    border: 2px solid #81c784;
    background: linear-gradient(135deg, #ffffff 0%, #e8f5e9 100%);
    box-shadow: 0 4px 16px rgba(76, 175, 80, 0.2);
}

/* Result boxes */
.yes {
    background: linear-gradient(135deg, #c8e6c9 0%, #a5d6a7 100%);
    padding: 18px;
    border-radius: 16px;
    font-size: 22px;
    font-weight: bold;
    color: #1b5e20;
    border: 3px solid #4caf50;
    text-align: center;
    box-shadow: 0 4px 16px rgba(76, 175, 80, 0.3);
}
.no {
    background: linear-gradient(135deg, #ffcdd2 0%, #ef9a9a 100%);
    padding: 18px;
    border-radius: 16px;
    font-size: 22px;
    font-weight: bold;
    color: #b71c1c;
    border: 3px solid #e57373;
    text-align: center;
    box-shadow: 0 4px 16px rgba(244, 67, 54, 0.3);
}

/* Calculation steps */
.calc-step {
    background: linear-gradient(135deg, #e8f5e9 0%, #c8e6c9 100%);
    padding: 14px;
    border-radius: 12px;
    margin: 8px 0;
    font-family: 'Courier New', monospace;
    border-left: 4px solid #4caf50;
    box-shadow: 0 2px 8px rgba(76, 175, 80, 0.15);
}

/* Link buttons */
.link-btn {
    display: inline-block;
    padding: 12px 24px;
    border-radius: 12px;
    background: linear-gradient(135deg, #43a047 0%, #66bb6a 100%);
    color: white !important;
    text-decoration: none;
    font-weight: bold;
    margin: 5px;
    box-shadow: 0 4px 12px rgba(76, 175, 80, 0.3);
    transition: transform 0.2s, box-shadow 0.2s;
}
.link-btn:hover {
    transform: translateY(-2px);
    box-shadow: 0 6px 16px rgba(76, 175, 80, 0.4);
}

/* Section headers */
.section-header {
    background: linear-gradient(135deg, #2e7d32 0%, #43a047 100%);
    color: white;
    padding: 12px 20px;
    border-radius: 12px;
    margin: 16px 0 12px 0;
    box-shadow: 0 4px 12px rgba(46, 125, 50, 0.25);
}

/* Metrics styling */
.metric-card {
    background: linear-gradient(135deg, #ffffff 0%, #e8f5e9 100%);
    padding: 16px;
    border-radius: 14px;
    border: 2px solid #81c784;
    text-align: center;
    box-shadow: 0 4px 12px rgba(76, 175, 80, 0.15);
}
.metric-value {
    font-size: 28px;
    font-weight: bold;
    color: #2e7d32;
}
.metric-label {
    font-size: 14px;
    color: #558b2f;
}

/* Tree decorations */
.tree-decoration {
    font-size: 24px;
    margin: 0 8px;
}

/* Tab styling */
.stTabs [data-baseweb="tab-list"] {
    gap: 8px;
}
.stTabs [data-baseweb="tab"] {
    background: linear-gradient(135deg, #e8f5e9 0%, #c8e6c9 100%);
    border-radius: 12px 12px 0 0;
    border: 2px solid #81c784;
    padding: 10px 20px;
}
.stTabs [aria-selected="true"] {
    background: linear-gradient(135deg, #43a047 0%, #66bb6a 100%) !important;
    color: white !important;
}

/* DataFrame styling */
.stDataFrame {
    border: 2px solid #81c784;
    border-radius: 12px;
}

/* Button styling */
.stButton > button {
    background: linear-gradient(135deg, #43a047 0%, #66bb6a 100%);
    color: white;
    border: none;
    border-radius: 12px;
    padding: 10px 24px;
    font-weight: bold;
    box-shadow: 0 4px 12px rgba(76, 175, 80, 0.3);
}
.stButton > button:hover {
    background: linear-gradient(135deg, #2e7d32 0%, #43a047 100%);
    box-shadow: 0 6px 16px rgba(46, 125, 50, 0.4);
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

# DATA TESTING
def load_testing_df() -> pd.DataFrame:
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
    ag = age_group(age)
    job = job.lower()
    housing = housing.lower()
    poutcome = poutcome.lower()
    
    p_age_yes, p_age_no = PROBS["age"].get(ag, (0, 0))
    p_job_yes, p_job_no = PROBS["job"].get(job, (0, 0))
    p_housing_yes, p_housing_no = PROBS["housing"].get(housing, (0, 0))
    p_poutcome_yes, p_poutcome_no = PROBS["poutcome"].get(poutcome, (0, 0))
    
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
    <b>Kelompok 7 – EAS Statistika Komputasi 2025</b><br><br>
    <span>👤 Galih Aji Pangestu (24081010123)</span><br>
    <span>👤 Fidelia Hahas Asabela (24081010113)</span><br>
    <span>👤 Bobby Surya Wijaya (24081010058)</span><br><br>
    <b>📊 Bank Marketing Dataset</b>
</div>
""", unsafe_allow_html=True)
st.write("")

# =========================
# LINK BUTTONS
# =========================
st.markdown("""
<div style="text-align: center; margin: 20px 0;">
    <a href="https://journal.ipm2kpe.or.id/index.php/INTECOM/article/view/10846" target="_blank" class="link-btn">
        📄 Link Artikel
    </a>
    <a href="https://www.kaggle.com/datasets/janiobachmann/bank-marketing-dataset" target="_blank" class="link-btn">
        📦 Link Dataset Kaggle
    </a>
</div>
<div style="text-align: center; margin-bottom: 20px;">
    <div class="card" style="display: inline-block; max-width: 600px;">
        <b>📚 Referensi Artikel:</b><br>
        <i>"Klasifikasi Telemarketing Menggunakan Naïve Bayes Classification Dan Wrapper Sequential Feature Selection"</i>
    </div>
</div>
""", unsafe_allow_html=True)

st.divider()

# =========================
# TAB
# =========================
tab1, tab2, tab3 = st.tabs(["📊 Training Probabilities", "🔮 Prediksi", "📈 Testing & Akurasi"])

# =========================
# TAB 1 - TRAINING PROBABILITIES
# =========================
with tab1:
    st.markdown('<div class="section-header">📊 Probabilitas Training</div>', unsafe_allow_html=True)
    
    # Prior
    col_p1, col_p2 = st.columns(2)
    with col_p1:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">P(YES) - Deposit</div>
            <div class="metric-value">✅ {PRIOR_YES:.6f}</div>
        </div>
        """, unsafe_allow_html=True)
    with col_p2:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">P(NO) - No Deposit</div>
            <div class="metric-value">❌ {PRIOR_NO:.6f}</div>
        </div>
        """, unsafe_allow_html=True)
    
    st.write("")
    
    # Conditional Probabilities per variabel
    for key, icon in [("age", "🎂"), ("job", "💼"), ("housing", "🏠"), ("poutcome", "📞")]:
        st.markdown(f'<div class="section-header">{icon} Conditional Probability: {key.upper()}</div>', unsafe_allow_html=True)
        df = pd.DataFrame([
            {"Value": k, "P(Value|YES)": v[0], "P(Value|NO)": v[1]}
            for k, v in PROBS[key].items()
        ])
        st.dataframe(df, use_container_width=True, hide_index=True)

# =========================
# TAB 2 - PREDIKSI
# =========================
with tab2:
    st.markdown('<div class="section-header">🔮 Prediksi Data Uji</div>', unsafe_allow_html=True)
    
    col_in1, col_in2 = st.columns(2)
    with col_in1:
        input_age = st.number_input("🎂 Age (Umur)", min_value=0, max_value=120, value=35)
        input_job = st.selectbox("💼 Job (Pekerjaan)", list(PROBS["job"].keys()))
    with col_in2:
        input_housing = st.selectbox("🏠 Housing (Punya Rumah)", ["yes", "no"])
        input_poutcome = st.selectbox("📞 Poutcome (Hasil Kampanye Sebelumnya)", list(PROBS["poutcome"].keys()))
    
    if st.button("🔮 Prediksi Deposit", type="primary"):
        score_yes, score_no, detail = predict(input_age, input_job, input_housing, input_poutcome)
        
        st.markdown('<div class="section-header">📝 Langkah Perhitungan</div>', unsafe_allow_html=True)
        
        st.markdown(f"""
<div class="calc-step">
<b>1. 🎂 Age Group:</b> {input_age} tahun → <b>{detail['age_group']}</b>
</div>
<div class="calc-step">
<b>2. 📋 Probabilitas yang digunakan:</b><br>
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
<b>3. 🧮 Perhitungan Skor:</b><br>
Score YES = P(YES) × P(age|YES) × P(job|YES) × P(housing|YES) × P(poutcome|YES)<br>
Score YES = {detail['P(YES)']} × {detail['P(age|YES)']} × {detail['P(job|YES)']} × {detail['P(housing|YES)']} × {detail['P(poutcome|YES)']}<br>
<b>Score YES = {score_yes}</b><br><br>
Score NO = P(NO) × P(age|NO) × P(job|NO) × P(housing|NO) × P(poutcome|NO)<br>
Score NO = {detail['P(NO)']} × {detail['P(age|NO)']} × {detail['P(job|NO)']} × {detail['P(housing|NO)']} × {detail['P(poutcome|NO)']}<br>
<b>Score NO = {score_no}</b>
</div>
""", unsafe_allow_html=True)
        
        st.markdown('<div class="section-header">🎯 Hasil Keputusan</div>', unsafe_allow_html=True)
        if score_yes > score_no:
            st.markdown(f"<div class='yes'>✅ KEPUTUSAN: YES (Deposit)<br>Score YES ({score_yes:.10f}) > Score NO ({score_no:.10f})</div>", unsafe_allow_html=True)
        else:
            st.markdown(f"<div class='no'>❌ KEPUTUSAN: NO (Tidak Deposit)<br>Score NO ({score_no:.10f}) >= Score YES ({score_yes:.10f})</div>", unsafe_allow_html=True)

# =========================
# TAB 3 - TESTING & AKURASI
# =========================
with tab3:
    st.markdown('<div class="section-header">📈 Testing & Akurasi</div>', unsafe_allow_html=True)
    
    df_test = load_testing_df()
    
    st.markdown("**📋 Data Testing:**")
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
        
        st.markdown('<div class="section-header">🎯 Hasil Akurasi</div>', unsafe_allow_html=True)
        col_acc1, col_acc2, col_acc3 = st.columns(3)
        with col_acc1:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">📊 Total Data Testing</div>
                <div class="metric-value">{total}</div>
            </div>
            """, unsafe_allow_html=True)
        with col_acc2:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">✅ Prediksi Benar</div>
                <div class="metric-value">{benar}</div>
            </div>
            """, unsafe_allow_html=True)
        with col_acc3:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">🎯 Akurasi</div>
                <div class="metric-value">{akurasi:.2f}%</div>
            </div>
            """, unsafe_allow_html=True)
        
        st.write("")
        st.markdown("**📋 Tabel Hasil Prediksi (True vs Predicted):**")
        df_results = pd.DataFrame(results)
        st.dataframe(df_results, use_container_width=True, hide_index=True)
        
        # Confusion matrix
        tp = sum(1 for r in results if r["Actual"] == "yes" and r["Predicted"] == "yes")
        tn = sum(1 for r in results if r["Actual"] == "no" and r["Predicted"] == "no")
        fp = sum(1 for r in results if r["Actual"] == "no" and r["Predicted"] == "yes")
        fn = sum(1 for r in results if r["Actual"] == "yes" and r["Predicted"] == "no")
        
        st.markdown('<div class="section-header">📊 Confusion Matrix</div>', unsafe_allow_html=True)
        col_cm1, col_cm2, col_cm3, col_cm4 = st.columns(4)
        with col_cm1:
            st.metric("✅ True Positive", tp)
        with col_cm2:
            st.metric("✅ True Negative", tn)
        with col_cm3:
            st.metric("❌ False Positive", fp)
        with col_cm4:
            st.metric("❌ False Negative", fn)
