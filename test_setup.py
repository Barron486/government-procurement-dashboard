#!/usr/bin/env python3
"""
設定測試腳本
檢查所有必要的配置和依賴是否正確設定
"""

import os
import sys
from dotenv import load_dotenv

def check_environment():
    """檢查環境設定"""
    print("🔍 檢查環境設定...")
    
    # 載入環境變數
    load_dotenv()
    
    # 檢查必要的環境變數
    required_vars = [
        'GEMINI_API_KEY',
        'DEFAULT_SHEET_ID'
    ]
    
    missing_vars = []
    for var in required_vars:
        if not os.getenv(var):
            missing_vars.append(var)
    
    if missing_vars:
        print(f"❌ 缺少必要的環境變數: {', '.join(missing_vars)}")
        print("請編輯 .env 檔案並設定這些變數")
        return False
    else:
        print("✅ 環境變數設定正確")
        return True

def check_dependencies():
    """檢查依賴套件"""
    print("\n📦 檢查依賴套件...")
    
    required_packages = [
        'streamlit',
        'google-generativeai',
        'google-api-python-client',
        'pandas',
        'requests'
    ]
    
    missing_packages = []
    for package in required_packages:
        try:
            __import__(package.replace('-', '_'))
        except ImportError:
            missing_packages.append(package)
    
    if missing_packages:
        print(f"❌ 缺少必要的套件: {', '.join(missing_packages)}")
        print("請執行: pip install -r requirements.txt")
        return False
    else:
        print("✅ 所有依賴套件已安裝")
        return True

def check_config_files():
    """檢查配置檔案"""
    print("\n⚙️ 檢查配置檔案...")
    
    config_files = [
        'config/credentials.json',
        '.env'
    ]
    
    missing_files = []
    for file_path in config_files:
        if not os.path.exists(file_path):
            missing_files.append(file_path)
    
    if missing_files:
        print(f"⚠️  缺少配置檔案: {', '.join(missing_files)}")
        print("請參考 config/README.md 設定這些檔案")
        return False
    else:
        print("✅ 配置檔案存在")
        return True

def main():
    """主函數"""
    print("🏛️ 政府採購戰情儀表板 - 設定檢查")
    print("=" * 50)
    
    checks = [
        check_environment(),
        check_dependencies(),
        check_config_files()
    ]
    
    if all(checks):
        print("\n🎉 所有檢查都通過！您可以執行 ./run.sh 啟動應用程式")
    else:
        print("\n❌ 請完成上述設定後再執行應用程式")
        sys.exit(1)

if __name__ == "__main__":
    main()
