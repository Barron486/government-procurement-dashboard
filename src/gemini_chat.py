"""
Gemini AI 對話模組
"""

import google.generativeai as genai
from typing import List, Dict, Any
from .config import Config

class GeminiChatBot:
    def __init__(self):
        self.config = Config()
        self.api_key = self.config.get_gemini_api_key()
        self.model = None
        self._initialize_model()
    
    def _initialize_model(self):
        """初始化Gemini模型"""
        if not self.api_key:
            print("未設定Gemini API金鑰")
            return
        
        try:
            genai.configure(api_key=self.api_key)
            self.model = genai.GenerativeModel('gemini-pro')
            print("Gemini AI 模型初始化成功")
        except Exception as e:
            print(f"Gemini AI 初始化失敗: {e}")
    
    def chat(self, user_input: str, procurement_data: List[Dict[str, Any]] = None) -> str:
        """
        與Gemini AI對話
        
        Args:
            user_input: 使用者輸入
            procurement_data: 標案資料（可選）
            
        Returns:
            AI回應
        """
        if not self.model:
            return "抱歉，Gemini AI 服務未初始化，請檢查API金鑰設定。"
        
        try:
            # 準備上下文資料
            context = self._prepare_context(procurement_data)
            
            # 組合提示詞
            prompt = f"""
你是一個專業的政府採購分析助手。請根據以下標案資料回答使用者的問題。

標案資料：
{context}

使用者問題：{user_input}

請提供詳細、準確且有用的回答。如果問題涉及標案分析，請提供具體的數據和見解。
如果沒有相關的標案資料，請說明並提供一般性的建議。
            """
            
            # 生成回應
            response = self.model.generate_content(prompt)
            return response.text
            
        except Exception as e:
            return f"生成回應時發生錯誤: {str(e)}"
    
    def _prepare_context(self, procurement_data: List[Dict[str, Any]]) -> str:
        """
        準備標案資料上下文
        
        Args:
            procurement_data: 標案資料列表
            
        Returns:
            格式化的上下文字串
        """
        if not procurement_data:
            return "目前沒有標案資料可供分析。"
        
        context_lines = []
        for i, tender in enumerate(procurement_data[:10], 1):  # 限制前10筆資料
            context_lines.append(f"""
標案 {i}:
- 名稱: {tender.get('標案名稱', 'N/A')}
- 機關: {tender.get('機關名稱', 'N/A')}
- 公告日期: {tender.get('公告日期', 'N/A')}
- 截止投標: {tender.get('截止投標時間', 'N/A')}
- 開標時間: {tender.get('開標時間', 'N/A')}
- 預算金額: {tender.get('預算金額', 'N/A')}
- 狀態: {tender.get('標案狀態', 'N/A')}
- 內容: {tender.get('標案內容', 'N/A')[:200]}...
            """)
        
        return "\n".join(context_lines)
    
    def analyze_tenders(self, procurement_data: List[Dict[str, Any]], analysis_type: str = "general") -> str:
        """
        分析標案資料
        
        Args:
            procurement_data: 標案資料列表
            analysis_type: 分析類型 (general, budget, timeline, organization)
            
        Returns:
            分析結果
        """
        if not self.model:
            return "抱歉，Gemini AI 服務未初始化。"
        
        try:
            context = self._prepare_context(procurement_data)
            
            analysis_prompts = {
                "general": "請對這些標案進行整體分析，包括趨勢、特點和建議。",
                "budget": "請分析這些標案的預算分布和金額趨勢。",
                "timeline": "請分析這些標案的時間安排和截止日期分布。",
                "organization": "請分析各機關的標案發布情況和特點。"
            }
            
            prompt = f"""
標案資料：
{context}

分析要求：{analysis_prompts.get(analysis_type, analysis_prompts['general'])}

請提供詳細的分析報告，包括數據洞察和實用建議。
            """
            
            response = self.model.generate_content(prompt)
            return response.text
            
        except Exception as e:
            return f"分析標案資料時發生錯誤: {str(e)}"
    
    def generate_summary(self, procurement_data: List[Dict[str, Any]]) -> str:
        """
        生成標案資料摘要
        
        Args:
            procurement_data: 標案資料列表
            
        Returns:
            摘要文字
        """
        if not procurement_data:
            return "目前沒有標案資料可供摘要。"
        
        try:
            # 統計資料
            total_tenders = len(procurement_data)
            organizations = list(set([t.get('機關名稱', '') for t in procurement_data if t.get('機關名稱')]))
            total_orgs = len(organizations)
            
            # 預算統計
            budgets = [t.get('預算金額', '') for t in procurement_data if t.get('預算金額')]
            budget_count = len([b for b in budgets if b])
            
            # 時間統計
            deadlines = [t.get('截止投標時間', '') for t in procurement_data if t.get('截止投標時間')]
            deadline_count = len([d for d in deadlines if d])
            
            summary = f"""
📊 標案資料摘要

總標案數：{total_tenders}
涉及機關：{total_orgs} 個
有預算資訊：{budget_count} 筆
有截止時間：{deadline_count} 筆

主要機關：
{', '.join(organizations[:5])}
            """
            
            return summary.strip()
            
        except Exception as e:
            return f"生成摘要時發生錯誤: {str(e)}"
