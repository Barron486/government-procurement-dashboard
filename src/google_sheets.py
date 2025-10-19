"""
Google Sheets 整合模組
"""

import os
import pandas as pd
from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from typing import List, Dict, Any
from .config import Config

class GoogleSheetsManager:
    def __init__(self):
        self.config = Config()
        self.service = None
        self._authenticate()
    
    def _authenticate(self):
        """Google Sheets API 認證"""
        SCOPES = ['https://www.googleapis.com/auth/spreadsheets']
        creds = None
        
        # 檢查是否已有token檔案
        token_file = self.config.get_google_token_file()
        if os.path.exists(token_file):
            creds = Credentials.from_authorized_user_file(token_file, SCOPES)
        
        # 如果沒有有效認證，則進行OAuth流程
        if not creds or not creds.valid:
            if creds and creds.expired and creds.refresh_token:
                creds.refresh(Request())
            else:
                credentials_file = self.config.get_google_credentials_file()
                if os.path.exists(credentials_file):
                    flow = InstalledAppFlow.from_client_secrets_file(credentials_file, SCOPES)
                    creds = flow.run_local_server(port=0)
                else:
                    print("找不到Google認證檔案，請先設定credentials.json")
                    return
            
            # 儲存認證資訊
            with open(token_file, 'w') as token:
                token.write(creds.to_json())
        
        try:
            self.service = build('sheets', 'v4', credentials=creds)
        except Exception as e:
            print(f"Google Sheets API 初始化失敗: {e}")
    
    def update_sheet(self, sheet_id: str, data: List[Dict[str, Any]]) -> bool:
        """
        更新Google Sheets資料
        
        Args:
            sheet_id: Google Sheets ID
            data: 要更新的資料列表
            
        Returns:
            是否成功更新
        """
        if not self.service:
            print("Google Sheets API 未初始化")
            return False
        
        try:
            # 轉換資料為DataFrame
            df = pd.DataFrame(data)
            
            # 準備要寫入的資料
            values = [df.columns.tolist()] + df.values.tolist()
            
            # 清空現有資料並寫入新資料
            range_name = 'Sheet1!A1'
            body = {'values': values}
            
            # 清空工作表
            self.service.spreadsheets().values().clear(
                spreadsheetId=sheet_id,
                range='Sheet1!A:Z'
            ).execute()
            
            # 寫入新資料
            result = self.service.spreadsheets().values().update(
                spreadsheetId=sheet_id,
                range=range_name,
                valueInputOption='RAW',
                body=body
            ).execute()
            
            print(f"成功更新 {result.get('updatedCells')} 個儲存格")
            return True
            
        except HttpError as error:
            print(f"Google Sheets 更新失敗: {error}")
            return False
        except Exception as e:
            print(f"更新資料時發生錯誤: {e}")
            return False
    
    def append_data(self, sheet_id: str, data: List[Dict[str, Any]]) -> bool:
        """
        在Google Sheets中新增資料
        
        Args:
            sheet_id: Google Sheets ID
            data: 要新增的資料列表
            
        Returns:
            是否成功新增
        """
        if not self.service:
            print("Google Sheets API 未初始化")
            return False
        
        try:
            # 轉換資料為DataFrame
            df = pd.DataFrame(data)
            values = df.values.tolist()
            
            # 新增資料到工作表
            range_name = 'Sheet1!A:Z'
            body = {'values': values}
            
            result = self.service.spreadsheets().values().append(
                spreadsheetId=sheet_id,
                range=range_name,
                valueInputOption='RAW',
                insertDataOption='INSERT_ROWS',
                body=body
            ).execute()
            
            print(f"成功新增 {len(values)} 筆資料")
            return True
            
        except HttpError as error:
            print(f"Google Sheets 新增失敗: {error}")
            return False
        except Exception as e:
            print(f"新增資料時發生錯誤: {e}")
            return False
    
    def read_data(self, sheet_id: str, range_name: str = 'Sheet1!A:Z') -> List[List[str]]:
        """
        從Google Sheets讀取資料
        
        Args:
            sheet_id: Google Sheets ID
            range_name: 讀取範圍
            
        Returns:
            讀取的資料
        """
        if not self.service:
            print("Google Sheets API 未初始化")
            return []
        
        try:
            result = self.service.spreadsheets().values().get(
                spreadsheetId=sheet_id,
                range=range_name
            ).execute()
            
            values = result.get('values', [])
            return values
            
        except HttpError as error:
            print(f"Google Sheets 讀取失敗: {error}")
            return []
        except Exception as e:
            print(f"讀取資料時發生錯誤: {e}")
            return []
    
    def create_sheet(self, title: str) -> str:
        """
        建立新的Google Sheets
        
        Args:
            title: 工作表標題
            
        Returns:
            新建立的工作表ID
        """
        if not self.service:
            print("Google Sheets API 未初始化")
            return ""
        
        try:
            spreadsheet = {
                'properties': {
                    'title': title
                },
                'sheets': [{
                    'properties': {
                        'title': '標案資料'
                    }
                }]
            }
            
            spreadsheet = self.service.spreadsheets().create(
                body=spreadsheet,
                fields='spreadsheetId'
            ).execute()
            
            sheet_id = spreadsheet.get('spreadsheetId')
            print(f"成功建立新的Google Sheets: {sheet_id}")
            return sheet_id
            
        except HttpError as error:
            print(f"建立Google Sheets失敗: {error}")
            return ""
        except Exception as e:
            print(f"建立工作表時發生錯誤: {e}")
            return ""
