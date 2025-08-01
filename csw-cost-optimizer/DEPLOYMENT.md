# Deployment Guide for CSW Cost Optimizer

This guide provides instructions for deploying the CSW Cost Optimizer dashboard on various platforms.

## 🚀 Local Development

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

### Quick Start
1. Clone the repository:
```bash
git clone https://github.com/yourusername/csw-cost-optimizer.git
cd csw-cost-optimizer
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the application:
```bash
streamlit run app.py
```

4. Open your browser and navigate to `http://localhost:8501`

## 🌐 Cloud Deployment

### Streamlit Cloud (Recommended)

1. **Fork the Repository**
   - Fork the `csw-cost-optimizer` repository to your GitHub account

2. **Deploy on Streamlit Cloud**
   - Go to [share.streamlit.io](https://share.streamlit.io)
   - Sign in with your GitHub account
   - Click "New app"
   - Select your forked repository
   - Set the main file path to `app.py`
   - Click "Deploy"

3. **Configuration**
   - The app will automatically install dependencies from `requirements.txt`
   - Streamlit Cloud provides a public URL for your app

### Heroku Deployment

1. **Install Heroku CLI**
```bash
# macOS
brew install heroku/brew/heroku

# Windows
# Download from https://devcenter.heroku.com/articles/heroku-cli
```

2. **Create Heroku App**
```bash
heroku create your-csw-optimizer
```

3. **Add Buildpacks**
```bash
heroku buildpacks:add heroku/python
```

4. **Deploy**
```bash
git add .
git commit -m "Initial deployment"
git push heroku main
```

5. **Open the App**
```bash
heroku open
```

### Docker Deployment

1. **Create Dockerfile**
```dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

EXPOSE 8501

HEALTHCHECK CMD curl --fail http://localhost:8501/_stcore/health

ENTRYPOINT ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

2. **Build and Run**
```bash
docker build -t csw-cost-optimizer .
docker run -p 8501:8501 csw-cost-optimizer
```

## 🔧 Environment Variables

The application doesn't require any environment variables for basic functionality, but you can configure:

- `STREAMLIT_SERVER_PORT`: Port number (default: 8501)
- `STREAMLIT_SERVER_ADDRESS`: Server address (default: localhost)

## 📊 Performance Considerations

### For Large Scale Deployments

1. **Memory Optimization**
   - The app is designed to be lightweight
   - Calculations are performed in real-time
   - No database required

2. **Caching**
   - Streamlit automatically caches function results
   - Consider adding `@st.cache_data` for expensive calculations

3. **Concurrent Users**
   - Streamlit Cloud supports multiple concurrent users
   - Each user session is isolated

## 🔒 Security Considerations

1. **Input Validation**
   - All user inputs are validated
   - No external API calls
   - No sensitive data storage

2. **Access Control**
   - Consider adding authentication for sensitive deployments
   - Use environment variables for any API keys

## 📈 Monitoring

### Streamlit Cloud
- Built-in analytics dashboard
- User session tracking
- Error logging

### Custom Monitoring
```python
# Add to app.py for custom logging
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Log important events
logger.info("User accessed the dashboard")
```

## 🛠️ Troubleshooting

### Common Issues

1. **Port Already in Use**
```bash
streamlit run app.py --server.port 8502
```

2. **Dependencies Issues**
```bash
pip install --upgrade -r requirements.txt
```

3. **Memory Issues**
- Reduce input ranges
- Optimize calculations
- Use smaller sample data

### Debug Mode
```bash
streamlit run app.py --logger.level debug
```

## 📞 Support

For deployment issues:
1. Check the Streamlit documentation
2. Review the application logs
3. Open an issue in the GitHub repository

## 🔄 Updates

To update the deployed application:
1. Push changes to the main branch
2. Streamlit Cloud will automatically redeploy
3. For other platforms, follow their specific update procedures

---

**Happy Deploying! 🚀** 