# Personal AI Ethics Advisor 🤖

**Version:** 1.0 (2026)  
**Author:** Ary HH (aryhharyanto@proton.me)  
**Status:** Non-Open-Source SaaS Prototype

## 📋 Deskripsi

Personal AI Ethics Advisor adalah web app/SaaS prototype untuk membantu individu, freelancer, dan small business owner di Indonesia dalam menggunakan AI secara etis. Tool ini membantu:

- ✅ Scan AI tools (ChatGPT, Midjourney, dll.) untuk risiko privacy & bias
- 📊 Analisis ethics score berdasarkan EU AI Act & GDPR framework
- 💡 Generate saran personal untuk penggunaan AI yang lebih aman
- 📈 Track history penggunaan AI dengan visual dashboard
- 🌍 Fokus pada collective responsibility dan humane AI

## 🎯 Visi

Di 2026, awareness etika AI semakin tinggi. Tool ini bertujuan mencegah risiko privasi, bias, misinformasi, dan penalti reputasi dari penggunaan AI yang tidak bertanggung jawab. Dengan fokus pada collective responsibility, kami ingin membangun ekosistem AI yang lebih humane di Indonesia.

## ✨ Fitur Utama

### 1. AI App Scanner 🔍
- Input list AI tools yang digunakan
- Analisis risiko privacy, bias, misinformasi, dan humane factor
- Ethics score dengan confidence interval (±10%)
- Perbandingan dengan benchmark EU AI Act (min 75%)

### 2. Advice Generator 💡
- Saran personal berdasarkan profesi dan skenario
- Actionable checklist untuk improve ethics score
- Estimasi improvement potensial (misal: "Tambah sumber beragam untuk kurangi bias 15%")

### 3. Daily Tips 📰
- Newsletter-style guidance untuk humane AI
- Tips disesuaikan dengan profesi (journalist, freelancer, business owner, dll.)
- Dummy email/Slack integration (coming soon)

### 4. History Tracker 📜
- Log semua analisis AI tools
- Visual heatmap riwayat skor
- Self-audit dengan aggregate statistics

### 5. Visual Dashboard 📊
- Bar chart breakdown komponen (privacy, bias, misinfo, humane)
- Pie chart distribusi risiko per tool
- Comparison dengan benchmark EU AI Act
- Heatmap history log

### 6. Export & Integration 💾
- Download hasil ke PDF/JSON/CSV
- Future: API access, browser extension, Zapier integration
- B2B scalability: community forum, team training

## 🧮 Metodologi

### Ethics Score Formula
```
Ethics Score = Avg(
  (1 - Bias Prob) × 30% +
  Privacy Compliance × 30% +
  (1 - Misinfo Match) × 20% +
  Humane Factor × 20%
) × 100%
```

### Komponen Perhitungan

1. **Bias Probability (0-1)**
   - Simulasi Hugging Face toxicity/bias model
   - Rule-based untuk tool & scenario risk
   - Contoh: hiring scenario → +15% bias risk

2. **Privacy Compliance (0-1)**
   - GDPR compliance check
   - Data sharing assessment
   - Tool privacy policy review

3. **Misinfo Risk (0-1)**
   - LLM hallucination potential
   - Critical scenario flagging (medical, legal, financial)

4. **Humane Factor (0-1)**
   - Sentiment analysis untuk fairness & inclusivity
   - VADER-style scoring untuk collective responsibility

### Benchmark
- **EU AI Act 2026**: Minimum 75% ethics score
- **Warning Threshold**: 70%
- **High Risk**: < 70%

## 🚀 Cara Menggunakan

### Install Dependencies
```bash
pip install streamlit pandas numpy matplotlib fpdf pillow openpyxl
```

### Run Locally
```bash
streamlit run app.py
```

Aplikasi akan terbuka di browser di `http://localhost:8501`

### Deploy ke Cloud
```bash
# Streamlit Cloud (gratis)
# 1. Push ke GitHub repository
# 2. Connect ke streamlit.io
# 3. Deploy!

# Atau Heroku, AWS, GCP, dll.
```

## 📱 Cara Pakai

1. **Atur Profil Pengguna**
   - Masukkan nama (default: Anonymous)
   - Pilih profesi (journalist, freelancer, dll.)
   - Set privacy priority & bias tolerance

2. **Scan AI Tools**
   - Input AI tools yang digunakan (misal: ChatGPT, Midjourney)
   - Jelaskan skenario penggunaan
   - Klik "Analisis Sekarang"

3. **Review Hasil**
   - Lihat ethics score (target: >75%)
   - Baca saran personal & checklist
   - Cek visual dashboard untuk breakdown

4. **Track History**
   - Semua scan disimpan di history
   - Lihat heatmap progress
   - Export untuk audit

5. **Export Hasil**
   - Download PDF report
   - Export JSON untuk integrasi
   - CSV untuk analisis Excel

## 🎨 Screenshot

```
┌─────────────────────────────────────────┐
│  🤖 Personal AI Ethics Advisor          │
│  Panduan Penggunaan AI yang Etis        │
├─────────────────────────────────────────┤
│  Vision: Collective Responsibility AI   │
│  ⚠️ Disclaimer: Estimasi kasar, bukan  │
│     pengganti konsultasi profesional    │
├─────────────────────────────────────────┤
│  AI Scanner | Daily Tips | History      │
│                                          │
│  Input: ChatGPT, Midjourney             │
│  Scenario: Hiring karyawan startup      │
│                                          │
│  [Analisis Sekarang]                    │
│                                          │
│  Results:                                │
│  ✅ ChatGPT: 78.5% (±10%)               │
│     Privacy: 75% | Bias: 80%            │
│     Misinfo: 82% | Humane: 77%          │
│                                          │
│  📊 [Bar Chart Breakdown]               │
│  📈 [Comparison vs EU AI Act]           │
│                                          │
│  💡 Advice:                             │
│  - Enable 2FA untuk security            │
│  - Review prompt untuk bias             │
│  - Validasi output dengan diverse team  │
└─────────────────────────────────────────┘
```

## 🔮 Roadmap (Future Features)

### Phase 1 (Q1 2026) - Current
- ✅ Basic ethics scoring
- ✅ Visual dashboard
- ✅ PDF/JSON/CSV export
- ✅ History tracking

### Phase 2 (Q2 2026)
- 🔄 Real Hugging Face API integration untuk bias detection
- 🔄 Browser extension (auto-scan AI websites)
- 🔄 Email/Slack daily tips automation
- 🔄 Zapier integration

### Phase 3 (Q3 2026) - B2B Scale
- 🔄 API access untuk developers
- 🔄 Team collaboration features
- 🔄 Custom training untuk karyawan
- 🔄 Community forum
- 🔄 Pricing tiers: Personal (free), Pro ($50/month), Enterprise ($100+/month)

### Phase 4 (Q4 2026)
- 🔄 Automated compliance reports
- 🔄 Crowd-sourced ethics database
- 🔄 Multi-language support (EN, ID, +more)
- 🔄 Mobile app (iOS/Android)

## 💰 Pricing Model (Coming Soon)

| Tier | Price | Features |
|------|-------|----------|
| **Personal** | Free | 5 scans/month, Basic tips, History (30 days) |
| **Professional** | $50/month | Unlimited scans, API access, Priority support, History (1 year) |
| **Enterprise** | $100+/month | Team collaboration, Custom training, Compliance reports, Dedicated support |

## 🔒 Privacy & Security

- ✅ Data pribadi tidak dibagikan dengan pihak ketiga
- ✅ Tidak ada tracking untuk iklan
- ✅ Semua perhitungan dilakukan secara lokal (no external API call saat ini)
- ✅ Future: anonymized aggregate data untuk research (opt-in)

## 🧑‍💻 Technical Stack

- **Frontend**: Streamlit (Python)
- **Visualization**: Matplotlib
- **Data Processing**: Pandas, NumPy
- **PDF Export**: FPDF
- **Future**: Hugging Face Transformers, NLTK, VADER Sentiment

## 📄 Lisensi

**Non-Open-Source**  
© 2026 Ary HH. All rights reserved.

Tool ini adalah SaaS prototype untuk personal/commercial use. Tidak untuk redistribusi atau modifikasi tanpa izin.

## 📧 Kontak

**Author:** Ary HH  
**Email:** aryhharyanto@proton.me  
**Purpose:** Personal AI Ethics Advisor untuk Indonesia

---

## ⚠️ Important Notes

1. **Bukan Pengganti Konsultasi Profesional**
   - Tool ini memberikan estimasi berdasarkan framework umum
   - Untuk keputusan kritis, konsultasikan dengan ethics expert atau legal counsel

2. **Accuracy Disclaimer**
   - Skor adalah estimasi dengan ±10% confidence interval
   - Berdasarkan rule-based system, bukan real AI model (untuk MVP)
   - Future version akan integrate real Hugging Face models

3. **Data Collection**
   - Saat ini: NO data collection
   - Future: Anonymized aggregate usage data (opt-in) untuk insights

4. **Non-Collaborative**
   - Bukan open-source project
   - Tidak menerima contributions
   - Feedback via email welcome: aryhharyanto@proton.me

## 🙏 Credits

- Framework: EU AI Act & GDPR 2023-2026
- Inspiration: Hugging Face Ethics, Partnership on AI
- Built with: Streamlit, Python, love for humane tech ❤️

---

**Last Updated:** February 2026  
**Version:** 1.0  
**Status:** MVP/Prototype - Active Development
