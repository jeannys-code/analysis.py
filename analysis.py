import streamlit as st
import pandas as pd
import numpy as np
from scipy import stats
import matplotlib.pyplot as plt
import seaborn as sns
from PIL import Image
import base64

# Fungsi untuk mengubah background menjadi pink
def set_background():
    st.markdown(
        """
        <style>
        .stApp {
            background-color: #FFB6C1;  /* Pink background */
        }
        .stSidebar {
            background-color: #FFC0CB;  /* Lighter pink for sidebar */
        }
        .stButton>button {
            background-color: #FF69B4;  /* Hot pink for buttons */
            color: white;
            border-radius: 10px;
        }
        .stSelectbox, .stFileUploader {
            border-radius: 10px;
        }
        </style>
        """,
        unsafe_allow_html=True
    )

# Dictionary untuk bahasa
texts = {
    "id": {
        "title": "Aplikasi Analisis Data Survey 📊",
        "dashboard": "Dashboard",
        "profil": "Profil Kelompok",
        "stat_desk": "Statistik Deskriptif",
        "uji_hub": "Uji Hubungan",
        "upload": "Upload Dataset (CSV)",
        "select_lang": "Pilih Bahasa",
        "mean": "Rata-rata",
        "median": "Median",
        "mode": "Modus",
        "min_max": "Min-Max",
        "std": "Deviasi Standar",
        "freq_table": "Tabel Frekuensi/Persen",
        "histogram": "Histogram",
        "boxplot": "Boxplot",
        "pearson": "Korelasi Pearson",
        "spearman": "Korelasi Spearman",
        "r_value": "Nilai r",
        "p_value": "P-value",
        "interpretation": "Interpretasi",
        "positive": "Positif",
        "negative": "Negatif",
        "weak": "Lemah",
        "moderate": "Sedang",
        "strong": "Kuat",
        "no_corr": "Tidak ada korelasi",
        "assumptions": "Asumsi Pearson: Distribusi normal, Hubungan linear, Varians sama, Tidak ada outlier ekstrem, Variabel interval/rasio.",
        "group_members": "Anggota Kelompok:",
        "member1": "Nama 1",
        "member2": "Nama 2",
        "member3": "Nama 3",
        "welcome": "Selamat datang di aplikasi analisis data survey! 🎉",
        "select_page": "Pilih halaman di sidebar.",
        "upload_note": "Upload file CSV dengan kolom numerik untuk X dan Y.",
        "calc_for": "Perhitungan untuk semua item dan skor total X dan Y:",
        "corr_between": "Korelasi antara X dan Y:",
    },
    "en": {
        "title": "Survey Data Analysis App 📊",
        "dashboard": "Dashboard",
        "profil": "Group Profile",
        "stat_desk": "Descriptive Statistics",
        "uji_hub": "Association Test",
        "upload": "Upload Dataset (CSV)",
        "select_lang": "Select Language",
        "mean": "Mean",
        "median": "Median",
        "mode": "Mode",
        "min_max": "Min-Max",
        "std": "Standard Deviation",
        "freq_table": "Frequency Table/Percent",
        "histogram": "Histogram",
        "boxplot": "Boxplot",
        "pearson": "Pearson Correlation",
        "spearman": "Spearman Correlation",
        "r_value": "r Value",
        "p_value": "P-value",
        "interpretation": "Interpretation",
        "positive": "Positive",
        "negative": "Negative",
        "weak": "Weak",
        "moderate": "Moderate",
        "strong": "Strong",
        "no_corr": "No correlation",
        "assumptions": "Pearson Assumptions: Normal distribution, Linear relationship, Equal variance, No extreme outliers, Interval/ratio variables.",
        "group_members": "Group Members:",
        "member1": "Name 1",
        "member2": "Name 2",
        "member3": "Name 3",
        "welcome": "Welcome to the survey data analysis app! 🎉",
        "select_page": "Select a page from the sidebar.",
        "upload_note": "Upload a CSV file with numeric columns for X and Y.",
        "calc_for": "Calculations for all items and total scores X and Y:",
        "corr_between": "Correlation between X and Y:",
    }
}

# Fungsi untuk interpretasi korelasi
def interpret_correlation(r, lang):
    if abs(r) < 0.3:
        strength = texts[lang]["weak"]
    elif abs(r) < 0.7:
        strength = texts[lang]["moderate"]
    else:
        strength = texts[lang]["strong"]
    
    if r > 0:
        direction = texts[lang]["positive"]
    elif r < 0:
        direction = texts[lang]["negative"]
    else:
        return texts[lang]["no_corr"]
    
    return f"{direction}, {strength}"

# Main app
def main():
    set_background()
    
    # Pilih bahasa
    lang = st.sidebar.selectbox(texts["en"]["select_lang"], ["en", "id"], index=0)
    
    st.title(texts[lang]["title"])
    
    # Sidebar navigasi
    page = st.sidebar.radio("Navigation", [texts[lang]["dashboard"], texts[lang]["profil"], texts[lang]["stat_desk"], texts[lang]["uji_hub"]])
    
    # Upload dataset
    uploaded_file = st.sidebar.file_uploader(texts[lang]["upload"], type="csv")
    df = None
    if uploaded_file is not None:
        df = pd.read_csv(uploaded_file)
        st.sidebar.success("Dataset uploaded! 📁")
    
    if page == texts[lang]["dashboard"]:
        st.header(texts[lang]["dashboard"])
        st.write(texts[lang]["welcome"])
        st.write(texts[lang]["select_page"])
        # Tambah gambar lucu statistik
        st.image("https://via.placeholder.com/300x200.png?text=Statistics+Fun!+📈", caption="Fun Stats! 📊")
    
    elif page == texts[lang]["profil"]:
        st.header(texts[lang]["profil"])
        st.write(texts[lang]["group_members"])
        # Placeholder untuk gambar anggota (ganti dengan path gambar asli)
        col1, col2, col3 = st.columns(3)
        with col1:
            st.image("https://via.placeholder.com/150x150.png?text=Member+1", caption=texts[lang]["member1"])
        with col2:
            st.image("https://via.placeholder.com/150x150.png?text=Member+2", caption=texts[lang]["member2"])
        with col3:
            st.image("https://via.placeholder.com/150x150.png?text=Member+3", caption=texts[lang]["member3"])
    
    elif page == texts[lang]["stat_desk"]:
        st.header(texts[lang]["stat_desk"])
        if df is None:
            st.warning(texts[lang]["upload_note"])
        else:
            st.write(texts[lang]["calc_for"])
            numeric_cols = df.select_dtypes(include=[np.number]).columns
            if len(numeric_cols) == 0:
                st.error("No numeric columns found!")
            else:
                # Hitung untuk semua item
                for col in numeric_cols:
                    st.subheader(f"Statistics for {col}")
                    mean_val = df[col].mean()
                    median_val = df[col].median()
                    mode_val = df[col].mode().iloc[0] if not df[col].mode().empty else "No mode"
                    min_val = df[col].min()
                    max_val = df[col].max()
                    std_val = df[col].std()
                    
                    st.write(f"{texts[lang]['mean']}: {mean_val:.2f}")
                    st.write(f"{texts[lang]['median']}: {median_val:.2f}")
                    st.write(f"{texts[lang]['mode']}: {mode_val}")
                    st.write(f"{texts[lang]['min_max']}: {min_val} - {max_val}")
                    st.write(f"{texts[lang]['std']}: {std_val:.2f}")
                    
                    # Tabel frekuensi (untuk diskrit)
                    freq = df[col].value_counts().reset_index()
                    freq.columns = [col, 'Frequency']
                    freq['Percent'] = (freq['Frequency'] / len(df)) * 100
                    st.write(texts[lang]["freq_table"])
                    st.dataframe(freq)
                    
                    # Histogram
                    fig, ax = plt.subplots()
                    sns.histplot(df[col], ax=ax, kde=True, color='pink')
                    st.pyplot(fig)
                    
                    # Boxplot
                    fig2, ax2 = plt.subplots()
                    sns.boxplot(y=df[col], ax=ax2, color='lightpink')
                    st.pyplot(fig2)
                
                # Skor total X dan Y (asumsi kolom X dan Y ada)
                if 'X' in df.columns and 'Y' in df.columns:
                    st.subheader("Total Scores for X and Y")
                    df['Total_X'] = df['X']  # Jika X sudah skor total, atau hitung sum jika item
                    df['Total_Y'] = df['Y']
                    for col in ['Total_X', 'Total_Y']:
                        st.write(f"Stats for {col}:")
                        st.write(f"{texts[lang]['mean']}: {df[col].mean():.2f}")
                        # ... (sama seperti di atas, bisa duplikasi atau buat fungsi)
    
    elif page == texts[lang]["uji_hub"]:
        st.header(texts[lang]["uji_hub"])
        if df is None:
            st.warning(texts[lang]["upload_note"])
        else:
            if 'X' not in df.columns or 'Y' not in df.columns:
                st.error("Dataset must have 'X' and 'Y' columns!")
            else:
                st.write(texts[lang]["assumptions"])
                st.write(texts[lang]["corr_between"])
                
                # Pearson
                pearson_r, pearson_p = stats.pearsonr(df['X'], df['Y'])
                st.subheader(texts[lang]["pearson"])
                st.write(f"{texts[lang]['r_value']}: {pearson_r:.3f}")
                st.write(f"{texts[lang]['p_value']}: {pearson_p:.3f}")
                st.write(f"{texts[lang]['interpretation']}: {interpret_correlation(pearson_r, lang)}")
                
                # Spearman
                spearman_r, spearman_p = stats.spearmanr(df['X'], df['Y'])
                st.subheader(texts[lang]["spearman"])
                st.write(f"{texts[lang]['r_value']}: {spearman_r:.3f}")
                st.write(f"{texts[lang]['p_value']}: {spearman_p:.3f}")
                st.write(f"{texts[lang]['interpretation']}: {interpret_correlation(spearman_r, lang)}")

if __name__ == "__main__":
    main()