# 📖 Panduan Pengguna - Personal AI Ethics Advisor

## Selamat Datang! 👋

Personal AI Ethics Advisor adalah tool yang membantu Anda menggunakan AI secara etis dan bertanggung jawab. Panduan ini akan membantu Anda memaksimalkan penggunaan tool ini.

## 🎯 Untuk Siapa Tool Ini?

✅ **Journalist** - Verifikasi fakta AI, hindari bias dalam reporting  
✅ **Freelancer** - Gunakan AI safely untuk project klien  
✅ **Small Business Owner** - AI untuk operasional tanpa risiko privasi  
✅ **Developer** - Ethical AI integration dalam aplikasi  
✅ **Students** - Belajar penggunaan AI yang bertanggung jawab  
✅ **Anyone** - Yang peduli dengan etika AI!

## 🚀 Quick Start (5 Menit)

### Langkah 1: Buka Aplikasi
```bash
streamlit run app.py
```
Browser akan otomatis terbuka di `http://localhost:8501`

### Langkah 2: Isi Profil
Di **sidebar kiri**, masukkan:
- ✏️ Nama Anda (atau tetap Anonymous)
- 📅 Tanggal hari ini (auto-filled)
- 👔 Profesi Anda
- 🔒 Prioritas Privacy (low/medium/high)
- ⚖️ Toleransi Bias (low/medium/high)

### Langkah 3: Scan AI Tools
Di tab **🔍 AI App Scanner**:
1. Masukkan AI tools yang Anda gunakan (contoh: `ChatGPT, Midjourney`)
2. Jelaskan skenario penggunaan (contoh: "Saya pakai AI untuk desain marketing")
3. Klik **"Analisis Sekarang"**

### Langkah 4: Lihat Hasil
Anda akan mendapat:
- 📊 **Ethics Score** (target: >75%)
- 💡 **Saran Personal** untuk improve
- ✅ **Checklist** tindakan konkret
- 📈 **Visual Dashboard** breakdown risiko

### Langkah 5: Export (Opsional)
Di tab **💾 Export**, download:
- 📕 PDF Report (untuk dokumentasi)
- 📄 JSON (untuk integrasi)
- 📊 CSV (untuk analisis Excel)

## 📚 Fitur Detail

### 1️⃣ AI App Scanner - Analisis Mendalam

#### Input Yang Bisa Anda Masukkan:
```
AI Tools: ChatGPT, Midjourney, Notion AI, GitHub Copilot
Scenario: Saya pakai AI untuk hiring karyawan baru. 
          AI screening CV awal, tapi keputusan akhir tetap manual.
```

#### Apa Yang Dianalisis:
1. **Bias Risk** 🎯
   - Apakah AI tools ini punya track record bias?
   - Apakah skenario Anda berisiko (hiring = high risk)
   - Contoh: "Midjourney untuk hiring photo → 25% bias risk"

2. **Privacy Compliance** 🔒
   - Apakah tool ini GDPR-compliant?
   - Apakah data Anda dishare untuk training?
   - Contoh: "ChatGPT free version → privacy risk 30%"

3. **Misinformation Risk** 📰
   - Apakah AI tools ini prone to hallucination?
   - Apakah skenario Anda critical (medical, legal)?
   - Contoh: "ChatGPT untuk medical advice → 25% misinfo risk"

4. **Humane Factor** 🤝
   - Apakah penggunaan Anda inclusif?
   - Apakah ada collective responsibility concern?
   - Contoh: "Hiring dengan diverse perspectives → 80% humane"

#### Cara Membaca Skor:
```
✅ 80-100%: Excellent! Keep up the good practices
⚠️ 70-79%:  Good, tapi ada room for improvement
🚨 <70%:    Warning! Perlu action segera
```

### 2️⃣ Saran Personal - Actionable Advice

Tool ini tidak hanya kasih skor, tapi juga **konkret advice**:

#### Contoh Saran untuk Bias Risk:
```
⚠️ Risiko Bias: Terdeteksi potensi bias 22%.
💡 Saran: 
   - Gunakan prompt yang lebih inklusif
   - Hindari stereotip dalam input
   - Validasi output dengan diverse perspectives

📈 Potensi Improvement: 
   Tambahkan sumber beragam untuk kurangi bias hingga 11%
```

#### Contoh Checklist:
```
[ ] Review prompt untuk memastikan tidak ada bias implisit
[ ] Validasi output AI dengan minimal 2 orang dari latar belakang berbeda
[ ] Dokumentasikan keputusan AI untuk audit
[ ] Enable 2FA di akun AI
[ ] Review dan batasi data sharing permissions
```

### 3️⃣ Daily Tips - Edukasi Berkelanjutan

**Cara Pakai:**
1. Pergi ke tab **💡 Daily Tips**
2. Klik **"Dapatkan Tips"**
3. Baca 3 tips yang disesuaikan dengan profesi Anda

**Contoh Tips untuk Journalist:**
```
📰 Verifikasi fakta dari AI dengan minimal 2 sumber 
   independen sebelum publikasi.

🔍 Gunakan AI untuk riset awal, tapi jangan skip 
   investigasi manual untuk deep reporting.

⚖️ Hindari bias AI dengan diversifikasi sumber dan 
   cross-check dengan human sources.
```

**Future Feature:** Subscribe untuk dapat tips via email/Slack setiap hari!

### 4️⃣ History Tracker - Self-Audit

**Untuk Apa:**
- Track progress penggunaan AI Anda
- Lihat trend: apakah ethics score meningkat?
- Self-audit untuk compliance reporting

**Cara Pakai:**
1. Setiap kali Anda scan, otomatis masuk history
2. Pergi ke tab **📜 History**
3. Lihat:
   - 📊 Summary stats (total scans, avg score, tools used)
   - 🔥 Heatmap riwayat (visual color-coded)
   - 📋 Detail table (sortable, filterable)

**Tips:**
- Scan regular (misal weekly) untuk track improvement
- Jika skor turun, review checklist yang belum dilakukan
- Export CSV untuk analisis lanjutan di Excel

### 5️⃣ Visual Dashboard - Insights at a Glance

**4 Jenis Visualisasi:**

1. **Bar Chart - Breakdown Komponen**
   - Lihat mana komponen yang rendah (privacy? bias? misinfo? humane?)
   - Focus improvement di area merah

2. **Pie Chart - Distribusi Risiko**
   - Compare multiple tools sekaligus
   - Hijau = safe, kuning = warning, merah = danger

3. **Comparison Chart - Benchmark**
   - Bandingkan skor Anda vs rata-rata (75%)
   - Bandingkan vs EU AI Act minimum (75%)

4. **Heatmap - History Trend**
   - Lihat evolution skor over time
   - Identify tools yang consistently low score

### 6️⃣ Export & Integration - Portability

**3 Format Export:**

1. **PDF Report** 📕
   - Professional format untuk dokumentasi
   - Include: score, breakdown, advice, checklist
   - Bisa print atau share ke stakeholder

2. **JSON Data** 📄
   - Raw data untuk integrasi programmatic
   - Cocok untuk developer/API integration
   - Schema lengkap dengan metadata

3. **CSV History** 📊
   - Tabular format untuk Excel analysis
   - Columns: date, user, tool, scenario, score, components
   - Sortable, filterable, pivot-able

**Future Integration (Coming Soon):**
- 🌐 Browser extension (auto-scan AI websites)
- 📧 Email integration (daily tips, alerts)
- 💬 Slack bot (workspace notifications)
- ⚡ Zapier (automated workflows)
- 🔌 REST API (untuk developers)

## 🎓 Use Cases Real-World

### Use Case 1: Journalist Fact-Checking
```
Problem: Saya journalist, sering pakai ChatGPT untuk riset. 
         Takut salah info.

Solution:
1. Scan ChatGPT dengan scenario "research for news article"
2. Lihat misinfo risk score
3. Follow checklist:
   - Cross-check dengan 2+ sumber independen
   - Catat sumber informasi AI
   - Jangan andalkan AI untuk fakta kritis
4. Subscribe daily tips untuk best practices
```

### Use Case 2: Startup Hiring with AI
```
Problem: Small business, pakai AI screening CV untuk hemat waktu.
         Khawatir bias gender/etnis.

Solution:
1. Scan AI tools (misal "HireVue, ChatGPT")
2. Scenario: "AI screening candidates for engineering role"
3. Lihat bias score - jika >20%, red flag!
4. Follow advice:
   - Pastikan AI tidak filter by nama/gender
   - Review recommendations dengan diverse hiring committee
   - Dokumentasi untuk audit
5. Track di history - pastikan bias turun over time
```

### Use Case 3: Freelancer Client Work
```
Problem: Freelance designer, pakai Midjourney/ChatGPT.
         Client tanya apakah data mereka aman.

Solution:
1. Scan tools dengan scenario "client project design"
2. Lihat privacy compliance score
3. Share PDF report ke client sebagai transparansi
4. Implement checklist:
   - Enable 2FA
   - Review privacy policy tools
   - Gunakan VPN untuk sensitive data
5. Monthly scan untuk re-verify compliance
```

### Use Case 4: Developer Ethical AI Integration
```
Problem: Developer, mau integrate AI di app.
         Butuh ensure ethics compliance.

Solution:
1. Scan API yang akan digunakan (OpenAI, Hugging Face)
2. Multiple scenarios: "chatbot", "content moderation", dll.
3. Compare ethics scores - pilih yang highest
4. Export JSON untuk documentation
5. Setup automated check via future API integration
```

## ⚙️ Tips & Best Practices

### 🎯 Maksimalkan Accuracy Skor

1. **Jelas di Scenario**
   - ❌ Bad: "Pakai AI untuk kerja"
   - ✅ Good: "Pakai ChatGPT untuk drafting email marketing campaign ke existing customers, tidak include sensitive data"

2. **Update Privacy Preferences**
   - Jika handle sensitive data → set privacy_priority = high
   - Adjust bias_tolerance sesuai context
   - Lebih strict = more accurate untuk high-stakes decisions

3. **Regular Scan**
   - Tools update → compliance bisa berubah
   - Scan ulang setiap 1-3 bulan
   - Track di history untuk compare

### 📊 Interpretasi Hasil

**Jika Skor Rendah (<70%):**
1. ❗ Jangan panic, tapi take it seriously
2. 🔍 Lihat component mana yang rendah
3. ✅ Focus on checklist dengan impact terbesar
4. 📈 Re-scan setelah implement fixes
5. 📞 Jika still low, consider alternative tools

**Jika Skor Tinggi (>80%):**
1. 🎉 Great job! Tapi don't be complacent
2. 🔄 Tetap monitoring berkala
3. 📚 Share best practices ke komunitas
4. 💡 Get daily tips untuk maintain excellence

### 🚨 Red Flags to Watch

Immediately take action jika:
- ❌ Bias prob >25% untuk high-stakes (hiring, lending)
- ❌ Privacy compliance <65% untuk sensitive data
- ❌ Misinfo risk >20% untuk critical decisions (medical, legal)
- ❌ Multiple tools consistently scoring <70%

### 🔒 Privacy Best Practices

1. **Never Share:**
   - Passwords, API keys
   - Personal health records
   - Financial account numbers
   - Private client data tanpa consent

2. **Always:**
   - Enable 2FA
   - Review permissions regularly
   - Use VPN untuk sensitive sessions
   - Read privacy policies (at least summary)

3. **Consider:**
   - Self-hosted AI tools untuk ultra-sensitive data
   - On-premise solutions untuk GDPR strict compliance
   - Legal review untuk high-risk use cases

## 🆘 Troubleshooting

### Problem: Skor tidak akurat
**Solution:**
- Pastikan scenario dijelaskan detail
- Check privacy preferences sudah sesuai
- Skor adalah estimasi ±10%, bukan absolut
- Untuk critical decisions, konsultasi expert

### Problem: Tidak ada hasil setelah klik "Analisis"
**Solution:**
- Refresh page
- Check input tidak kosong
- Pastikan tools dipisah koma (ChatGPT, Midjourney)
- Clear browser cache

### Problem: Export PDF error
**Solution:**
- Pastikan sudah scan minimal 1 tool
- Check disk space
- Jika emoji issue, PDF akan auto-clean special chars

### Problem: History kosong setelah reload
**Solution:**
- History saat ini in-memory only (MVP)
- Akan reset setelah close browser
- Export CSV untuk backup permanent
- Future: database persistence

## 📞 Bantuan & Support

### Email Support
- 📧 aryhharyanto@proton.me
- ⏱️ Response: 1-3 hari kerja
- Include: screenshot, error message (jika ada)

### Feedback
Kami sangat appreciate feedback untuk improve tool ini:
- ✅ What's working well
- ❌ What needs improvement
- 💡 Feature requests
- 🐛 Bug reports

### Community (Coming Soon)
- 💬 Forum diskusi ethics AI
- 📚 Knowledge base & FAQs
- 🎓 Training materials
- 🤝 Best practices sharing

## 🔮 What's Next?

### Coming Soon (2026)
- ✅ Real ML models (Hugging Face integration)
- ✅ Browser extension
- ✅ Email/Slack integration
- ✅ API access untuk developers

### Your Role
- 📝 Gunakan tool secara regular
- 📧 Share feedback
- 🌟 Recommend ke kolega yang peduli ethics
- 💼 Consider upgrade ke Professional/Enterprise tier (launching soon)

---

## 🙏 Terima Kasih!

Dengan menggunakan Personal AI Ethics Advisor, Anda berkontribusi untuk ekosistem AI yang lebih etis dan bertanggung jawab di Indonesia. Setiap scan, setiap checklist yang diimplementasi, adalah langkah kecil menuju collective responsibility AI.

Mari bersama-sama membangun masa depan AI yang humane! 🤝

---

**Created by Ary HH**  
📧 aryhharyanto@proton.me  
🌍 For ethical AI in Indonesia

**Last Updated:** February 2026  
**Version:** 1.0
