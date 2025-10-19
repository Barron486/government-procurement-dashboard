#!/bin/bash

# 政府採購戰情儀表板啟動腳本

echo "🏛️ 政府採購戰情儀表板"
echo "========================"

# 檢查Python環境
if ! command -v python3 &> /dev/null; then
    echo "❌ 錯誤: 未找到Python3，請先安裝Python3"
    exit 1
fi

# 檢查虛擬環境
if [ ! -d "venv" ]; then
    echo "📦 建立虛擬環境..."
    python3 -m venv venv
fi

# 啟動虛擬環境
echo "🔄 啟動虛擬環境..."
source venv/bin/activate

# 安裝依賴
echo "📥 安裝依賴套件..."
pip install -r requirements.txt

# 檢查環境變數檔案
if [ ! -f ".env" ]; then
    echo "⚠️  警告: 未找到.env檔案，請複製.env.example並設定您的API金鑰"
    echo "執行: cp .env.example .env"
    echo ""
fi

# 檢查Google認證檔案
if [ ! -f "config/credentials.json" ]; then
    echo "⚠️  警告: 未找到Google認證檔案，請參考config/README.md設定"
    echo ""
fi

# 啟動應用程式
echo "🚀 啟動應用程式..."
echo "應用程式將在瀏覽器中開啟: http://localhost:8501"
echo "按 Ctrl+C 停止程式"
echo ""

streamlit run main.py
