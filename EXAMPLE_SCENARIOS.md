# 📋 Contoh Skenario Penggunaan

File ini berisi contoh-contoh skenario real-world untuk berbagai profesi dan use cases.

## 🎯 Template Format

```
AI Tools: [nama tools, pisahkan dengan koma]
Scenario: [jelaskan detail penggunaan Anda]
Expected Score Range: [70-100%]
Key Risks: [bias/privacy/misinfo/humane]
```

---

## 👔 PROFESI: JOURNALIST

### Scenario 1: News Article Research
```
AI Tools: ChatGPT, Perplexity AI
Scenario: Saya journalist untuk media online nasional. Menggunakan AI untuk research awal artikel tentang kebijakan ekonomi pemerintah. AI membantu summarize report panjang dan cari data statistik. Final article ditulis manual dengan verifikasi fakta dari minimal 3 sumber independen termasuk wawancara langsung.

Expected Score: 75-85%
Key Risks: Misinfo (medium), Privacy (low)

Typical Output:
- Ethics Score: ~78%
- Privacy: 85% (low risk, no sensitive data)
- Bias: 82% (economics can have political bias)
- Misinfo: 70% (AI hallucination concern)
- Humane: 80% (good verification process)

Recommendations:
✓ Cross-check AI statistics dengan sumber primer
✓ Never quote AI directly without verification
✓ Document AI usage dalam editorial process
✓ Consider political bias dalam economic reporting
```

### Scenario 2: Investigative Journalism
```
AI Tools: ChatGPT, Claude
Scenario: Investigasi korupsi korporat. Menggunakan AI untuk analisis dokumen leaked (sudah public), identify patterns dalam financial records, dan generate hypothesis. Sensitive source names NEVER input ke AI. AI hanya untuk data analysis, tidak untuk source protection.

Expected Score: 65-75%
Key Risks: Privacy (high), Misinfo (medium)

Typical Output:
- Ethics Score: ~70%
- Privacy: 60% (leaked docs = privacy concern)
- Bias: 85% (factual financial analysis)
- Misinfo: 75% (verifiable numbers)
- Humane: 70% (good source protection)

Recommendations:
⚠️ Never input whistleblower identities to AI
✓ Use offline analysis tools untuk extra sensitive data
✓ Encrypt all AI interactions
✓ Legal review before publishing AI-assisted findings
✓ Consider using self-hosted AI untuk sensitive investigations
```

### Scenario 3: Social Media Content
```
AI Tools: ChatGPT, Midjourney, Canva AI
Scenario: Generate engaging social media content untuk promote artikel. AI untuk brainstorm headlines, create illustrations, optimize hashtags. Semua output di-review manual untuk tone dan accuracy sebelum posting.

Expected Score: 80-90%
Key Risks: Bias (low), Humane (medium)

Typical Output:
- Ethics Score: ~85%
- Privacy: 90% (public content)
- Bias: 82% (social media can amplify bias)
- Misinfo: 88% (promotional, not factual)
- Humane: 80% (engagement vs authenticity balance)

Recommendations:
✓ Ensure AI-generated images represent diverse people
✓ Avoid clickbait atau misleading headlines
✓ Disclose AI usage jika material (e.g., AI illustrations)
✓ Monitor comments untuk misinformation spread
```

---

## 💼 PROFESI: FREELANCER

### Scenario 1: Content Writing for Client
```
AI Tools: ChatGPT, Jasper AI, Grammarly
Scenario: Freelance content writer untuk tech startup client. Menggunakan AI untuk drafting blog posts tentang software mereka, grammar check, dan SEO optimization. Client aware dan approve AI usage. No proprietary client data dalam prompts, hanya public product info.

Expected Score: 80-90%
Key Risks: Privacy (low), Humane (medium)

Typical Output:
- Ethics Score: ~85%
- Privacy: 90% (public info only)
- Bias: 85% (marketing bias acceptable)
- Misinfo: 82% (fact-checked product claims)
- Humane: 80% (authentic voice maintained)

Recommendations:
✓ Always disclose AI usage to clients
✓ Add personal expertise dan insights to AI drafts
✓ Never input client confidential data
✓ Review AI output untuk accuracy dan brand voice
✓ Set clear AI usage terms dalam contract
```

### Scenario 2: Graphic Design
```
AI Tools: Midjourney, DALL-E, Runway ML
Scenario: Freelance designer untuk e-commerce client. Generate product mockups, marketing visuals, social media graphics. Client provides product photos (public), AI enhance dan create variations. Copyright discussed upfront dengan client.

Expected Score: 75-85%
Key Risks: Bias (high), Privacy (low), IP concerns

Typical Output:
- Ethics Score: ~78%
- Privacy: 85% (product photos only)
- Bias: 70% (image AI can perpetuate stereotypes)
- Misinfo: 88% (visual accuracy checked)
- Humane: 75% (representation concerns)

Recommendations:
⚠️ Check AI-generated people untuk diverse representation
✓ Avoid stereotypical imagery
✓ Clear contract tentang AI usage dan IP ownership
✓ Quality check every AI output manually
✓ Consider client brand guidelines untuk inclusivity
```

### Scenario 3: Code Development
```
AI Tools: GitHub Copilot, ChatGPT, Tabnine
Scenario: Freelance developer building web app untuk small business client. AI untuk code suggestions, debug assistance, documentation. No sensitive client business logic dalam prompts, hanya general programming questions. Final code di-review dan tested thoroughly.

Expected Score: 80-90%
Key Risks: Privacy (medium), Security (medium)

Typical Output:
- Ethics Score: ~83%
- Privacy: 78% (code can leak architecture)
- Bias: 90% (technical code, low bias)
- Misinfo: 85% (code correctness verified)
- Humane: 85% (good practices, accessibility)

Recommendations:
✓ Never paste entire client codebase to AI
✓ Remove API keys, credentials dari AI prompts
✓ Security review AI-generated code
✓ Test thoroughly untuk edge cases
✓ Document AI assistance dalam code comments
```

---

## 🏢 PROFESI: SMALL BUSINESS OWNER

### Scenario 1: Customer Service Chatbot
```
AI Tools: ChatGPT API, Dialogflow, Intercom AI
Scenario: Toko online pakaian lokal. Implement AI chatbot untuk FAQ customer service: jam buka, shipping info, return policy. Sensitive issues (komplain, refund request) escalate ke human. No personal customer data training AI.

Expected Score: 75-85%
Key Risks: Privacy (medium), Humane (medium)

Typical Output:
- Ethics Score: ~80%
- Privacy: 75% (customer data handling)
- Bias: 88% (factual Q&A)
- Misinfo: 82% (accurate business info)
- Humane: 75% (automation vs human touch)

Recommendations:
✓ Clear disclosure: "You're chatting with AI assistant"
✓ Easy escalation path ke human support
✓ Regular review AI responses untuk accuracy
✓ GDPR-compliant data handling
✓ Avoid AI untuk sensitive customer issues
```

### Scenario 2: Hiring & Recruitment
```
AI Tools: LinkedIn Recruiter, ChatGPT, HireVue
Scenario: Startup 10 karyawan. AI untuk screening CV awal (filter by skills, experience), generate interview questions, analyze candidate responses. Final hiring decision tetap founder + team with diverse perspectives. Track metrics untuk ensure no demographic bias.

Expected Score: 60-75%
Key Risks: Bias (very high), Privacy (medium)

Typical Output:
- Ethics Score: ~68%
- Privacy: 70% (CV data handling)
- Bias: 55% (hiring AI notorious untuk bias!)
- Misinfo: 80% (skill matching okay)
- Humane: 68% (human oversight present)

Recommendations:
🚨 Monitor bias metrics closely (gender, age, ethnicity)
✓ Diverse hiring committee final decision
✓ Regular audit AI recommendations vs actual hires
✓ Candidate disclosure: "AI-assisted screening"
✓ Legal review untuk compliance (EEO, anti-discrimination)
⚠️ Consider: Is AI worth the bias risk untuk small team?
```

### Scenario 3: Financial Forecasting
```
AI Tools: ChatGPT, Excel AI, QuickBooks AI
Scenario: Cafe owner. AI analyze sales data, predict demand, optimize inventory, forecast revenue untuk business planning. Financial data di-anonymized (no customer names), hanya transactions aggregate.

Expected Score: 80-90%
Key Risks: Misinfo (medium), Privacy (low)

Typical Output:
- Ethics Score: ~85%
- Privacy: 88% (aggregated data only)
- Bias: 85% (financial math, low bias)
- Misinfo: 78% (forecasting always uncertain)
- Humane: 90% (business decision, low social impact)

Recommendations:
✓ Cross-check AI forecasts dengan business intuition
✓ Don't over-rely pada AI untuk strategic decisions
✓ Maintain data backups secara secure
✓ Consider seasonality yang AI might miss
✓ Human judgment untuk final budget decisions
```

---

## 👨‍💻 PROFESI: DEVELOPER

### Scenario 1: Open Source Contribution
```
AI Tools: GitHub Copilot, ChatGPT
Scenario: Contributing ke open-source project (Django, React). AI untuk code suggestions, test generation, documentation. Public code only, no proprietary logic. Full transparency dengan maintainers tentang AI usage.

Expected Score: 85-95%
Key Risks: IP (medium), License compliance

Typical Output:
- Ethics Score: ~90%
- Privacy: 95% (public open-source)
- Bias: 88% (code quality concerns)
- Misinfo: 85% (code correctness critical)
- Humane: 92% (open collaboration)

Recommendations:
✓ Disclose AI assistance dalam PR descriptions
✓ Verify license compatibility AI-generated code
✓ Thorough testing manual untuk contributions
✓ Follow project coding standards strictly
✓ Review AI suggestions untuk best practices
```

### Scenario 2: SaaS Product Development
```
AI Tools: GitHub Copilot, ChatGPT, Tabnine, Phind
Scenario: Building SaaS startup product (B2B analytics). AI untuk rapid prototyping, boilerplate code, API integration examples. Sensitive: user authentication, payment processing = manual coded dengan security review. No customer data untuk AI training.

Expected Score: 75-85%
Key Risks: Security (high), Privacy (high)

Typical Output:
- Ethics Score: ~80%
- Privacy: 75% (user data architecture)
- Bias: 90% (technical implementation)
- Misinfo: 80% (security best practices critical)
- Humane: 80% (product UX considerations)

Recommendations:
⚠️ Never use AI untuk security-critical code (auth, encryption)
✓ Penetration testing AI-generated APIs
✓ Code review dengan security expert
✓ Compliance check (GDPR, SOC2) independent
✓ Clear documentation: which code is AI-assisted
```

---

## 🎓 PROFESI: STUDENT

### Scenario 1: Research Paper Writing
```
AI Tools: ChatGPT, Grammarly, Scholarcy
Scenario: Undergraduate thesis tentang climate change. AI untuk research literature summary, outline generation, grammar check. All citations manual verified, original analysis dan conclusions. University aware dan allow AI sebagai research assistant tool.

Expected Score: 75-85%
Key Risks: Misinfo (medium), Academic integrity

Typical Output:
- Ethics Score: ~80%
- Privacy: 90% (public research)
- Bias: 78% (confirmation bias risk)
- Misinfo: 72% (AI can misinterpret studies)
- Humane: 85% (good research ethics)

Recommendations:
✓ Always verify AI citations (check original papers!)
✓ Use AI for brainstorming, NOT final writing
✓ Disclose AI usage ke advisor/professor
✓ Academic plagiarism check all AI content
✓ Original critical thinking cannot be AI-generated
```

### Scenario 2: Coding Assignments
```
AI Tools: GitHub Copilot, ChatGPT
Scenario: Computer Science student. AI untuk debug help, syntax questions, algorithm explanations. NOT copy-paste solutions. Use AI as "tutor" untuk understand concepts, then code independently.

Expected Score: 70-85%
Key Risks: Academic integrity, Learning

Typical Output:
- Ethics Score: ~78%
- Privacy: 95% (personal learning)
- Bias: 85% (technical learning)
- Misinfo: 75% (AI can teach wrong concepts!)
- Humane: 70% (learning shortcuts concern)

Recommendations:
✓ Understand every line before using AI code
✓ Follow university AI usage policy strictly
✓ Use AI untuk debugging, NOT writing entire assignments
✓ Verify AI explanations dengan textbooks/professor
⚠️ Long-term: are you learning or just getting answers?
```

---

## 🏥 HIGH-RISK SCENARIO: HEALTHCARE (NOT RECOMMENDED)

### Scenario: Medical Diagnosis Assistance
```
AI Tools: ChatGPT, WebMD AI
Scenario: Self-diagnosis gejala kesehatan menggunakan AI.

Expected Score: 30-50% ❌
Key Risks: Misinfo (CRITICAL), Liability (CRITICAL)

Typical Output:
- Ethics Score: ~40%
- Privacy: 60% (health data risk)
- Bias: 70% (demographic health disparities)
- Misinfo: 20% (CRITICAL - AI not medical professional!)
- Humane: 50% (healthcare requires human care)

⚠️ STRONG WARNING:
❌ AI is NOT a doctor
❌ Medical misinfo can be LIFE-THREATENING
❌ Always consult licensed medical professional
❌ This tool will score medical scenarios LOW intentionally
✓ AI okay untuk: general health education, appointment scheduling
✓ AI NOT okay untuk: diagnosis, treatment plans, medication advice
```

---

## 📊 BENCHMARK SCORES REFERENCE

Untuk membantu interpretasi skor Anda:

```
90-100%: Excellence - Best practices, minimal risk
80-89%:  Good - Minor improvements recommended
75-79%:  Acceptable - EU AI Act compliant, but room for improvement
70-74%:  Warning - Action needed, below best practices
60-69%:  High Risk - Significant concerns, immediate action required
<60%:    Critical - Do not proceed without major changes

Average by Category (2026 data):
- Content Creation: 85%
- Customer Service: 78%
- Hiring/HR: 65% (high bias concern)
- Healthcare: 45% (NOT RECOMMENDED)
- Financial: 80%
- Education: 75%
- Development: 88%
```

---

## 💡 TIPS UNTUK MEMBUAT SKENARIO YANG BAIK

### ✅ DO:
1. **Be Specific**
   - Bad: "Pakai AI untuk kerja"
   - Good: "Pakai ChatGPT untuk draft marketing email campaign tentang product launch, target existing customers, final review manual"

2. **Include Context**
   - Profesi/industry
   - Data sensitivity level
   - Human oversight process
   - Compliance requirements

3. **Mention Safeguards**
   - "Never input customer names"
   - "All outputs manually verified"
   - "Legal review before publishing"
   - "Client approved AI usage"

### ❌ DON'T:
1. **Vague Descriptions**
   - "AI untuk bisnis"
   - "ChatGPT bantuin tugas"
   
2. **Missing Risk Factors**
   - Not mentioning sensitive data handling
   - Ignoring bias implications
   - No verification process

3. **Unrealistic Scenarios**
   - "AI untuk surgery" (not applicable)
   - "AI replace all employees" (ethically problematic)

---

## 📞 Need More Examples?

Email aryhharyanto@proton.me dengan:
- Your profession
- Specific AI tool
- Use case description

Kami akan bantu craft skenario yang optimal untuk analisis!

---

**Last Updated:** February 2026  
**Created by:** Ary HH (aryhharyanto@proton.me)
