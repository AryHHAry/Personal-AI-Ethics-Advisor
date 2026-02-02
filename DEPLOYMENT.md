# 🚀 Deployment Guide - Personal AI Ethics Advisor

## Overview

Tool ini bisa di-deploy ke berbagai platform. Panduan ini mencakup opsi deployment yang paling umum dan mudah.

---

## 📱 Option 1: Streamlit Cloud (RECOMMENDED - FREE)

### Kelebihan:
- ✅ 100% Gratis untuk public apps
- ✅ Auto-deploy dari GitHub
- ✅ Built-in HTTPS
- ✅ No server management
- ✅ Easy updates (push to GitHub = auto deploy)

### Langkah-langkah:

#### 1. Setup GitHub Repository
```bash
# Inisialisasi Git
git init

# Add all files
git add .

# Commit
git commit -m "Initial commit - Personal AI Ethics Advisor"

# Create repository di GitHub.com (via web interface)
# Nama repository: personal-ai-ethics-advisor

# Add remote
git remote add origin https://github.com/YOUR_USERNAME/personal-ai-ethics-advisor.git

# Push
git push -u origin main
```

#### 2. Deploy ke Streamlit Cloud
1. Pergi ke [share.streamlit.io](https://share.streamlit.io)
2. Sign in dengan GitHub
3. Click "New app"
4. Select:
   - Repository: `YOUR_USERNAME/personal-ai-ethics-advisor`
   - Branch: `main`
   - Main file path: `app.py`
5. Click "Deploy!"

#### 3. App URL
Setelah deploy (1-2 menit), app akan available di:
```
https://YOUR_USERNAME-personal-ai-ethics-advisor-app-HASH.streamlit.app
```

#### 4. Custom Domain (Optional)
Streamlit Cloud support custom domains untuk paid plans.

### Update App:
```bash
# Make changes to code
git add .
git commit -m "Update: [your changes]"
git push

# Streamlit Cloud will auto-redeploy!
```

---

## 🐳 Option 2: Docker (Self-Hosted)

### Kelebihan:
- ✅ Full control
- ✅ Run anywhere (local, VPS, cloud)
- ✅ Consistent environment
- ✅ Easy scaling

### Langkah-langkah:

#### 1. Create Dockerfile
```dockerfile
FROM python:3.11-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy app files
COPY . .

# Expose port
EXPOSE 8501

# Health check
HEALTHCHECK CMD curl --fail http://localhost:8501/_stcore/health

# Run app
CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

#### 2. Build & Run
```bash
# Build image
docker build -t ai-ethics-advisor .

# Run container
docker run -p 8501:8501 ai-ethics-advisor

# Access at http://localhost:8501
```

#### 3. Docker Compose (Optional)
```yaml
# docker-compose.yml
version: '3.8'

services:
  app:
    build: .
    ports:
      - "8501:8501"
    environment:
      - STREAMLIT_SERVER_PORT=8501
      - STREAMLIT_SERVER_ADDRESS=0.0.0.0
    restart: unless-stopped
```

```bash
# Run with Docker Compose
docker-compose up -d

# Stop
docker-compose down
```

---

## ☁️ Option 3: Cloud Platforms

### 3A. Heroku

```bash
# Install Heroku CLI
# https://devcenter.heroku.com/articles/heroku-cli

# Login
heroku login

# Create app
heroku create your-ai-ethics-advisor

# Create Procfile
echo "web: streamlit run app.py --server.port=$PORT --server.address=0.0.0.0" > Procfile

# Create setup.sh
cat > setup.sh << 'EOF'
mkdir -p ~/.streamlit/
echo "[server]
headless = true
port = $PORT
enableCORS = false
" > ~/.streamlit/config.toml
EOF

# Deploy
git push heroku main

# Open app
heroku open
```

### 3B. Google Cloud Platform (Cloud Run)

```bash
# Install gcloud CLI
# https://cloud.google.com/sdk/docs/install

# Login
gcloud auth login

# Set project
gcloud config set project YOUR_PROJECT_ID

# Build & Deploy
gcloud run deploy ai-ethics-advisor \
  --source . \
  --platform managed \
  --region asia-southeast1 \
  --allow-unauthenticated
```

### 3C. AWS (Elastic Beanstalk)

```bash
# Install EB CLI
pip install awsebcli

# Initialize
eb init -p python-3.11 ai-ethics-advisor --region ap-southeast-1

# Create environment
eb create ai-ethics-env

# Deploy
eb deploy

# Open
eb open
```

---

## 🖥️ Option 4: VPS (DigitalOcean, Linode, AWS EC2)

### Setup untuk Ubuntu Server:

```bash
# 1. SSH ke server
ssh user@your-server-ip

# 2. Update system
sudo apt update && sudo apt upgrade -y

# 3. Install Python
sudo apt install python3-pip python3-venv -y

# 4. Clone repository
git clone https://github.com/YOUR_USERNAME/personal-ai-ethics-advisor.git
cd personal-ai-ethics-advisor

# 5. Create virtual environment
python3 -m venv venv
source venv/bin/activate

# 6. Install dependencies
pip install -r requirements.txt

# 7. Run with nohup (background)
nohup streamlit run app.py --server.port=8501 --server.address=0.0.0.0 &

# Access at http://your-server-ip:8501
```

### Setup Nginx Reverse Proxy (Optional):

```nginx
# /etc/nginx/sites-available/ai-ethics-advisor
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://localhost:8501;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

```bash
# Enable site
sudo ln -s /etc/nginx/sites-available/ai-ethics-advisor /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx

# Setup SSL dengan Let's Encrypt
sudo apt install certbot python3-certbot-nginx -y
sudo certbot --nginx -d your-domain.com
```

### Systemd Service (Auto-start):

```bash
# Create service file
sudo nano /etc/systemd/system/ai-ethics-advisor.service
```

```ini
[Unit]
Description=Personal AI Ethics Advisor
After=network.target

[Service]
Type=simple
User=your-user
WorkingDirectory=/home/your-user/personal-ai-ethics-advisor
Environment="PATH=/home/your-user/personal-ai-ethics-advisor/venv/bin"
ExecStart=/home/your-user/personal-ai-ethics-advisor/venv/bin/streamlit run app.py --server.port=8501 --server.address=0.0.0.0
Restart=always

[Install]
WantedBy=multi-user.target
```

```bash
# Enable & start service
sudo systemctl enable ai-ethics-advisor
sudo systemctl start ai-ethics-advisor

# Check status
sudo systemctl status ai-ethics-advisor
```

---

## 🔒 Security Best Practices

### 1. HTTPS Setup
- Streamlit Cloud: Built-in HTTPS ✅
- VPS: Use Let's Encrypt/Certbot
- Cloud platforms: Usually have HTTPS options

### 2. Firewall
```bash
# UFW (Ubuntu)
sudo ufw allow 22    # SSH
sudo ufw allow 80    # HTTP
sudo ufw allow 443   # HTTPS
sudo ufw enable
```

### 3. Rate Limiting (Nginx)
```nginx
limit_req_zone $binary_remote_addr zone=ai_limit:10m rate=10r/s;

server {
    location / {
        limit_req zone=ai_limit burst=20;
        # ... other config
    }
}
```

### 4. Environment Variables
```bash
# .env (never commit to Git!)
ADMIN_EMAIL=aryhharyanto@proton.me
HUGGINGFACE_API_KEY=your_key_here
SMTP_PASSWORD=your_password_here
```

```python
# In app.py
import os
from dotenv import load_dotenv

load_dotenv()
admin_email = os.getenv('ADMIN_EMAIL')
```

---

## 📊 Monitoring & Logs

### Streamlit Cloud
- Built-in logs di dashboard
- View logs: Click "Manage app" → "Logs"

### VPS/Docker
```bash
# View logs
journalctl -u ai-ethics-advisor -f

# Docker logs
docker logs -f CONTAINER_ID

# Streamlit logs location
~/.streamlit/logs/
```

### Google Analytics (Optional)
```python
# In app.py
import streamlit.components.v1 as components

# Add to bottom of page
components.html("""
<!-- Google Analytics -->
<script async src="https://www.googletagmanager.com/gtag/js?id=GA_MEASUREMENT_ID"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  gtag('config', 'GA_MEASUREMENT_ID');
</script>
""")
```

---

## 🔄 CI/CD Pipeline (Advanced)

### GitHub Actions Example:

```yaml
# .github/workflows/deploy.yml
name: Deploy to Production

on:
  push:
    branches: [ main ]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Set up Python
        uses: actions/setup-python@v2
        with:
          python-version: 3.11
      - name: Install dependencies
        run: |
          pip install -r requirements.txt
      - name: Run tests
        run: |
          python -m pytest tests/

  deploy:
    needs: test
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Deploy to Streamlit Cloud
        # Streamlit Cloud auto-deploys on push
        run: echo "Deployed!"
```

---

## 💰 Cost Estimates

### Free Options:
- **Streamlit Cloud**: $0/month (public apps)
- **Local machine**: Electricity cost only

### Paid Options:
- **VPS (DigitalOcean)**: $6-12/month (1GB RAM)
- **AWS EC2**: $10-20/month (t2.micro - t2.small)
- **Google Cloud Run**: Pay per use, ~$5-15/month low traffic
- **Heroku**: $7/month (Eco Dyno)

### Recommended untuk production:
- **Startup/Personal**: Streamlit Cloud (free) atau VPS $6/month
- **Small Business**: VPS $12/month dengan domain custom
- **Enterprise**: Dedicated server atau managed cloud

---

## 🐛 Troubleshooting

### Issue: "Address already in use"
```bash
# Find process on port 8501
lsof -ti:8501

# Kill process
kill -9 $(lsof -ti:8501)
```

### Issue: "Module not found"
```bash
# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

### Issue: Memory error di cloud
```python
# In app.py, add caching
@st.cache_data(ttl=3600)
def calculate_ethics_score(...):
    # ... function code
```

### Issue: Slow loading
- Enable caching dengan `@st.cache_data`
- Optimize images (compress before display)
- Reduce matplotlib figure sizes
- Use lazy loading untuk heavy components

---

## 📞 Support

Deployment issues? Email: aryhharyanto@proton.me

Include:
- Platform yang digunakan
- Error messages (full log)
- Steps sudah dicoba
- Python version (`python --version`)
- OS version

Response time: 1-3 hari kerja

---

## 🎯 Checklist Deployment

Sebelum launch production:

- [ ] Test locally (run `streamlit run app.py`)
- [ ] All dependencies di requirements.txt
- [ ] .gitignore configured (no secrets!)
- [ ] README.md updated dengan deployment URL
- [ ] HTTPS enabled
- [ ] Monitoring setup
- [ ] Backup strategy
- [ ] Error handling tested
- [ ] Performance testing (load test)
- [ ] Security audit (check sensitive data)
- [ ] Domain configured (jika pakai custom)
- [ ] Analytics setup (optional)
- [ ] Support email tested

---

**Good luck dengan deployment! 🚀**

Last Updated: February 2026  
Maintained by: Ary HH (aryhharyanto@proton.me)
