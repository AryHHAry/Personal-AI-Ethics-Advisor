# 🚀 Quick Start Guide

Panduan kilat untuk memulai Personal AI Ethics Advisor dalam 5 menit!

---

## ⚡ Super Quick (1 Menit)

```bash
# 1. Install dependencies
pip install streamlit pandas numpy matplotlib fpdf Pillow openpyxl

# 2. Run app
streamlit run app.py

# 3. Buka browser di http://localhost:8501
```

**Done!** 🎉

---

## 📝 Detailed Steps (5 Menit)

### Step 1: Prerequisites
Pastikan sudah install:
- Python 3.11+ ([Download](https://python.org))
- pip (biasanya sudah include dengan Python)

Cek versi:
```bash
python --version  # Should be 3.11 or higher
pip --version     # Should show pip version
```

### Step 2: Download Project
```bash
# Option A: Jika punya Git
git clone https://github.com/YOUR_USERNAME/personal-ai-ethics-advisor.git
cd personal-ai-ethics-advisor

# Option B: Jika download ZIP
# Extract ZIP file
cd personal-ai-ethics-advisor
```

### Step 3: Install Dependencies
```bash
# Recommended: Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# Install packages
pip install -r requirements.txt
```

### Step 4: Run Application
```bash
streamlit run app.py
```

Browser akan otomatis buka di: `http://localhost:8501`

### Step 5: First Scan
1. **Sidebar kiri** - Isi profil:
   - Nama: `[Your Name]`
   - Profesi: `Freelancer`
   - Privacy Priority: `high`
   - Bias Tolerance: `low`

2. **Tab AI Scanner** - Scan tool:
   - AI Tools: `ChatGPT, Midjourney`
   - Scenario: `Saya pakai AI untuk desain marketing campaign`
   - Klik **"Analisis Sekarang"**

3. **Lihat hasil**:
   - Ethics Score (target: >75%)
   - Breakdown komponen
   - Saran personal
   - Checklist tindakan

4. **Export** (optional):
   - Tab Export
   - Download PDF/JSON/CSV

**Selesai!** Anda sudah melakukan ethics scan pertama! 🎊

---

## 🎯 Common First Scans

### For Journalist
```
AI Tools: ChatGPT
Scenario: Research artikel tentang ekonomi Indonesia, verifikasi fakta dengan 2+ sumber
Expected Score: ~78%
```

### For Freelancer
```
AI Tools: ChatGPT, Midjourney
Scenario: Desain konten marketing untuk klien e-commerce
Expected Score: ~85%
```

### For Small Business
```
AI Tools: ChatGPT
Scenario: Customer service chatbot untuk FAQ toko online
Expected Score: ~80%
```

### For Developer
```
AI Tools: GitHub Copilot, ChatGPT
Scenario: Code assistance untuk web app development
Expected Score: ~83%
```

---

## 🐛 Troubleshooting

### Issue: "Command not found: streamlit"
```bash
# Solution: Install streamlit
pip install streamlit
```

### Issue: "ModuleNotFoundError"
```bash
# Solution: Install all dependencies
pip install -r requirements.txt
```

### Issue: "Port already in use"
```bash
# Solution: Use different port
streamlit run app.py --server.port=8502
```

### Issue: App tidak buka di browser
```bash
# Solution: Manual open
# Browser → http://localhost:8501
```

---

## 📚 Next Steps

Setelah berhasil run:

1. **Baca User Guide**: `USER_GUIDE_ID.md` untuk fitur lengkap
2. **Try Examples**: `EXAMPLE_SCENARIOS.md` untuk skenario real-world
3. **Deploy**: `DEPLOYMENT.md` untuk publish online
4. **Feedback**: Email aryhharyanto@proton.me

---

## 💡 Pro Tips

### Tip 1: Bookmark URL
Setelah app running, bookmark `http://localhost:8501` untuk akses cepat next time.

### Tip 2: Keep Terminal Open
Jangan close terminal saat app running. Minimize aja.

### Tip 3: Auto-Reload
Edit code → Save → Streamlit auto-reload! No need restart.

### Tip 4: Multiple Tabs
Buka multiple browser tabs untuk compare tools side-by-side.

### Tip 5: Export Early
Export hasil scan ke PDF untuk dokumentasi portfolio.

---

## 🎓 Learning Path

**Week 1:** Basic Usage
- Run app locally
- Scan 3-5 different AI tools
- Read all advice & implement checklist

**Week 2:** Deep Dive
- Try different professions
- Test various scenarios
- Compare tools side-by-side
- Build history tracking habit

**Week 3:** Advanced
- Export reports untuk audit
- Track improvement trends
- Share best practices
- Consider deployment online

**Month 2+:** Power User
- Daily scans untuk new AI tools
- Regular re-scans (quarterly)
- Community engagement
- Upgrade to Pro/Enterprise (when available)

---

## 🆘 Need Help?

### Quick Answers
1. **How to stop app?**
   - Press `Ctrl+C` di terminal

2. **How to restart app?**
   - `Ctrl+C` → `streamlit run app.py`

3. **Where is data saved?**
   - MVP: In-memory only (resets on close)
   - Future: Database persistence

4. **Can I use offline?**
   - Yes! No internet needed untuk MVP

5. **Is it free?**
   - Yes! Core features always free
   - Future: Optional Pro/Enterprise tiers

### Still Stuck?
📧 Email: aryhharyanto@proton.me

Include:
- Python version (`python --version`)
- OS (Windows/Mac/Linux)
- Error message (screenshot)
- What you tried

Response time: 1-3 hari kerja

---

## 🎉 Success Checklist

Before you start using seriously:

- [ ] App runs tanpa error
- [ ] Browser opens automatically
- [ ] First scan completed successfully
- [ ] Understand score interpretation (>75% = good)
- [ ] Read at least 5 example scenarios
- [ ] Bookmarked app URL
- [ ] Joined feedback/update email list (optional)

**All checked?** You're ready to use Personal AI Ethics Advisor productively! 🚀

---

## 🌟 Share Your Success

Berhasil pakai tool ini?
- Star di GitHub (jika public)
- Share ke kolega
- Write review/testimonial
- Recommend ke community

Setiap sharing helps build ethical AI ecosystem! 🤝

---

**Created by Ary HH**  
📧 aryhharyanto@proton.me  
🇮🇩 For ethical AI in Indonesia

**Last Updated:** February 2, 2026
