#!/bin/bash

# 🚀 CSW Cost Optimizer Deployment Script
# This script helps you deploy to GitHub and Streamlit Cloud

echo "🚀 CSW Cost Optimizer Deployment Script"
echo "========================================"

# Check if git is installed
if ! command -v git &> /dev/null; then
    echo "❌ Git is not installed. Please install Git first."
    exit 1
fi

# Check if we're in the right directory
if [ ! -f "app.py" ]; then
    echo "❌ app.py not found. Please run this script from the csw-cost-optimizer directory."
    exit 1
fi

echo "✅ Found app.py - we're in the right directory!"

# Check if repository is already initialized
if [ -d ".git" ]; then
    echo "✅ Git repository already initialized"
else
    echo "📦 Initializing Git repository..."
    git init
    git add .
    git commit -m "Initial commit: CSW Cost Optimizer Dashboard v2.0"
fi

echo ""
echo "📋 Next Steps:"
echo "==============="
echo ""
echo "1. Create a GitHub repository:"
echo "   - Go to https://github.com"
echo "   - Click 'New repository'"
echo "   - Name it: csw-cost-optimizer"
echo "   - Make it PUBLIC (required for Streamlit Cloud)"
echo "   - Don't initialize with README (we already have one)"
echo ""
echo "2. After creating the repository, run these commands:"
echo "   git remote add origin https://github.com/YOUR_USERNAME/csw-cost-optimizer.git"
echo "   git branch -M main"
echo "   git push -u origin main"
echo ""
echo "3. Deploy to Streamlit Cloud:"
echo "   - Go to https://share.streamlit.io"
echo "   - Sign in with your GitHub account"
echo "   - Click 'New app'"
echo "   - Select your repository: YOUR_USERNAME/csw-cost-optimizer"
echo "   - Set main file path to: app.py"
echo "   - Click 'Deploy'"
echo ""
echo "4. Share your public URL:"
echo "   Your app will be available at: https://YOUR_APP_NAME.streamlit.app"
echo ""
echo "📖 For detailed instructions, see GITHUB_DEPLOYMENT.md"
echo ""
echo "🎉 Happy deploying!" 