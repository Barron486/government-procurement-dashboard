# 配置檔案說明

## 1. Google API 認證設定

### 步驟 1: 建立 Google Cloud 專案
1. 前往 [Google Cloud Console](https://console.cloud.google.com/)
2. 建立新專案或選擇現有專案
3. 啟用以下 API：
   - Google Sheets API
   - Google Calendar API

### 步驟 2: 建立服務帳戶
1. 在 Google Cloud Console 中，前往「IAM 與管理」>「服務帳戶」
2. 點擊「建立服務帳戶」
3. 填寫服務帳戶詳細資訊
4. 在「角色」中新增：
   - Google Sheets API 編輯者
   - Google Calendar API 編輯者
5. 建立並下載 JSON 金鑰檔案
6. 將金鑰檔案重新命名為 `credentials.json` 並放在此目錄

### 步驟 3: 設定 OAuth 2.0 認證（可選）
如果您希望使用 OAuth 2.0 流程：
1. 在 Google Cloud Console 中，前往「API 與服務」>「憑證」
2. 點擊「建立憑證」>「OAuth 2.0 用戶端 ID」
3. 選擇「桌面應用程式」
4. 下載 JSON 檔案並重新命名為 `credentials.json`

## 2. Gemini AI 設定

1. 前往 [Google AI Studio](https://makersuite.google.com/app/apikey)
2. 建立新的 API 金鑰
3. 將金鑰複製到 `.env` 檔案中的 `GEMINI_API_KEY`

## 3. 環境變數設定

複製 `.env.example` 為 `.env` 並填入您的設定：

```bash
cp .env.example .env
```

編輯 `.env` 檔案，填入您的實際設定值。

## 4. Google Sheets 設定

1. 建立新的 Google Sheets 或使用現有的
2. 將 Google Sheets 的 ID 複製到 `.env` 檔案中的 `DEFAULT_SHEET_ID`
3. 確保服務帳戶有權限存取該 Google Sheets

## 5. 權限設定

確保您的 Google 帳戶有權限：
- 讀取和寫入 Google Sheets
- 建立和修改 Google Calendar 事件
- 使用 Gemini AI API
