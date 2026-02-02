# Changelog

All notable changes to Personal AI Ethics Advisor will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/).

---

## [1.0.0] - 2026-02-02

### 🎉 Initial Release - MVP

#### Added
- ✅ **AI App Scanner Module**
  - Ethics score calculation dengan EU AI Act/GDPR framework
  - Multi-tool analysis (compare multiple AI tools simultaneously)
  - Component breakdown: Bias, Privacy, Misinformation, Humane Factor
  - Confidence interval (±10%) untuk uncertainty
  - Scenario-based risk assessment

- ✅ **Advice Generator**
  - Personalized recommendations based on profession
  - Actionable checklist dengan concrete steps
  - Improvement potential estimations
  - Risk-specific guidance (bias, privacy, misinfo, humane)
  - Scenario-specific advice (hiring, content creation, etc.)

- ✅ **Visual Dashboard**
  - Bar chart: Component breakdown dengan threshold lines
  - Pie chart: Risk distribution across multiple tools
  - Comparison chart: Benchmark against EU AI Act (75% minimum)
  - Heatmap: History tracking over time
  - Color-coded risk indicators (green/yellow/red)

- ✅ **History Tracker**
  - Session-based history logging
  - Summary statistics (total scans, average score, tools analyzed)
  - Visual heatmap untuk trend analysis
  - Tabular view dengan sortable columns

- ✅ **Daily Tips Module**
  - Profession-specific guidance (journalist, freelancer, business owner, etc.)
  - Newsletter-style tips untuk humane AI practices
  - Randomized selection untuk daily variation
  - Future: Email/Slack integration hooks

- ✅ **Export Functionality**
  - PDF report generation dengan formatted layout
  - JSON export untuk API integration
  - CSV export untuk Excel analysis
  - Download buttons untuk all formats

- ✅ **Multi-language Support**
  - Bahasa Indonesia (primary)
  - English (secondary)
  - Easy language switching via sidebar

- ✅ **User Preferences**
  - Privacy priority settings (low/medium/high)
  - Bias tolerance settings (low/medium/high)
  - Profession selection untuk tailored advice
  - Update frequency preferences

- ✅ **UI/UX Features**
  - Responsive design (mobile-friendly)
  - Professional color scheme dengan accessibility
  - Warning boxes untuk disclaimers
  - Success/info/danger message styling
  - Clean, modern interface

- ✅ **Documentation**
  - README.md dengan comprehensive overview
  - TECHNICAL_DOCS.md untuk developers
  - USER_GUIDE_ID.md dalam Bahasa Indonesia
  - EXAMPLE_SCENARIOS.md dengan 10+ real-world scenarios
  - DEPLOYMENT.md untuk berbagai platform
  - LICENSE.md (proprietary/non-open-source)

#### Technical Stack
- **Framework:** Streamlit 1.31.0
- **Data Processing:** Pandas 2.2.0, NumPy 1.26.3
- **Visualization:** Matplotlib 3.8.2
- **PDF Export:** FPDF 1.7.2
- **Image Processing:** Pillow 10.2.0
- **Spreadsheet:** OpenPyXL 3.1.2
- **Python:** 3.11+

#### Scoring Methodology
```
Ethics Score = (
  (1 - Bias Probability) × 30% +
  Privacy Compliance × 30% +
  (1 - Misinfo Risk) × 20% +
  Humane Factor × 20%
) × 100%
```

**Benchmarks:**
- EU AI Act Minimum: 75%
- Warning Threshold: 70%
- Best Practice Target: 80%+

#### Known Limitations (MVP)
- Rule-based calculations (not using real ML models yet)
- In-memory session state (history resets on page reload)
- Limited to ID/EN languages
- Simplified EU AI Act framework
- No real-time external API integration

---

## [Unreleased] - Future Roadmap

### Phase 2 (Q2 2026) - Planned
- 🔄 **Real ML Integration**
  - Hugging Face Transformers untuk bias detection
  - VADER sentiment analysis untuk humane factor
  - NLTK untuk misinformation checking
  - Actual toxicity/bias model scoring

- 🔄 **Browser Extension**
  - Auto-scan AI websites
  - Real-time ethics alerts
  - One-click scanning dari any webpage

- 🔄 **Email/Slack Integration**
  - Daily tips automation
  - Ethics score alerts
  - Scheduled reports

- 🔄 **Database Persistence**
  - PostgreSQL untuk permanent history
  - User accounts dengan authentication
  - Cross-session data access

### Phase 3 (Q3 2026) - B2B Features
- 🔄 **API Access**
  - RESTful API untuk developers
  - API key management
  - Rate limiting
  - Webhook support

- 🔄 **Team Collaboration**
  - Multi-user workspaces
  - Shared history dan reports
  - Role-based access control
  - Team analytics dashboard

- 🔄 **Community Features**
  - Public forum untuk best practices
  - Crowd-sourced ethics database
  - Peer review system
  - Success stories sharing

- 🔄 **Training Modules**
  - Employee AI ethics training
  - Certification programs
  - Interactive learning paths
  - Gamification elements

- 🔄 **Pricing Tiers**
  - Personal: Free (5 scans/month)
  - Professional: $50/month (unlimited scans, API access)
  - Enterprise: $100+/month (team features, custom training)

### Phase 4 (Q4 2026) - Advanced Features
- 🔄 **Compliance Automation**
  - Automated compliance reports (EU AI Act, GDPR)
  - Scheduled audits
  - Regulatory updates tracking
  - Export untuk legal review

- 🔄 **Advanced Analytics**
  - Predictive risk modeling
  - Trend forecasting
  - Benchmarking against industry standards
  - Custom KPIs tracking

- 🔄 **Mobile Apps**
  - iOS app (Swift/SwiftUI)
  - Android app (Kotlin/Jetpack Compose)
  - Native performance
  - Offline mode

- 🔄 **Multi-language Expansion**
  - Spanish, French, German
  - Arabic, Mandarin, Japanese
  - Localized content dan regulations
  - Cultural context adaptations

---

## Version Naming Convention

Format: `[MAJOR].[MINOR].[PATCH]`

- **MAJOR:** Breaking changes, major feature additions
- **MINOR:** New features, backward compatible
- **PATCH:** Bug fixes, minor improvements

---

## Contributing

**Status:** Non-Open-Source  
**Feedback:** Welcome via email (aryhharyanto@proton.me)  
**Bug Reports:** Include version number, error message, steps to reproduce

---

## Support

For questions about features, bugs, or version history:
- Email: aryhharyanto@proton.me
- Response time: 1-3 business days

---

**Maintained by:** Ary HH  
**Last Updated:** February 2, 2026
