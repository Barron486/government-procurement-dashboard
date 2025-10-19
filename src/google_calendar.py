"""
Google Calendar 整合模組
"""

import os
from datetime import datetime, timedelta
from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from typing import List, Dict, Any
from .config import Config

class GoogleCalendarManager:
    def __init__(self):
        self.config = Config()
        self.service = None
        self._authenticate()
    
    def _authenticate(self):
        """Google Calendar API 認證"""
        SCOPES = ['https://www.googleapis.com/auth/calendar']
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
            self.service = build('calendar', 'v3', credentials=creds)
        except Exception as e:
            print(f"Google Calendar API 初始化失敗: {e}")
    
    def add_tender_events(self, tenders: List[Dict[str, Any]]) -> bool:
        """
        將標案資料新增到Google Calendar
        
        Args:
            tenders: 標案資料列表
            
        Returns:
            是否成功新增
        """
        if not self.service:
            print("Google Calendar API 未初始化")
            return False
        
        success_count = 0
        
        for tender in tenders:
            try:
                # 新增截止投標時間事件
                if tender.get('截止投標時間'):
                    self._create_calendar_event(
                        title=f"【標案截止】{tender.get('標案名稱', '')}",
                        description=self._format_tender_description(tender),
                        event_time=tender.get('截止投標時間'),
                        event_type="deadline"
                    )
                    success_count += 1
                
                # 新增開標時間事件
                if tender.get('開標時間'):
                    self._create_calendar_event(
                        title=f"【標案開標】{tender.get('標案名稱', '')}",
                        description=self._format_tender_description(tender),
                        event_time=tender.get('開標時間'),
                        event_type="opening"
                    )
                    success_count += 1
                    
            except Exception as e:
                print(f"新增標案事件失敗: {e}")
                continue
        
        print(f"成功新增 {success_count} 個行事曆事件")
        return success_count > 0
    
    def _create_calendar_event(self, title: str, description: str, event_time: str, event_type: str):
        """
        建立行事曆事件
        
        Args:
            title: 事件標題
            description: 事件描述
            event_time: 事件時間
            event_type: 事件類型 (deadline/opening)
        """
        try:
            # 解析時間
            if isinstance(event_time, str):
                # 嘗試解析不同格式的時間
                time_formats = [
                    '%Y-%m-%d %H:%M:%S',
                    '%Y-%m-%d %H:%M',
                    '%Y-%m-%d',
                    '%Y/%m/%d %H:%M:%S',
                    '%Y/%m/%d %H:%M',
                    '%Y/%m/%d'
                ]
                
                event_datetime = None
                for fmt in time_formats:
                    try:
                        event_datetime = datetime.strptime(event_time, fmt)
                        break
                    except ValueError:
                        continue
                
                if not event_datetime:
                    print(f"無法解析時間格式: {event_time}")
                    return
            else:
                event_datetime = event_time
            
            # 設定事件時間
            start_time = event_datetime.isoformat() + 'Z'
            end_time = (event_datetime + timedelta(hours=1)).isoformat() + 'Z'
            
            # 根據事件類型設定顏色
            color_id = '11' if event_type == 'deadline' else '10'  # 紅色為截止，綠色為開標
            
            event = {
                'summary': title,
                'description': description,
                'start': {
                    'dateTime': start_time,
                    'timeZone': 'Asia/Taipei',
                },
                'end': {
                    'dateTime': end_time,
                    'timeZone': 'Asia/Taipei',
                },
                'colorId': color_id,
                'reminders': {
                    'useDefault': False,
                    'overrides': [
                        {'method': 'email', 'minutes': 24 * 60},  # 1天前提醒
                        {'method': 'popup', 'minutes': 60},       # 1小時前提醒
                    ],
                },
            }
            
            # 建立事件
            created_event = self.service.events().insert(
                calendarId='primary',
                body=event
            ).execute()
            
            print(f"成功建立行事曆事件: {created_event.get('htmlLink')}")
            
        except HttpError as error:
            print(f"建立行事曆事件失敗: {error}")
        except Exception as e:
            print(f"處理事件時間時發生錯誤: {e}")
    
    def _format_tender_description(self, tender: Dict[str, Any]) -> str:
        """
        格式化標案描述
        
        Args:
            tender: 標案資料
            
        Returns:
            格式化的描述文字
        """
        description = f"""
標案名稱: {tender.get('標案名稱', '')}
機關名稱: {tender.get('機關名稱', '')}
標案編號: {tender.get('標案編號', '')}
預算金額: {tender.get('預算金額', '')}
標案狀態: {tender.get('標案狀態', '')}
聯絡人: {tender.get('聯絡人', '')}
聯絡電話: {tender.get('聯絡電話', '')}
標案網址: {tender.get('標案網址', '')}

標案內容:
{tender.get('標案內容', '')}
        """.strip()
        
        return description
    
    def list_events(self, time_min: datetime = None, time_max: datetime = None, max_results: int = 10) -> List[Dict[str, Any]]:
        """
        列出行事曆事件
        
        Args:
            time_min: 開始時間
            time_max: 結束時間
            max_results: 最大結果數
            
        Returns:
            事件列表
        """
        if not self.service:
            print("Google Calendar API 未初始化")
            return []
        
        try:
            if time_min is None:
                time_min = datetime.utcnow()
            
            events_result = self.service.events().list(
                calendarId='primary',
                timeMin=time_min.isoformat() + 'Z',
                timeMax=time_max.isoformat() + 'Z' if time_max else None,
                maxResults=max_results,
                singleEvents=True,
                orderBy='startTime'
            ).execute()
            
            events = events_result.get('items', [])
            return events
            
        except HttpError as error:
            print(f"列出行事曆事件失敗: {error}")
            return []
        except Exception as e:
            print(f"查詢事件時發生錯誤: {e}")
            return []
