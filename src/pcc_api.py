"""
政府採購網API串接模組
"""

import requests
import json
from datetime import datetime, timedelta
from typing import List, Dict, Any
from .config import Config

class PCCAPIClient:
    def __init__(self):
        self.config = Config()
        self.base_url = self.config.get_pcc_api_url()
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
    
    def search_tenders(self, keyword: str, start_date: datetime.date, end_date: datetime.date) -> List[Dict[str, Any]]:
        """
        搜尋標案資料
        
        Args:
            keyword: 搜尋關鍵字
            start_date: 開始日期
            end_date: 結束日期
            
        Returns:
            標案資料列表
        """
        try:
            # 根據參考的API結構，搜尋標案
            params = {
                'q': keyword,
                'start_date': start_date.strftime('%Y-%m-%d'),
                'end_date': end_date.strftime('%Y-%m-%d')
            }
            
            response = self.session.get(f"{self.base_url}/tenders", params=params)
            response.raise_for_status()
            
            data = response.json()
            
            # 處理API回應資料
            tenders = []
            if isinstance(data, dict) and 'data' in data:
                raw_tenders = data['data']
            elif isinstance(data, list):
                raw_tenders = data
            else:
                raw_tenders = []
            
            for tender in raw_tenders:
                processed_tender = self._process_tender_data(tender)
                if processed_tender:
                    tenders.append(processed_tender)
            
            return tenders
            
        except requests.exceptions.RequestException as e:
            print(f"API請求失敗: {e}")
            return []
        except Exception as e:
            print(f"處理資料時發生錯誤: {e}")
            return []
    
    def _process_tender_data(self, raw_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        處理原始標案資料，轉換為標準格式
        
        Args:
            raw_data: 原始API資料
            
        Returns:
            處理後的標案資料
        """
        try:
            # 根據實際API回應結構調整欄位對應
            processed = {
                '標案名稱': raw_data.get('title', ''),
                '機關名稱': raw_data.get('org_name', ''),
                '公告日期': raw_data.get('announce_date', ''),
                '截止投標時間': raw_data.get('deadline', ''),
                '開標時間': raw_data.get('opening_time', ''),
                '預算金額': raw_data.get('budget', ''),
                '標案狀態': raw_data.get('status', ''),
                '標案編號': raw_data.get('tender_id', ''),
                '聯絡人': raw_data.get('contact', ''),
                '聯絡電話': raw_data.get('phone', ''),
                '標案網址': raw_data.get('url', ''),
                '標案內容': raw_data.get('description', ''),
                '搜尋關鍵字': raw_data.get('search_keyword', ''),
                '建立時間': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            }
            
            return processed
            
        except Exception as e:
            print(f"處理標案資料時發生錯誤: {e}")
            return None
    
    def get_tender_details(self, tender_id: str) -> Dict[str, Any]:
        """
        取得標案詳細資料
        
        Args:
            tender_id: 標案編號
            
        Returns:
            標案詳細資料
        """
        try:
            response = self.session.get(f"{self.base_url}/tenders/{tender_id}")
            response.raise_for_status()
            
            return response.json()
            
        except requests.exceptions.RequestException as e:
            print(f"取得標案詳細資料失敗: {e}")
            return {}
    
    def search_by_organization(self, org_name: str, start_date: datetime.date, end_date: datetime.date) -> List[Dict[str, Any]]:
        """
        依機關名稱搜尋標案
        
        Args:
            org_name: 機關名稱
            start_date: 開始日期
            end_date: 結束日期
            
        Returns:
            標案資料列表
        """
        try:
            params = {
                'org_name': org_name,
                'start_date': start_date.strftime('%Y-%m-%d'),
                'end_date': end_date.strftime('%Y-%m-%d')
            }
            
            response = self.session.get(f"{self.base_url}/tenders", params=params)
            response.raise_for_status()
            
            data = response.json()
            tenders = []
            
            if isinstance(data, dict) and 'data' in data:
                raw_tenders = data['data']
            elif isinstance(data, list):
                raw_tenders = data
            else:
                raw_tenders = []
            
            for tender in raw_tenders:
                processed_tender = self._process_tender_data(tender)
                if processed_tender:
                    tenders.append(processed_tender)
            
            return tenders
            
        except requests.exceptions.RequestException as e:
            print(f"依機關搜尋失敗: {e}")
            return []
