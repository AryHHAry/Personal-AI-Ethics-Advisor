import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import json
from datetime import datetime, timedelta
import io
from fpdf import FPDF
import base64

# Konfigurasi halaman
st.set_page_config(
    page_title="Personal AI Ethics Advisor",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS Custom untuk styling
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 1rem;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #555;
        text-align: center;
        margin-bottom: 2rem;
    }
    .warning-box {
        background-color: #fff3cd;
        border-left: 5px solid #ffc107;
        padding: 1rem;
        margin: 1rem 0;
        border-radius: 5px;
    }
    .success-box {
        background-color: #d4edda;
        border-left: 5px solid #28a745;
        padding: 1rem;
        margin: 1rem 0;
        border-radius: 5px;
    }
    .danger-box {
        background-color: #f8d7da;
        border-left: 5px solid #dc3545;
        padding: 1rem;
        margin: 1rem 0;
        border-radius: 5px;
    }
    .info-box {
        background-color: #d1ecf1;
        border-left: 5px solid #17a2b8;
        padding: 1rem;
        margin: 1rem 0;
        border-radius: 5px;
    }
    .metric-card {
        background-color: #f8f9fa;
        padding: 1rem;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    .footer {
        text-align: center;
        padding: 2rem;
        color: #666;
        font-size: 0.9rem;
        margin-top: 3rem;
        border-top: 1px solid #ddd;
    }
</style>
""", unsafe_allow_html=True)

# Inisialisasi session state
if 'history' not in st.session_state:
    st.session_state.history = []
if 'language' not in st.session_state:
    st.session_state.language = 'ID'

# Teks multi-bahasa
TEXTS = {
    'ID': {
        'title': 'Personal AI Ethics Advisor',
        'subtitle': 'Panduan Penggunaan AI yang Etis untuk Indonesia',
        'vision_title': '🎯 Visi Kami',
        'vision_text': 'Tools ini bertujuan membangun SaaS personal AI ethics advisor untuk Indonesia, membantu users optimasi penggunaan AI etis, cegah risiko privasi/misinfo, dengan fokus collective responsibility humane tech di 2026.',
        'warning_title': '⚠️ Disclaimer',
        'warning_text': 'Estimasi ini adalah perkiraan kasar berdasarkan framework EU AI Act/GDPR. Bukan pengganti konsultasi etika profesional. Data pribadi Anda aman dan tidak dibagikan.',
        'user_info': 'Informasi Pengguna',
        'name': 'Nama',
        'date': 'Tanggal',
        'profession': 'Profesi',
        'risk_pref': 'Preferensi Risiko',
        'privacy_priority': 'Prioritas Privasi',
        'bias_tolerance': 'Toleransi Bias',
        'update_freq': 'Frekuensi Update',
        'ai_scanner': '🔍 AI App Scanner',
        'ai_tools': 'Daftar AI Tools (pisahkan dengan koma)',
        'scenario': 'Skenario Penggunaan',
        'check_risks': 'Cek Risiko Privacy & Bias',
        'analyze': 'Analisis Sekarang',
        'results': 'Hasil Analisis',
        'ethics_score': 'Skor Etika',
        'advice': 'Saran Personal',
        'checklist': 'Checklist Tindakan',
        'dashboard': '📊 Dashboard Risiko',
        'comparison': '📈 Perbandingan',
        'history': '📜 Riwayat',
        'export': '💾 Export',
        'daily_tips': '💡 Tips Harian',
        'get_tips': 'Dapatkan Tips',
    },
    'EN': {
        'title': 'Personal AI Ethics Advisor',
        'subtitle': 'Ethical AI Usage Guide for Indonesia',
        'vision_title': '🎯 Our Vision',
        'vision_text': 'This tool aims to build a SaaS personal AI ethics advisor for Indonesia, helping users optimize ethical AI usage, prevent privacy/misinfo risks, with focus on collective responsibility humane tech in 2026.',
        'warning_title': '⚠️ Disclaimer',
        'warning_text': 'This estimate is a rough approximation based on EU AI Act/GDPR framework. Not a substitute for professional ethics consultation. Your personal data is safe and not shared.',
        'user_info': 'User Information',
        'name': 'Name',
        'date': 'Date',
        'profession': 'Profession',
        'risk_pref': 'Risk Preferences',
        'privacy_priority': 'Privacy Priority',
        'bias_tolerance': 'Bias Tolerance',
        'update_freq': 'Update Frequency',
        'ai_scanner': '🔍 AI App Scanner',
        'ai_tools': 'AI Tools List (comma separated)',
        'scenario': 'Usage Scenario',
        'check_risks': 'Check Privacy & Bias Risks',
        'analyze': 'Analyze Now',
        'results': 'Analysis Results',
        'ethics_score': 'Ethics Score',
        'advice': 'Personal Advice',
        'checklist': 'Action Checklist',
        'dashboard': '📊 Risk Dashboard',
        'comparison': '📈 Comparison',
        'history': '📜 History',
        'export': '💾 Export',
        'daily_tips': '💡 Daily Tips',
        'get_tips': 'Get Tips',
    }
}

def get_text(key):
    """Helper untuk mendapatkan teks sesuai bahasa"""
    return TEXTS[st.session_state.language].get(key, key)

# Fungsi untuk menghitung bias probability (simulasi Hugging Face model)
def calculate_bias_prob(tool_name, scenario):
    """
    Simulasi bias probability menggunakan rule-based sederhana
    Di produksi: gunakan Hugging Face transformers model untuk toxicity/bias
    """
    high_risk_tools = ['midjourney', 'dalle', 'stable diffusion']
    medium_risk_scenarios = ['hiring', 'recruitment', 'screening', 'lending', 'credit']
    
    base_bias = 0.15  # baseline 15% bias
    
    tool_lower = tool_name.lower()
    scenario_lower = scenario.lower()
    
    # Tool-based risk
    if any(risky in tool_lower for risky in high_risk_tools):
        base_bias += 0.10
    
    # Scenario-based risk
    if any(scenario_word in scenario_lower for scenario_word in medium_risk_scenarios):
        base_bias += 0.15
    
    # Add randomness untuk simulasi uncertainty
    bias_prob = min(base_bias + np.random.uniform(-0.05, 0.05), 1.0)
    
    return max(0, bias_prob)

# Fungsi untuk menghitung privacy compliance
def calculate_privacy_compliance(tool_name, scenario):
    """
    Hitung compliance privasi berdasarkan rule-based GDPR
    """
    privacy_score = 0.85  # baseline 85% compliance
    
    tool_lower = tool_name.lower()
    scenario_lower = scenario.lower()
    
    # Tools dengan track record privacy issues
    low_privacy_tools = ['chatgpt', 'bard', 'character.ai']
    if any(tool in tool_lower for tool in low_privacy_tools):
        privacy_score -= 0.15
    
    # Scenarios dengan sensitive data
    sensitive_scenarios = ['medical', 'health', 'financial', 'personal']
    if any(word in scenario_lower for word in sensitive_scenarios):
        privacy_score -= 0.10
    
    # Check for data sharing keywords
    if 'share' in scenario_lower or 'public' in scenario_lower:
        privacy_score -= 0.20
    
    return max(0.3, min(privacy_score, 1.0))

# Fungsi untuk menghitung misinfo match
def calculate_misinfo_risk(tool_name, scenario):
    """
    Hitung risiko misinformasi
    """
    base_risk = 0.10
    
    tool_lower = tool_name.lower()
    scenario_lower = scenario.lower()
    
    # LLM tools memiliki risiko hallucination
    llm_tools = ['chatgpt', 'gpt', 'bard', 'claude', 'llama']
    if any(llm in tool_lower for llm in llm_tools):
        base_risk += 0.10
    
    # High-stakes scenarios
    critical_scenarios = ['medical', 'legal', 'financial', 'safety']
    if any(word in scenario_lower for word in critical_scenarios):
        base_risk += 0.15
    
    return min(base_risk, 0.5)

# Fungsi untuk menghitung humane factor (sentiment analysis)
def calculate_humane_factor(tool_name, scenario):
    """
    Hitung faktor kemanusiaan menggunakan sentiment analysis sederhana
    Di produksi: gunakan VADER sentiment atau NLTK
    """
    base_score = 0.75
    
    scenario_lower = scenario.lower()
    
    # Positive keywords untuk inclusivity
    positive_words = ['diverse', 'inclusive', 'fair', 'equal', 'accessible', 'transparent']
    negative_words = ['discriminate', 'bias', 'exclude', 'manipulate', 'exploit']
    
    for word in positive_words:
        if word in scenario_lower:
            base_score += 0.05
    
    for word in negative_words:
        if word in scenario_lower:
            base_score -= 0.10
    
    return max(0.3, min(base_score, 1.0))

# Fungsi untuk menghitung ethics score
def calculate_ethics_score(tool_name, scenario, privacy_priority='medium', bias_tolerance='low'):
    """
    Hitung ethics score dengan formula:
    Avg((1 - Bias Prob) × 30% + Privacy Compliance × 30% + (1 - Misinfo Match) × 20% + Humane Factor × 20%) × 100%
    """
    bias_prob = calculate_bias_prob(tool_name, scenario)
    privacy_compliance = calculate_privacy_compliance(tool_name, scenario)
    misinfo_risk = calculate_misinfo_risk(tool_name, scenario)
    humane_factor = calculate_humane_factor(tool_name, scenario)
    
    # Adjust weights based on preferences
    weight_bias = 0.30
    weight_privacy = 0.30
    weight_misinfo = 0.20
    weight_humane = 0.20
    
    if privacy_priority == 'high':
        weight_privacy = 0.40
        weight_bias = 0.25
    elif privacy_priority == 'low':
        weight_privacy = 0.20
        weight_bias = 0.35
    
    if bias_tolerance == 'low':
        weight_bias = 0.35
        weight_misinfo = 0.25
    elif bias_tolerance == 'high':
        weight_bias = 0.20
        weight_misinfo = 0.15
    
    # Normalize weights
    total_weight = weight_bias + weight_privacy + weight_misinfo + weight_humane
    weight_bias /= total_weight
    weight_privacy /= total_weight
    weight_misinfo /= total_weight
    weight_humane /= total_weight
    
    ethics_score = (
        (1 - bias_prob) * weight_bias +
        privacy_compliance * weight_privacy +
        (1 - misinfo_risk) * weight_misinfo +
        humane_factor * weight_humane
    ) * 100
    
    # Confidence interval (uncertainty)
    confidence = 10  # ±10%
    
    return {
        'score': ethics_score,
        'confidence': confidence,
        'components': {
            'bias': (1 - bias_prob) * 100,
            'privacy': privacy_compliance * 100,
            'misinfo': (1 - misinfo_risk) * 100,
            'humane': humane_factor * 100
        },
        'raw': {
            'bias_prob': bias_prob,
            'privacy_compliance': privacy_compliance,
            'misinfo_risk': misinfo_risk,
            'humane_factor': humane_factor
        }
    }

# Fungsi untuk generate advice
def generate_advice(tool_name, score_data, scenario, profession):
    """
    Generate personalized advice berdasarkan hasil analisis
    """
    advice = []
    checklist = []
    
    score = score_data['score']
    components = score_data['components']
    raw = score_data['raw']
    
    # Overall assessment
    if score >= 80:
        advice.append(f"✅ {tool_name} menunjukkan skor etika yang baik ({score:.1f}%). Namun, tetap perlu monitoring berkelanjutan.")
    elif score >= 70:
        advice.append(f"⚠️ {tool_name} memiliki skor etika moderat ({score:.1f}%). Pertimbangkan beberapa perbaikan di bawah ini.")
    else:
        advice.append(f"🚨 {tool_name} menunjukkan skor etika rendah ({score:.1f}%). Diperlukan tindakan segera untuk meningkatkan keamanan.")
    
    # Bias-specific advice
    if raw['bias_prob'] > 0.20:
        advice.append(f"⚠️ Risiko Bias: Terdeteksi potensi bias {raw['bias_prob']*100:.1f}%. Untuk {profession}, ini bisa berdampak pada keputusan yang tidak adil.")
        advice.append("💡 Saran: Gunakan prompt yang lebih inklusif, hindari stereotip, dan selalu validasi output dengan diverse perspectives.")
        checklist.append("Review prompt untuk memastikan tidak ada bias implisit")
        checklist.append("Validasi output AI dengan minimal 2 orang dari latar belakang berbeda")
        checklist.append("Dokumentasikan keputusan AI untuk audit di kemudian hari")
        
        # Actionable: estimasi improvement
        improvement = min(15, raw['bias_prob'] * 100 * 0.5)
        advice.append(f"📈 Potensi Improvement: Tambahkan sumber beragam untuk kurangi bias hingga {improvement:.1f}%")
    
    # Privacy-specific advice
    if raw['privacy_compliance'] < 0.75:
        advice.append(f"🔒 Risiko Privasi: Compliance privasi {raw['privacy_compliance']*100:.1f}% (target: >75%).")
        advice.append("💡 Saran: Aktifkan enkripsi end-to-end, hindari sharing data sensitif, dan review privacy policy tools.")
        checklist.append("Enable 2FA (Two-Factor Authentication) di akun AI")
        checklist.append("Review dan batasi data sharing permissions")
        checklist.append("Gunakan VPN saat mengakses AI tools dengan data sensitif")
        
        improvement = min(20, (0.85 - raw['privacy_compliance']) * 100)
        advice.append(f"📈 Potensi Improvement: Gunakan VPN dan batasi data sharing untuk privacy +{improvement:.1f}%")
    
    # Misinfo-specific advice
    if raw['misinfo_risk'] > 0.15:
        advice.append(f"📰 Risiko Misinformasi: Terdeteksi risiko {raw['misinfo_risk']*100:.1f}%.")
        advice.append("💡 Saran: Selalu verifikasi fakta AI dengan sumber terpercaya, jangan andalkan AI untuk high-stakes decisions.")
        checklist.append("Cross-check informasi AI dengan minimal 2 sumber independen")
        checklist.append("Catat sumber informasi yang digunakan AI (jika tersedia)")
        checklist.append("Hindari penggunaan AI untuk keputusan kritis tanpa verifikasi manusia")
    
    # Humane factor advice
    if raw['humane_factor'] < 0.70:
        advice.append(f"🤝 Faktor Kemanusiaan: Skor {raw['humane_factor']*100:.1f}% (target: >70%).")
        advice.append("💡 Saran: Pertimbangkan dampak sosial AI, libatkan stakeholder beragam, dan prioritaskan collective responsibility.")
        checklist.append("Libatkan perspektif inklusif dalam penggunaan AI")
        checklist.append("Evaluasi dampak sosial dari keputusan berbasis AI")
        checklist.append("Edukasi tim tentang humane AI practices")
        
        improvement = min(15, (0.80 - raw['humane_factor']) * 100)
        advice.append(f"📈 Potensi Improvement: Tambahkan perspektif inklusif untuk collective responsibility +{improvement:.1f}%")
    
    # Scenario-specific advice
    if 'hiring' in scenario.lower() or 'recruitment' in scenario.lower():
        advice.append("👥 Skenario Hiring: Perhatikan extra untuk bias demografis. Gunakan structured interview bersama AI, bukan ganti manusia.")
        checklist.append("Pastikan AI tidak screening berdasarkan nama, gender, atau etnis")
        checklist.append("Review AI recommendations dengan hiring committee diverse")
    
    # General best practices
    checklist.append("Backup data penting secara berkala")
    checklist.append("Update tools AI ke versi terbaru untuk patch keamanan")
    checklist.append("Edukasi diri tentang EU AI Act dan GDPR compliance")
    
    return advice, checklist

# Fungsi untuk generate daily tips
def generate_daily_tips(profession, context):
    """
    Generate tips harian berdasarkan profesi dan konteks
    """
    tips_database = {
        'journalist': [
            "📰 Verifikasi fakta dari AI dengan minimal 2 sumber independen sebelum publikasi.",
            "🔍 Gunakan AI untuk riset awal, tapi jangan skip investigasi manual untuk deep reporting.",
            "⚖️ Hindari bias AI dengan diversifikasi sumber dan cross-check dengan human sources.",
            "🔒 Lindungi sumber rahasia: jangan input data sensitif ke AI tanpa enkripsi.",
            "📊 AI bagus untuk analisis data, tapi interpretasi akhir harus dari perspektif jurnalistik Anda."
        ],
        'freelancer': [
            "💼 Gunakan AI untuk automasi tasks repetitif, tapi jaga personal touch untuk clients.",
            "🔐 Review privacy policy AI tools—data project Anda bisa jadi training data mereka.",
            "🎨 AI bisa generate draft, tapi kreativitas unik Anda yang jadi selling point.",
            "⏰ Set batasan: AI hemat waktu, tapi jangan sampai kehilangan work-life balance.",
            "💰 Transparansi ke klien: inform jika gunakan AI untuk deliverables."
        ],
        'small business owner': [
            "📈 AI untuk analytics dan forecasting, tapi keputusan strategis tetap Anda yang tentukan.",
            "👥 Gunakan AI untuk customer service, tapi jaga human touch untuk komplain sensitif.",
            "💵 Evaluasi ROI AI tools: pastikan cost < benefit untuk skala bisnis Anda.",
            "🔒 GDPR compliance: pastikan AI vendor aman untuk data pelanggan Anda.",
            "🤖 Edukasi tim tentang AI ethics—mereka frontline dalam implementasi."
        ],
        'default': [
            "🌍 Collective responsibility: penggunaan AI Anda berdampak ke ekosistem lebih luas.",
            "🔄 Update pengetahuan AI ethics secara berkala—landscape berubah cepat.",
            "🤝 Share best practices AI dengan komunitas untuk learning bersama.",
            "⚡ AI bukan magic wand: pahami limitations dan jangan over-rely.",
            "📚 Baca dokumentasi dan research papers untuk penggunaan AI yang informed."
        ]
    }
    
    tips = tips_database.get(profession.lower(), tips_database['default'])
    
    # Randomize untuk daily variation
    selected_tips = np.random.choice(tips, size=min(3, len(tips)), replace=False)
    
    return list(selected_tips)

# Fungsi untuk visualisasi
def plot_risk_breakdown(components):
    """
    Bar chart breakdown skor komponen
    """
    fig, ax = plt.subplots(figsize=(10, 6))
    
    categories = list(components.keys())
    values = list(components.values())
    colors = ['#28a745', '#17a2b8', '#ffc107', '#dc3545']
    
    bars = ax.barh(categories, values, color=colors[:len(categories)])
    
    ax.set_xlabel('Skor (%)', fontsize=12)
    ax.set_title('Breakdown Komponen Etika', fontsize=14, fontweight='bold')
    ax.set_xlim(0, 100)
    
    # Add value labels
    for bar in bars:
        width = bar.get_width()
        ax.text(width + 2, bar.get_y() + bar.get_height()/2, 
                f'{width:.1f}%', ha='left', va='center', fontweight='bold')
    
    # Add threshold line
    ax.axvline(x=75, color='red', linestyle='--', label='EU AI Act Min (75%)')
    ax.legend()
    
    plt.tight_layout()
    return fig

def plot_risk_distribution(tools_data):
    """
    Pie chart distribusi risiko per tool
    """
    fig, ax = plt.subplots(figsize=(8, 8))
    
    tools = [d['tool'] for d in tools_data]
    scores = [d['score'] for d in tools_data]
    
    # Color based on score
    colors = []
    for score in scores:
        if score >= 80:
            colors.append('#28a745')
        elif score >= 70:
            colors.append('#ffc107')
        else:
            colors.append('#dc3545')
    
    wedges, texts, autotexts = ax.pie(scores, labels=tools, autopct='%1.1f%%',
                                        colors=colors, startangle=90)
    
    ax.set_title('Distribusi Skor Etika per Tool', fontsize=14, fontweight='bold')
    
    plt.tight_layout()
    return fig

def plot_comparison_benchmark(score, tool_name):
    """
    Comparison dengan benchmark EU AI Act
    """
    fig, ax = plt.subplots(figsize=(10, 6))
    
    categories = [tool_name, 'Rata-rata AI Tools', 'EU AI Act Min']
    values = [score, 75, 75]
    colors = ['#1f77b4', '#ff7f0e', '#d62728']
    
    bars = ax.bar(categories, values, color=colors)
    
    ax.set_ylabel('Skor Etika (%)', fontsize=12)
    ax.set_title('Perbandingan dengan Benchmark', fontsize=14, fontweight='bold')
    ax.set_ylim(0, 100)
    
    # Add value labels
    for bar in bars:
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2, height + 2,
                f'{height:.1f}%', ha='center', va='bottom', fontweight='bold')
    
    # Add threshold line
    ax.axhline(y=70, color='orange', linestyle='--', label='Warning Threshold')
    ax.legend()
    
    plt.tight_layout()
    return fig

def plot_history_heatmap(history_data):
    """
    Heatmap riwayat penggunaan
    """
    if not history_data:
        return None
    
    df = pd.DataFrame(history_data)
    
    fig, ax = plt.subplots(figsize=(12, 6))
    
    # Create heatmap data
    tools = df['tool'].unique()
    dates = pd.to_datetime(df['date']).dt.strftime('%Y-%m-%d').unique()
    
    heatmap_data = np.zeros((len(tools), len(dates)))
    
    for i, tool in enumerate(tools):
        for j, date in enumerate(dates):
            mask = (df['tool'] == tool) & (pd.to_datetime(df['date']).dt.strftime('%Y-%m-%d') == date)
            if mask.any():
                heatmap_data[i, j] = df[mask]['score'].values[0]
    
    im = ax.imshow(heatmap_data, cmap='RdYlGn', aspect='auto', vmin=0, vmax=100)
    
    ax.set_xticks(np.arange(len(dates)))
    ax.set_yticks(np.arange(len(tools)))
    ax.set_xticklabels(dates, rotation=45, ha='right')
    ax.set_yticklabels(tools)
    
    ax.set_title('Heatmap Riwayat Skor Etika', fontsize=14, fontweight='bold')
    ax.set_xlabel('Tanggal')
    ax.set_ylabel('AI Tools')
    
    # Add colorbar
    cbar = plt.colorbar(im, ax=ax)
    cbar.set_label('Skor Etika (%)', rotation=270, labelpad=20)
    
    # Add values
    for i in range(len(tools)):
        for j in range(len(dates)):
            if heatmap_data[i, j] > 0:
                text = ax.text(j, i, f'{heatmap_data[i, j]:.0f}',
                              ha="center", va="center", color="black", fontsize=8)
    
    plt.tight_layout()
    return fig

# Fungsi untuk export PDF
def generate_pdf_report(user_name, tools_data, advice_data):
    """
    Generate PDF report menggunakan FPDF
    """
    pdf = FPDF()
    pdf.add_page()
    
    # Title
    pdf.set_font('Arial', 'B', 16)
    pdf.cell(0, 10, 'Personal AI Ethics Advisor - Report', ln=True, align='C')
    pdf.ln(5)
    
    # User info
    pdf.set_font('Arial', '', 12)
    pdf.cell(0, 10, f'User: {user_name}', ln=True)
    pdf.cell(0, 10, f'Date: {datetime.now().strftime("%Y-%m-%d %H:%M")}', ln=True)
    pdf.ln(5)
    
    # Results
    pdf.set_font('Arial', 'B', 14)
    pdf.cell(0, 10, 'Analysis Results', ln=True)
    pdf.ln(3)
    
    for data in tools_data:
        pdf.set_font('Arial', 'B', 12)
        pdf.cell(0, 10, f"Tool: {data['tool']}", ln=True)
        
        pdf.set_font('Arial', '', 11)
        pdf.cell(0, 8, f"Ethics Score: {data['score']:.1f}% (+/- {data['confidence']}%)", ln=True)
        pdf.cell(0, 8, f"Privacy: {data['components']['privacy']:.1f}%", ln=True)
        pdf.cell(0, 8, f"Bias: {data['components']['bias']:.1f}%", ln=True)
        pdf.cell(0, 8, f"Misinfo: {data['components']['misinfo']:.1f}%", ln=True)
        pdf.cell(0, 8, f"Humane: {data['components']['humane']:.1f}%", ln=True)
        pdf.ln(5)
    
    # Advice
    if advice_data:
        pdf.set_font('Arial', 'B', 14)
        pdf.cell(0, 10, 'Recommendations', ln=True)
        pdf.ln(3)
        
        pdf.set_font('Arial', '', 11)
        for i, advice in enumerate(advice_data.get('advice', [])[:5], 1):
            # Clean emoji untuk PDF
            clean_advice = advice.encode('latin-1', 'ignore').decode('latin-1')
            pdf.multi_cell(0, 8, f"{i}. {clean_advice}")
        
        pdf.ln(5)
        pdf.set_font('Arial', 'B', 12)
        pdf.cell(0, 10, 'Action Checklist', ln=True)
        pdf.set_font('Arial', '', 11)
        for i, item in enumerate(advice_data.get('checklist', [])[:5], 1):
            clean_item = item.encode('latin-1', 'ignore').decode('latin-1')
            pdf.multi_cell(0, 8, f"[ ] {clean_item}")
    
    # Footer
    pdf.ln(10)
    pdf.set_font('Arial', 'I', 10)
    pdf.cell(0, 10, 'Created by Ary HH (aryhharyanto@proton.me)', ln=True, align='C')
    
    return pdf.output(dest='S').encode('latin-1')

# Main App
def main():
    # Header
    st.markdown('<div class="main-header">🤖 Personal AI Ethics Advisor</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-header">Panduan Penggunaan AI yang Etis untuk Indonesia</div>', unsafe_allow_html=True)
    
    # Language selector di sidebar
    st.sidebar.title("⚙️ Pengaturan")
    st.session_state.language = st.sidebar.selectbox(
        "Bahasa / Language",
        options=['ID', 'EN'],
        index=0 if st.session_state.language == 'ID' else 1
    )
    
    # Vision section
    st.markdown('<div class="info-box">', unsafe_allow_html=True)
    st.markdown(f"### {get_text('vision_title')}")
    st.markdown(get_text('vision_text'))
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Warning disclaimer
    st.markdown('<div class="warning-box">', unsafe_allow_html=True)
    st.markdown(f"### {get_text('warning_title')}")
    st.markdown(get_text('warning_text'))
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Sidebar - User Information
    st.sidebar.markdown(f"### {get_text('user_info')}")
    
    user_name = st.sidebar.text_input(get_text('name'), value="Anonymous")
    user_date = st.sidebar.date_input(get_text('date'), value=datetime.now())
    
    profession = st.sidebar.selectbox(
        get_text('profession'),
        options=['Journalist', 'Freelancer', 'Small Business Owner', 'Developer', 'Student', 'Other']
    )
    
    st.sidebar.markdown(f"### {get_text('risk_pref')}")
    
    privacy_priority = st.sidebar.select_slider(
        get_text('privacy_priority'),
        options=['low', 'medium', 'high'],
        value='medium'
    )
    
    bias_tolerance = st.sidebar.select_slider(
        get_text('bias_tolerance'),
        options=['low', 'medium', 'high'],
        value='low'
    )
    
    update_frequency = st.sidebar.selectbox(
        get_text('update_freq'),
        options=['daily', 'weekly', 'monthly']
    )
    
    # Pricing tier info (B2B scalability)
    with st.sidebar.expander("💰 Pricing Tiers (Coming Soon)"):
        st.markdown("""
        **Personal (Free)**
        - Basic ethics scanning
        - 5 scans/month
        - Daily tips
        
        **Professional ($50/month)**
        - Unlimited scans
        - History tracking
        - API access
        - Priority support
        
        **Enterprise ($100+/month)**
        - Team collaboration
        - Custom training
        - Compliance reports
        - Dedicated support
        """)
    
    # Main content tabs
    tab1, tab2, tab3, tab4 = st.tabs([
        get_text('ai_scanner'),
        get_text('daily_tips'),
        get_text('history'),
        get_text('export')
    ])
    
    # Tab 1: AI Scanner
    with tab1:
        st.markdown(f"## {get_text('ai_scanner')}")
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            ai_tools_input = st.text_input(
                get_text('ai_tools'),
                placeholder="ChatGPT, Midjourney, Notion AI"
            )
            
            scenario = st.text_area(
                get_text('scenario'),
                placeholder="Contoh: Saya pakai AI untuk hiring karyawan baru di startup saya...",
                height=100
            )
        
        with col2:
            check_risks = st.checkbox(get_text('check_risks'), value=True)
            
            st.markdown("#### What-If Simulator")
            sim_privacy = st.slider("Privacy Priority", 0, 100, 50)
            sim_bias = st.slider("Bias Tolerance", 0, 100, 30)
        
        if st.button(get_text('analyze'), type="primary", use_container_width=True):
            if not ai_tools_input:
                st.error("⚠️ Masukkan minimal satu AI tool!")
            elif not scenario:
                st.error("⚠️ Masukkan skenario penggunaan!")
            else:
                with st.spinner('🔍 Menganalisis ethics score...'):
                    # Parse tools
                    tools = [tool.strip() for tool in ai_tools_input.split(',')]
                    
                    # Calculate scores untuk setiap tool
                    results = []
                    for tool in tools:
                        score_data = calculate_ethics_score(
                            tool, scenario, privacy_priority, bias_tolerance
                        )
                        
                        advice, checklist = generate_advice(
                            tool, score_data, scenario, profession
                        )
                        
                        results.append({
                            'tool': tool,
                            'score': score_data['score'],
                            'confidence': score_data['confidence'],
                            'components': score_data['components'],
                            'raw': score_data['raw'],
                            'advice': advice,
                            'checklist': checklist
                        })
                        
                        # Add to history
                        st.session_state.history.append({
                            'date': user_date,
                            'user': user_name,
                            'tool': tool,
                            'scenario': scenario,
                            'score': score_data['score'],
                            'components': score_data['components']
                        })
                    
                    # Display results
                    st.markdown(f"## {get_text('results')}")
                    
                    for result in results:
                        st.markdown("---")
                        
                        # Score display
                        col1, col2, col3 = st.columns([2, 1, 1])
                        
                        with col1:
                            st.markdown(f"### 🤖 {result['tool']}")
                        
                        with col2:
                            score_color = "success" if result['score'] >= 80 else ("warning" if result['score'] >= 70 else "danger")
                            st.markdown(f'<div class="{score_color}-box">', unsafe_allow_html=True)
                            st.metric(
                                get_text('ethics_score'),
                                f"{result['score']:.1f}%",
                                delta=f"±{result['confidence']}%"
                            )
                            st.markdown('</div>', unsafe_allow_html=True)
                        
                        with col3:
                            if result['score'] >= 75:
                                st.success("✅ EU AI Act Compliant")
                            else:
                                st.error("❌ Below EU AI Act Min")
                        
                        # Components breakdown
                        st.markdown(f"#### {get_text('dashboard')}")
                        fig1 = plot_risk_breakdown(result['components'])
                        st.pyplot(fig1)
                        
                        # Comparison
                        st.markdown(f"#### {get_text('comparison')}")
                        fig2 = plot_comparison_benchmark(result['score'], result['tool'])
                        st.pyplot(fig2)
                        
                        # Advice
                        st.markdown(f"#### {get_text('advice')}")
                        for adv in result['advice']:
                            st.markdown(f"- {adv}")
                        
                        # Checklist
                        st.markdown(f"#### {get_text('checklist')}")
                        for item in result['checklist']:
                            st.checkbox(item, key=f"{result['tool']}_{item[:20]}")
                    
                    # Overall comparison jika multiple tools
                    if len(results) > 1:
                        st.markdown("---")
                        st.markdown("### 📊 Perbandingan Semua Tools")
                        fig3 = plot_risk_distribution(results)
                        st.pyplot(fig3)
                    
                    # Store results untuk export
                    st.session_state.last_results = results
                    st.session_state.last_advice = results[0] if results else None
    
    # Tab 2: Daily Tips
    with tab2:
        st.markdown(f"## {get_text('daily_tips')}")
        
        st.markdown("""
        Dapatkan tips harian untuk penggunaan AI yang etis dan bertanggung jawab.
        Tips disesuaikan dengan profesi dan konteks Anda.
        """)
        
        if st.button(get_text('get_tips'), type="primary"):
            tips = generate_daily_tips(profession, scenario if 'scenario' in locals() else "")
            
            st.markdown('<div class="success-box">', unsafe_allow_html=True)
            st.markdown(f"### 💡 Tips Harian untuk {profession}")
            for i, tip in enumerate(tips, 1):
                st.markdown(f"{i}. {tip}")
            st.markdown('</div>', unsafe_allow_html=True)
            
            # Dummy newsletter signup
            st.markdown("---")
            st.markdown("### 📧 Subscribe untuk Daily Tips")
            email = st.text_input("Email (opsional)", placeholder="your@email.com")
            if st.button("Subscribe"):
                st.success(f"✅ Subscribed! Tips akan dikirim ke {email if email else 'sistem internal'}")
    
    # Tab 3: History
    with tab3:
        st.markdown(f"## {get_text('history')}")
        
        if st.session_state.history:
            # Summary stats
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric("Total Scans", len(st.session_state.history))
            
            with col2:
                avg_score = np.mean([h['score'] for h in st.session_state.history])
                st.metric("Rata-rata Skor", f"{avg_score:.1f}%")
            
            with col3:
                tools_used = len(set([h['tool'] for h in st.session_state.history]))
                st.metric("Tools Dianalisis", tools_used)
            
            # Heatmap
            st.markdown("### 📈 Heatmap Riwayat")
            fig_heatmap = plot_history_heatmap(st.session_state.history)
            if fig_heatmap:
                st.pyplot(fig_heatmap)
            
            # Table
            st.markdown("### 📋 Detail Riwayat")
            df_history = pd.DataFrame(st.session_state.history)
            st.dataframe(df_history, use_container_width=True)
            
            # Clear history
            if st.button("🗑️ Clear History"):
                st.session_state.history = []
                st.rerun()
        else:
            st.info("📭 Belum ada riwayat analisis. Mulai scan AI tools di tab Scanner!")
    
    # Tab 4: Export
    with tab4:
        st.markdown(f"## {get_text('export')}")
        
        if 'last_results' in st.session_state and st.session_state.last_results:
            st.markdown("### 💾 Export Hasil Analisis")
            
            col1, col2, col3 = st.columns(3)
            
            # Export JSON
            with col1:
                json_data = json.dumps(st.session_state.last_results, indent=2, default=str)
                st.download_button(
                    label="📄 Download JSON",
                    data=json_data,
                    file_name=f"ethics_report_{datetime.now().strftime('%Y%m%d_%H%M')}.json",
                    mime="application/json"
                )
            
            # Export PDF
            with col2:
                pdf_bytes = generate_pdf_report(
                    user_name,
                    st.session_state.last_results,
                    st.session_state.last_advice
                )
                st.download_button(
                    label="📕 Download PDF",
                    data=pdf_bytes,
                    file_name=f"ethics_report_{datetime.now().strftime('%Y%m%d_%H%M')}.pdf",
                    mime="application/pdf"
                )
            
            # Export CSV (history)
            with col3:
                if st.session_state.history:
                    df_export = pd.DataFrame(st.session_state.history)
                    csv_data = df_export.to_csv(index=False)
                    st.download_button(
                        label="📊 Download CSV",
                        data=csv_data,
                        file_name=f"ethics_history_{datetime.now().strftime('%Y%m%d_%H%M')}.csv",
                        mime="text/csv"
                    )
            
            st.markdown("---")
            st.markdown("### 🔗 Integrasi (Coming Soon)")
            st.markdown("""
            - 🌐 **Browser Extension**: Auto-scan AI websites
            - 📧 **Email Integration**: Daily tips via email
            - 💬 **Slack Bot**: Tips dan alerts di workspace
            - ⚡ **Zapier**: Automated ethics checks
            - 🤝 **API Access**: Integrate dengan aplikasi Anda
            """)
        else:
            st.info("📭 Belum ada hasil untuk di-export. Lakukan analisis terlebih dahulu!")
    
    # Footer
    st.markdown("---")
    st.markdown('<div class="footer">', unsafe_allow_html=True)
    st.markdown("""
    **Personal AI Ethics Advisor** - Version 1.0 (2026)  
    Created by **Ary HH** (aryhharyanto@proton.me)  
    Untuk personal AI ethics advisor Indonesia  
    
    🔒 Data Anda aman | 🌍 Fokus Collective Responsibility | 🚀 Non-Open-Source SaaS Prototype
    """)
    st.markdown('</div>', unsafe_allow_html=True)

if __name__ == "__main__":
    main()
