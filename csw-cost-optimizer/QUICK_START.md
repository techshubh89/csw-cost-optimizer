# 🚀 Quick Start Guide - CSW Cost Optimizer

## ⚡ Get Running in 2 Minutes

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the Application
```bash
streamlit run app.py
```

### 3. Open in Browser
Navigate to: `http://localhost:8501`

---

## 📋 What's New in This Version

### ✅ **Removed Features**
- PMP (No CSW) vs CBP comparison (no longer needed)

### ✅ **New Features**
- **Flexible CSW Fee Options:**
  - **UC Only**: Apply CSW fee only to Utility messages
  - **MC Only**: Apply CSW fee only to Marketing messages
  - **Mix (UC + MC)**: Apply different fees to both message types

### ✅ **Enhanced Input Controls**
- Separate CSW fee inputs for UC and MC
- Dynamic fee configuration based on selection
- Real-time cost calculations

---

## 🎯 Key Use Cases

### Scenario 1: UC-Only Optimization
- Select "UC Only" in CSW Fee Options
- Set UC CSW fee (e.g., ₹0.30)
- Adjust UC CSW percentage slider
- Compare costs and savings

### Scenario 2: MC-Only Optimization
- Select "MC Only" in CSW Fee Options
- Set MC CSW fee (e.g., ₹0.40)
- Adjust MC CSW percentage slider
- Analyze marketing cost savings

### Scenario 3: Mixed Optimization
- Select "Mix (UC + MC)" in CSW Fee Options
- Set different fees for UC and MC
- Optimize both message types simultaneously
- View comprehensive cost analysis

---

## 📊 Understanding the Dashboard

### **Left Panel - Cost Comparison**
- **CBP**: Conversation-Based Pricing (PF not billed)
- **PMP (No CSW)**: Per Message Pricing without optimization
- **PMP (With CSW)**: Optimized routing with Gupshup fees

### **Right Panel - Key Metrics**
- Volume routed via CSW
- Cost savings analysis
- Effective cost improvements

### **Bottom Section**
- Detailed cost breakdowns
- Volume distribution charts
- Comprehensive analytics

---

## 🔧 Troubleshooting

### If `streamlit` command not found:
```bash
python3 -m streamlit run app.py
```

### If port 8501 is busy:
```bash
streamlit run app.py --server.port 8502
```

### For deployment issues:
See `DEPLOYMENT.md` for detailed instructions.

---

## 📞 Team Support

- **Documentation**: See `README.md` for full details
- **Deployment**: See `DEPLOYMENT.md` for cloud deployment
- **Testing**: Run `python3 test_app.py` to verify calculations

---

**Ready to optimize your WhatsApp messaging costs! 🎉** 