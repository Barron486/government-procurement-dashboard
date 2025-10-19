# 🚀 部署到GitHub和Streamlit Cloud

## 📋 部署選項

### 選項1: Streamlit Cloud (推薦)

Streamlit Cloud 是最簡單的部署方式，完全免費且易於使用。

#### 步驟：

1. **上傳到GitHub**
   ```bash
   # 初始化Git倉庫
   git init
   
   # 添加所有檔案
   git add .
   
   # 提交變更
   git commit -m "Initial commit: 政府採購戰情儀表板"
   
   # 連接到GitHub倉庫
   git remote add origin https://github.com/你的用戶名/政府採購戰情儀表板.git
   
   # 推送到GitHub
   git push -u origin main
   ```

2. **部署到Streamlit Cloud**
   - 前往 [share.streamlit.io](https://share.streamlit.io)
   - 使用GitHub帳號登入
   - 點擊 "New app"
   - 選擇您的GitHub倉庫
   - 設定：
     - Repository: 你的用戶名/政府採購戰情儀表板
     - Branch: main
     - Main file path: streamlit_app.py
   - 點擊 "Deploy!"

3. **設定環境變數**
   在Streamlit Cloud的應用設定中，添加以下環境變數：
   ```
   GEMINI_API_KEY=你的Gemini_API金鑰
   DEFAULT_SHEET_ID=你的Google_Sheets_ID
   ```

### 選項2: GitHub Pages + Streamlit

如果您想要自定義域名或更多控制權。

#### 步驟：

1. **建立GitHub倉庫**
   - 在GitHub上建立新倉庫
   - 上傳所有檔案

2. **設定GitHub Actions**
   - 檔案 `.github/workflows/deploy.yml` 已準備好
   - 推送到main分支會自動觸發部署

3. **設定Secrets**
   在GitHub倉庫設定中添加：
   - `GEMINI_API_KEY`
   - `DEFAULT_SHEET_ID`
   - `STREAMLIT_APP_URL`

### 選項3: 本地部署

如果您想要在本地運行。

#### 步驟：

1. **安裝依賴**
   ```bash
   pip install -r requirements.txt
   ```

2. **設定環境變數**
   ```bash
   cp .env.example .env
   # 編輯 .env 檔案
   ```

3. **執行程式**
   ```bash
   streamlit run main.py
   ```

## 🔧 部署前準備

### 1. 準備API金鑰

#### Gemini AI API
- 前往 [Google AI Studio](https://makersuite.google.com/app/apikey)
- 建立新的API金鑰
- 複製金鑰備用

#### Google API (可選)
- 前往 [Google Cloud Console](https://console.cloud.google.com/)
- 建立專案並啟用API
- 下載認證檔案

### 2. 準備Google Sheets

- 建立新的Google Sheets
- 複製Sheet ID (從URL中取得)
- 設定適當的權限

## 📱 部署後功能

部署成功後，您的應用將提供：

- ✅ **線上存取**: 任何地方都可以使用
- ✅ **自動更新**: 推送到GitHub會自動重新部署
- ✅ **免費使用**: Streamlit Cloud完全免費
- ✅ **安全**: 環境變數安全儲存
- ✅ **可擴展**: 支援大量使用者同時使用

## 🛠️ 故障排除

### 常見問題：

1. **部署失敗**
   - 檢查 `streamlit_app.py` 檔案是否存在
   - 確認所有依賴都在 `requirements.txt` 中

2. **API錯誤**
   - 檢查環境變數是否正確設定
   - 確認API金鑰有效

3. **權限問題**
   - 檢查Google Sheets權限設定
   - 確認服務帳戶有適當權限

### 檢查部署狀態：

```bash
# 檢查Git狀態
git status

# 查看提交歷史
git log --oneline

# 檢查遠端倉庫
git remote -v
```

## 📞 支援

如果遇到部署問題：

1. 檢查 [Streamlit Cloud 文檔](https://docs.streamlit.io/streamlit-community-cloud)
2. 查看 [GitHub Actions 文檔](https://docs.github.com/en/actions)
3. 提交 Issue 到專案倉庫

---

**注意**: 部署到Streamlit Cloud時，請確保不要將敏感資訊（如API金鑰）直接寫在程式碼中，而是使用環境變數。
