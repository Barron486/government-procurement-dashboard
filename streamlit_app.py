#!/usr/bin/env python3
"""
Streamlit Cloud 部署版本
台灣政府採購網API串接程式
"""

import os
import json
import streamlit as st
from datetime import datetime, timedelta
import pandas as pd

# 檢查是否在Streamlit Cloud環境中
if 'STREAMLIT_CLOUD' in os.environ:
    # 在Streamlit Cloud中，使用環境變數
    from dotenv import load_dotenv
    load_dotenv()

from src.pcc_api import PCCAPIClient
from src.google_sheets import GoogleSheetsManager
from src.google_calendar import GoogleCalendarManager
from src.gemini_chat import GeminiChatBot
from src.config import Config

class GovernmentProcurementDashboard:
    def __init__(self):
        self.config = Config()
        self.pcc_client = PCCAPIClient()
        self.sheets_manager = GoogleSheetsManager()
        self.calendar_manager = GoogleCalendarManager()
        self.gemini_bot = GeminiChatBot()
        
    def run(self):
        st.set_page_config(
            page_title="政府採購戰情儀表板",
            page_icon="🏛️",
            layout="wide"
        )
        
        st.title("🏛️ 政府採購戰情儀表板")
        st.markdown("---")
        
        # 側邊欄設定
        with st.sidebar:
            st.header("⚙️ 設定")
            
            # 關鍵字設定
            keywords = st.text_area(
                "標案關鍵字 (每行一個)",
                value="\n".join(self.config.get_keywords()),
                help="輸入要搜尋的標案關鍵字，每行一個"
            )
            
            # 時間範圍設定
            col1, col2 = st.columns(2)
            with col1:
                start_date = st.date_input(
                    "開始日期",
                    value=datetime.now().date() - timedelta(days=30)
                )
            with col2:
                end_date = st.date_input(
                    "結束日期",
                    value=datetime.now().date()
                )
            
            # Google Sheets設定
            st.subheader("📊 Google Sheets設定")
            sheet_id = st.text_input("Google Sheets ID", value=self.config.get_sheet_id())
            
            # 執行按鈕
            if st.button("🔍 搜尋標案", type="primary"):
                self.search_and_update(keywords, start_date, end_date, sheet_id)
        
        # 主要內容區域
        tab1, tab2, tab3 = st.tabs(["📋 標案列表", "📊 戰情儀表板", "🤖 AI助手"])
        
        with tab1:
            self.show_procurement_list()
            
        with tab2:
            self.show_dashboard()
            
        with tab3:
            self.show_ai_chat()
    
    def search_and_update(self, keywords, start_date, end_date, sheet_id):
        """搜尋標案並更新到Google Sheets"""
        try:
            with st.spinner("正在搜尋標案資料..."):
                # 解析關鍵字
                keyword_list = [k.strip() for k in keywords.split('\n') if k.strip()]
                
                # 搜尋標案
                results = []
                for keyword in keyword_list:
                    data = self.pcc_client.search_tenders(
                        keyword=keyword,
                        start_date=start_date,
                        end_date=end_date
                    )
                    results.extend(data)
                
                if results:
                    # 更新Google Sheets
                    if sheet_id:
                        self.sheets_manager.update_sheet(sheet_id, results)
                    
                    # 更新行事曆
                    self.calendar_manager.add_tender_events(results)
                    
                    st.success(f"成功找到 {len(results)} 筆標案資料！")
                    st.session_state['procurement_data'] = results
                else:
                    st.warning("未找到符合條件的標案資料")
                    
        except Exception as e:
            st.error(f"搜尋失敗: {str(e)}")
    
    def show_procurement_list(self):
        """顯示標案列表"""
        if 'procurement_data' in st.session_state:
            data = st.session_state['procurement_data']
            df = pd.DataFrame(data)
            st.dataframe(df, use_container_width=True)
        else:
            st.info("請先在側邊欄設定搜尋條件並點擊「搜尋標案」")
    
    def show_dashboard(self):
        """顯示戰情儀表板"""
        st.subheader("📊 標案統計")
        
        if 'procurement_data' in st.session_state:
            data = st.session_state['procurement_data']
            df = pd.DataFrame(data)
            
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.metric("總標案數", len(df))
            
            with col2:
                current_month = datetime.now().strftime('%Y-%m')
                monthly_count = len(df[df['公告日期'].str.contains(current_month, na=False)])
                st.metric("本月標案", monthly_count)
            
            with col3:
                st.metric("即將截止", len(df[df['截止投標時間'].notna()]))
            
            with col4:
                st.metric("已開標", len(df[df['開標時間'].notna()]))
            
            # 圖表區域
            st.subheader("📈 趨勢分析")
            # 這裡可以加入更多圖表
        else:
            st.info("請先搜尋標案資料以顯示儀表板")
    
    def show_ai_chat(self):
        """顯示AI對話介面"""
        st.subheader("🤖 Gemini AI 助手")
        
        if 'procurement_data' in st.session_state:
            data = st.session_state['procurement_data']
            
            # 初始化聊天歷史
            if "messages" not in st.session_state:
                st.session_state.messages = []
            
            # 顯示聊天歷史
            for message in st.session_state.messages:
                with st.chat_message(message["role"]):
                    st.markdown(message["content"])
            
            # 聊天輸入
            if prompt := st.chat_input("詢問標案相關問題..."):
                # 添加使用者訊息
                st.session_state.messages.append({"role": "user", "content": prompt})
                with st.chat_message("user"):
                    st.markdown(prompt)
                
                # 生成AI回應
                with st.chat_message("assistant"):
                    with st.spinner("AI正在思考..."):
                        response = self.gemini_bot.chat(prompt, data)
                        st.markdown(response)
                        st.session_state.messages.append({"role": "assistant", "content": response})
        else:
            st.info("請先搜尋標案資料以啟用AI助手功能")

if __name__ == "__main__":
    app = GovernmentProcurementDashboard()
    app.run()
