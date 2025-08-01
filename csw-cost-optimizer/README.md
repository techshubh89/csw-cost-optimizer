# CSW Cost Optimizer Dashboard

A comprehensive Streamlit-based dashboard for optimizing WhatsApp messaging costs using CSW (Conversation Service Window) optimization. This tool compares Meta messaging costs under different pricing models and helps users simulate cost savings through CSW optimization.

## 🚀 Features

- **Interactive Cost Comparison**: Compare costs across three pricing models:
  - CBP (Conversation-Based Pricing)
  - PMP (Per Message Pricing) without CSW
  - PMP (Per Message Pricing) with CSW optimization

- **Real-time Calculations**: Dynamic cost calculations based on user inputs
- **Visual Analytics**: Interactive charts and graphs for cost analysis
- **Savings Analysis**: Detailed breakdown of cost savings and percentage improvements
- **Volume Distribution**: Visual representation of message routing through CSW

## 📊 Key Metrics

- **Volume Routed via CSW**: Track marketing and utility messages routed through CSW
- **Cost Savings**: Compare PMP (No CSW) vs PMP (With CSW) savings
- **Effective Cost per Message**: Calculate cost efficiency improvements
- **Percentage Reductions**: Visual indicators for cost optimization success

## 🛠️ Installation

### **Option 1: Local Development**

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

### **Option 2: Public URL (Recommended)**

**🚀 Quick Deployment to Streamlit Cloud:**

1. **Create GitHub Repository:**
   - Go to [GitHub.com](https://github.com)
   - Create new repository: `csw-cost-optimizer`
   - Make it **PUBLIC** (required for Streamlit Cloud)

2. **Push Code to GitHub:**
   ```bash
   git remote add origin https://github.com/YOUR_USERNAME/csw-cost-optimizer.git
   git branch -M main
   git push -u origin main
   ```

3. **Deploy to Streamlit Cloud:**
   - Go to [share.streamlit.io](https://share.streamlit.io)
   - Sign in with GitHub
   - Click "New app"
   - Select your repository
   - Set main file path to: `app.py`
   - Click "Deploy"

4. **Share Public URL:**
   - Your app will be available at: `https://YOUR_APP_NAME.streamlit.app`
   - Share this URL with your team!

**📖 For detailed deployment instructions, see `GITHUB_DEPLOYMENT.md`**

## 📋 Usage

### Input Parameters

#### Message Volume Inputs
- **MC (Marketing first sends)**: Number of marketing first-send messages
- **MC_PF (Marketing repeat in 24h)**: Number of marketing repeat messages within 24 hours
- **UC (Utility first sends)**: Number of utility first-send messages
- **UC_PF (Utility repeat in 24h)**: Number of utility repeat messages within 24 hours

#### Pricing Inputs
- **Meta Price - Marketing (PMP)**: Cost per marketing message (₹)
- **Meta Price - Utility (PMP)**: Cost per utility message (₹)
- **Gupshup CSW Fee**: Fee for routing messages through CSW (₹)

#### Optimization Inputs
- **% of Marketing Messages in CSW**: Slider to adjust percentage of marketing messages routed via CSW
- **% of Utility Messages in CSW**: Slider to adjust percentage of utility messages routed via CSW

### Output Metrics

The dashboard provides comprehensive cost analysis including:

1. **Cost Comparison Table**: Side-by-side comparison of all three pricing models
2. **Cost Visualization**: Bar chart showing total costs across models
3. **Savings Analysis**: Detailed breakdown of cost savings and percentage improvements
4. **Volume Distribution**: Pie chart showing message routing distribution
5. **Key Metrics**: Real-time calculation of important KPIs

## 💰 Cost Calculation Logic

### CBP (Conversation-Based Pricing)
- Only first-send messages are billed
- Repeat messages within 24 hours are not charged

### PMP (Per Message Pricing) - No CSW
- All messages (first-send + repeat) are billed at Meta rates

### PMP (Per Message Pricing) - With CSW
- First-send messages billed at Meta rates
- Non-CSW repeat messages billed at Meta rates
- CSW-routed repeat messages billed at Gupshup CSW fee

## 🎯 Use Cases

- **Cost Optimization**: Identify potential savings through CSW implementation
- **Scenario Planning**: Test different CSW allocation percentages
- **Budget Planning**: Compare costs across different pricing models
- **Performance Analysis**: Track cost efficiency improvements

## 📈 Features

- **Responsive Design**: Works on desktop and mobile devices
- **Real-time Updates**: Instant calculations as you adjust parameters
- **Export Capabilities**: Easy to export data for further analysis
- **Professional UI**: Clean, modern interface with intuitive controls

## 🔧 Technical Details

- **Framework**: Streamlit
- **Visualization**: Plotly
- **Data Processing**: Pandas
- **Styling**: Custom CSS for enhanced user experience

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📞 Support

For support and questions, please open an issue in the GitHub repository.

---

**Built with ❤️ using Streamlit** 