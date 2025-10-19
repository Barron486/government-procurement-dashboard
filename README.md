# 🏛️ 政府採購戰情儀表板

一個整合台灣政府採購網API、Google Sheets、Google Calendar和Gemini AI的智能標案管理系統。

## ✨ 功能特色

- 🔍 **智能標案搜尋**: 支援關鍵字、機關名稱、時間範圍等多種搜尋方式
- 📊 **戰情儀表板**: 即時統計標案數據，提供視覺化分析
- 📅 **行事曆整合**: 自動將標案截止時間和開標時間加入Google Calendar
- 📋 **Google Sheets整合**: 將標案資料同步到Google Sheets進行進一步分析
- 🤖 **AI助手**: 整合Gemini AI，提供智能問答和標案分析
- ⚙️ **靈活配置**: 支援自定義關鍵字、時間範圍等設定

## 🚀 快速開始

### 1. 安裝依賴

```bash
pip install -r requirements.txt
```

### 2. 設定環境變數

```bash
cp .env.example .env
```

編輯 `.env` 檔案，填入您的API金鑰和設定：

```env
# Google API 設定
GOOGLE_SHEETS_CREDENTIALS_FILE=config/credentials.json
GOOGLE_CALENDAR_CREDENTIALS_FILE=config/credentials.json
GOOGLE_SHEETS_TOKEN_FILE=config/token.json
GOOGLE_CALENDAR_TOKEN_FILE=config/token.json

# Gemini AI 設定
GEMINI_API_KEY=your_gemini_api_key_here

# Google Sheets 設定
DEFAULT_SHEET_ID=your_google_sheet_id_here

# 政府採購網 API 設定
PCC_API_BASE_URL=https://pcc.g0v.ronny.tw/api
```

### 3. 設定Google API認證

請參考 `config/README.md` 的詳細說明設定Google API認證。

### 4. 執行程式

```bash
streamlit run main.py
```

程式將在瀏覽器中開啟，預設網址為 `http://localhost:8501`

## 📖 使用說明

### 基本操作

1. **設定搜尋條件**
   - 在側邊欄輸入要搜尋的標案關鍵字（每行一個）
   - 選擇搜尋的時間範圍
   - 輸入Google Sheets ID

2. **搜尋標案**
   - 點擊「🔍 搜尋標案」按鈕
   - 系統會自動搜尋並將結果同步到Google Sheets和Google Calendar

3. **查看結果**
   - **標案列表**: 查看所有搜尋到的標案資料
   - **戰情儀表板**: 查看統計數據和趨勢分析
   - **AI助手**: 與Gemini AI對話，詢問標案相關問題

### 進階功能

#### Google Sheets整合
- 標案資料會自動同步到指定的Google Sheets
- 支援清空重寫和追加兩種模式
- 包含完整的標案資訊欄位

#### Google Calendar整合
- 自動將標案截止時間和開標時間加入行事曆
- 設定提醒通知（1天前和1小時前）
- 使用不同顏色區分截止和開標事件

#### AI助手功能
- 基於Gemini AI的智能對話
- 支援標案資料分析和查詢
- 提供摘要和趨勢分析

## 🏗️ 專案結構

```
government_procurement_dashboard/
├── main.py                 # 主程式入口
├── requirements.txt        # Python依賴套件
├── .env.example           # 環境變數範例
├── README.md              # 專案說明
├── config/                # 配置檔案目錄
│   ├── README.md          # 配置說明
│   └── credentials.json   # Google API認證檔案（需自行設定）
├── src/                   # 原始碼目錄
│   ├── __init__.py
│   ├── config.py          # 配置管理
│   ├── pcc_api.py         # 政府採購網API
│   ├── google_sheets.py   # Google Sheets整合
│   ├── google_calendar.py # Google Calendar整合
│   └── gemini_chat.py     # Gemini AI對話
└── data/                  # 資料目錄
```

## 🔧 技術架構

- **前端**: Streamlit
- **後端**: Python 3.8+
- **API整合**: 
  - 政府採購網API (https://pcc.g0v.ronny.tw/api)
  - Google Sheets API
  - Google Calendar API
  - Gemini AI API
- **資料處理**: Pandas
- **認證**: Google OAuth 2.0

## 📝 注意事項

1. **API限制**: 政府採購網API可能有請求頻率限制，請適度使用
2. **認證設定**: 確保Google API認證檔案正確設定
3. **權限管理**: 確保服務帳戶有足夠的權限存取Google服務
4. **資料更新**: 標案資料會即時更新，建議定期重新搜尋

## 🤝 貢獻

歡迎提交Issue和Pull Request來改善這個專案！

## 📄 授權

本專案基於MIT授權條款開源。

## 🙏 致謝

- 感謝 [pcc.g0v.ronny.tw](https://pcc.g0v.ronny.tw/) 提供政府採購網API
- 感謝 Google 提供的各種API服務
- 感謝開源社群的貢獻

## 📞 支援

如有問題或建議，請透過以下方式聯繫：

- 提交GitHub Issue
- 發送Email至專案維護者

---

**免責聲明**: 本專案僅供學習和研究使用，請遵守相關API的使用條款和資料來源的著作權聲明。
