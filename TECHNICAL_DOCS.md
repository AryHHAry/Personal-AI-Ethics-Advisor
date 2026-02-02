# Technical Documentation - Personal AI Ethics Advisor

## 📐 Architecture Overview

```
┌──────────────────────────────────────────────────────────────┐
│                      Streamlit Web App                        │
├──────────────────────────────────────────────────────────────┤
│                                                               │
│  ┌────────────┐  ┌──────────────┐  ┌────────────────────┐  │
│  │ User Input │→│ Calculator    │→│ Visualization       │  │
│  │ Module     │  │ Engine        │  │ Dashboard           │  │
│  └────────────┘  └──────────────┘  └────────────────────┘  │
│                                                               │
│  ┌────────────┐  ┌──────────────┐  ┌────────────────────┐  │
│  │ History    │←│ Session State │→│ Export              │  │
│  │ Tracker    │  │ Management    │  │ Generator           │  │
│  └────────────┘  └──────────────┘  └────────────────────┘  │
│                                                               │
└──────────────────────────────────────────────────────────────┘
```

## 🧩 Core Components

### 1. Ethics Score Calculator

**Location:** `app.py` lines ~100-250

**Functions:**
- `calculate_bias_prob(tool_name, scenario)` - Bias probability calculation
- `calculate_privacy_compliance(tool_name, scenario)` - Privacy scoring
- `calculate_misinfo_risk(tool_name, scenario)` - Misinformation risk
- `calculate_humane_factor(tool_name, scenario)` - Humane factor scoring
- `calculate_ethics_score(...)` - Main aggregator

**Algorithm:**
```python
# Weighted average dengan adjustable weights
ethics_score = (
    (1 - bias_prob) * weight_bias +           # 30% default
    privacy_compliance * weight_privacy +      # 30% default
    (1 - misinfo_risk) * weight_misinfo +      # 20% default
    humane_factor * weight_humane              # 20% default
) * 100

# Weights adjust based on user preferences
if privacy_priority == 'high':
    weight_privacy = 0.40  # increase to 40%
```

**Data Sources (MVP - Rule-Based):**
```python
# High risk tools untuk bias (image generation)
high_risk_tools = ['midjourney', 'dalle', 'stable diffusion']

# Sensitive scenarios
sensitive_scenarios = ['hiring', 'medical', 'lending', 'credit']

# Privacy concerns
low_privacy_tools = ['chatgpt', 'bard', 'character.ai']
```

**Future Enhancement:**
```python
# Phase 2: Real Hugging Face integration
from transformers import pipeline

classifier = pipeline("text-classification", 
                     model="unitary/toxic-bert")
result = classifier(prompt)
bias_prob = result[0]['score']
```

### 2. Advice Generator

**Location:** `app.py` lines ~250-350

**Logic Flow:**
```
Input: tool_name, score_data, scenario, profession
  ↓
Check score thresholds
  ↓
Generate component-specific advice
  - bias_prob > 0.20 → bias warnings
  - privacy_compliance < 0.75 → privacy tips
  - misinfo_risk > 0.15 → verification advice
  - humane_factor < 0.70 → inclusivity recommendations
  ↓
Add profession-specific context
  ↓
Calculate improvement potentials
  ↓
Output: advice[], checklist[]
```

**Improvement Estimation:**
```python
# Example: Bias reduction potential
improvement = min(15, raw['bias_prob'] * 100 * 0.5)
# Cap at 15% improvement, scale by current bias

# Privacy improvement
improvement = min(20, (0.85 - raw['privacy_compliance']) * 100)
# Up to 20% improvement to reach 85% target
```

### 3. Visualization Engine

**Location:** `app.py` lines ~400-550

**Charts:**

1. **Risk Breakdown (Bar Chart)**
   ```python
   def plot_risk_breakdown(components):
       # Horizontal bar chart
       # Categories: bias, privacy, misinfo, humane
       # Colors: green, blue, yellow, red
       # Threshold line at 75% (EU AI Act)
   ```

2. **Risk Distribution (Pie Chart)**
   ```python
   def plot_risk_distribution(tools_data):
       # Color-coded by score
       # Green: >=80%, Yellow: 70-79%, Red: <70%
   ```

3. **Benchmark Comparison (Bar Chart)**
   ```python
   def plot_comparison_benchmark(score, tool_name):
       # Compare: user_score vs avg_tools (75%) vs EU_min (75%)
   ```

4. **History Heatmap**
   ```python
   def plot_history_heatmap(history_data):
       # 2D: tools (y) vs dates (x)
       # Color intensity: ethics score
       # RdYlGn colormap (red-yellow-green)
   ```

### 4. Session State Management

**Location:** `app.py` lines ~50-60

**State Variables:**
```python
st.session_state = {
    'history': [],           # List of all scans
    'language': 'ID',        # UI language
    'last_results': [],      # Latest scan results
    'last_advice': {}        # Latest advice for export
}
```

**History Entry Schema:**
```python
history_entry = {
    'date': datetime,
    'user': str,
    'tool': str,
    'scenario': str,
    'score': float,
    'components': {
        'bias': float,
        'privacy': float,
        'misinfo': float,
        'humane': float
    }
}
```

### 5. Export System

**Location:** `app.py` lines ~550-650

**PDF Generation:**
```python
def generate_pdf_report(user_name, tools_data, advice_data):
    # Using FPDF
    # Structure:
    # - Header (title, user, date)
    # - Results per tool (score, components)
    # - Recommendations (advice, checklist)
    # - Footer (author credit)
```

**Supported Formats:**
- **JSON**: Raw data dengan metadata
- **PDF**: Formatted report dengan tabel
- **CSV**: History log untuk Excel/analysis

## 🔧 Configuration

### User Preferences

**Privacy Priority:**
- `low`: weight_privacy = 0.20
- `medium`: weight_privacy = 0.30 (default)
- `high`: weight_privacy = 0.40

**Bias Tolerance:**
- `low`: weight_bias = 0.35 (strict)
- `medium`: weight_bias = 0.30 (default)
- `high`: weight_bias = 0.20 (lenient)

### Thresholds

```python
EU_AI_ACT_MIN = 75      # Minimum compliance score
WARNING_THRESHOLD = 70   # Yellow zone
CRITICAL_THRESHOLD = 60  # Red zone

CONFIDENCE_INTERVAL = 10  # ±10% uncertainty
```

## 📊 Data Models

### Ethics Score Object

```python
score_data = {
    'score': float,              # 0-100
    'confidence': float,         # ±10
    'components': {
        'bias': float,           # 0-100
        'privacy': float,        # 0-100
        'misinfo': float,        # 0-100
        'humane': float          # 0-100
    },
    'raw': {
        'bias_prob': float,      # 0-1
        'privacy_compliance': float,  # 0-1
        'misinfo_risk': float,   # 0-1
        'humane_factor': float   # 0-1
    }
}
```

### Result Object

```python
result = {
    'tool': str,
    'score': float,
    'confidence': float,
    'components': dict,
    'raw': dict,
    'advice': list[str],
    'checklist': list[str]
}
```

## 🔌 API Design (Future)

### Planned Endpoints

```python
# POST /api/v1/scan
{
    "tools": ["ChatGPT", "Midjourney"],
    "scenario": "Hiring employees for startup",
    "user_context": {
        "profession": "Small Business Owner",
        "privacy_priority": "high",
        "bias_tolerance": "low"
    }
}
→ Response: { "results": [...], "scan_id": "..." }

# GET /api/v1/history/{user_id}
→ Response: { "history": [...], "stats": {...} }

# POST /api/v1/tips/generate
{
    "profession": "journalist",
    "frequency": "daily"
}
→ Response: { "tips": [...] }

# GET /api/v1/export/{scan_id}/{format}
# format: json | pdf | csv
→ Response: File download
```

### Authentication (Future)

```python
# JWT-based
headers = {
    'Authorization': 'Bearer <token>',
    'X-API-Key': '<api_key>'
}
```

## 🧪 Testing Strategy

### Unit Tests (To Be Implemented)

```python
# test_calculator.py
def test_calculate_bias_prob():
    assert 0 <= calculate_bias_prob("ChatGPT", "hiring") <= 1
    
def test_ethics_score_range():
    score = calculate_ethics_score("Tool", "Scenario")
    assert 0 <= score['score'] <= 100

def test_advice_generation():
    advice, checklist = generate_advice(...)
    assert len(advice) > 0
    assert len(checklist) > 0
```

### Integration Tests

```python
# test_app.py
def test_full_scan_flow():
    # Simulate user input
    # Run calculation
    # Verify results format
    # Check export generation
```

### Performance Benchmarks

```python
# Target metrics
SCAN_TIME < 2s         # Single tool scan
MULTI_SCAN_TIME < 5s   # 5 tools scan
EXPORT_PDF_TIME < 3s   # PDF generation
HISTORY_LOAD < 1s      # 100 entries
```

## 🚀 Deployment

### Streamlit Cloud

```bash
# 1. Push to GitHub
git init
git add .
git commit -m "Initial commit"
git remote add origin <repo_url>
git push -u origin main

# 2. Connect streamlit.io
# 3. Deploy automatically
```

### Docker (Alternative)

```dockerfile
# Dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

EXPOSE 8501

CMD ["streamlit", "run", "app.py"]
```

```bash
# Build & Run
docker build -t ai-ethics-advisor .
docker run -p 8501:8501 ai-ethics-advisor
```

### Environment Variables

```bash
# .env (future)
HUGGINGFACE_API_KEY=<key>
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=<email>
SMTP_PASS=<password>
DATABASE_URL=<postgres_url>  # For B2B scale
```

## 🔐 Security Considerations

### Current (MVP)
- ✅ No external API calls (data stays local)
- ✅ No user authentication (anonymous)
- ✅ Session state cleared on browser close

### Future (Production)
- 🔄 HTTPS only
- 🔄 Input sanitization for XSS prevention
- 🔄 Rate limiting (prevent abuse)
- 🔄 User authentication (JWT)
- 🔄 Data encryption at rest
- 🔄 GDPR compliance (data deletion requests)
- 🔄 Audit logging

## 📈 Scalability Plan

### Current Capacity
- Single Streamlit instance
- In-memory session state
- ~100 concurrent users

### B2B Scale (Future)
```
┌──────────────────────────────────────┐
│ Load Balancer (nginx)                 │
├──────────────────────────────────────┤
│ Streamlit Instances (3+)              │
├──────────────────────────────────────┤
│ PostgreSQL (history, users)           │
├──────────────────────────────────────┤
│ Redis (caching, session)              │
├──────────────────────────────────────┤
│ S3 (exports, reports)                 │
└──────────────────────────────────────┘
```

### Performance Optimizations
- `@st.cache_data` for heavy calculations
- Database indexing untuk history queries
- CDN untuk static assets
- Async processing untuk PDF generation
- Worker queue (Celery) untuk background tasks

## 🐛 Known Issues & Limitations

### Current MVP
1. **Rule-based calculations**: Not using real ML models yet
2. **No persistence**: History lost on page reload
3. **Limited languages**: ID & EN only
4. **No real-time updates**: Manual refresh needed
5. **Simplified scoring**: EU AI Act framework simplified

### Planned Fixes
- Phase 2: Real Hugging Face integration
- Phase 2: Database persistence
- Phase 3: Multi-language support
- Phase 3: WebSocket real-time updates
- Phase 4: Comprehensive compliance scoring

## 📚 References

### Frameworks Used
- [EU AI Act](https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai)
- [GDPR](https://gdpr.eu/)
- [Partnership on AI](https://partnershiponai.org/)

### Technical Resources
- [Streamlit Docs](https://docs.streamlit.io/)
- [Hugging Face Transformers](https://huggingface.co/docs/transformers/)
- [FPDF Documentation](http://www.fpdf.org/)

## 🤝 Contributing

**Status**: Non-Open-Source  
**Contributions**: Not accepting external contributions  
**Feedback**: Welcome via email (aryhharyanto@proton.me)

## 📧 Support

For questions, bugs, or feature requests:
- Email: aryhharyanto@proton.me
- Response time: 1-3 business days

---

**Last Updated:** February 2026  
**Maintained By:** Ary HH  
**Version:** 1.0 (MVP)
