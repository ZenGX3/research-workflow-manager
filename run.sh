#!/bin/bash

# Research Workflow Manager - Quick Start Script

echo "🔬 Research Workflow Manager - Starting..."
echo ""

# Check if .env exists
if [ ! -f .env ]; then
    echo "⚠️  No .env file found. Creating from .env.example..."
    cp .env.example .env
    echo "✅ Please edit .env with your MySQL credentials before running."
    exit 1
fi

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "🔌 Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "📚 Installing dependencies..."
pip install -r requirements.txt

# Check MySQL connection
echo "🔍 Checking MySQL connection..."
python3 -c "import mysql.connector; import os; from dotenv import load_dotenv; load_dotenv(); mysql.connector.connect(host=os.getenv('DB_HOST'), user=os.getenv('DB_USER'), password=os.getenv('DB_PASSWORD'))" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "❌ MySQL connection failed. Please check your .env configuration."
    echo "   Make sure MySQL is running and credentials are correct."
    exit 1
fi

echo "✅ MySQL connection successful!"
echo ""

# Start Flask app
echo "🚀 Starting Flask application..."
echo "   Access the app at: http://localhost:5000"
echo ""
python3 app.py
