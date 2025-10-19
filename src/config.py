"""
配置管理模組
"""

import os
from dotenv import load_dotenv

class Config:
    def __init__(self):
        load_dotenv()
        
    def get_keywords(self):
        """取得預設關鍵字列表"""
        return [
            "資訊系統",
            "軟體開發",
            "網站建置",
            "資料庫",
            "雲端服務"
        ]
    
    def get_sheet_id(self):
        """取得Google Sheets ID"""
        return os.getenv('DEFAULT_SHEET_ID', '')
    
    def get_gemini_api_key(self):
        """取得Gemini API金鑰"""
        return os.getenv('GEMINI_API_KEY', '')
    
    def get_pcc_api_url(self):
        """取得政府採購網API URL"""
        return os.getenv('PCC_API_BASE_URL', 'https://pcc.g0v.ronny.tw/api')
    
    def get_google_credentials_file(self):
        """取得Google認證檔案路徑"""
        return os.getenv('GOOGLE_SHEETS_CREDENTIALS_FILE', 'config/credentials.json')
    
    def get_google_token_file(self):
        """取得Google Token檔案路徑"""
        return os.getenv('GOOGLE_SHEETS_TOKEN_FILE', 'config/token.json')
