---
name: voice-normalize-speak
description: "語音正規化 + 語音回覆。USE WHEN: 用戶用口語/語音輸入文字需要訂正錯別字; 用戶要求用中文語音回答; 盤中快速記錄想法; 正規化金融術語; 同音字修正; 簡體轉繁體; TTS 朗讀; 語音回答; 念出來; 聽重點。ALWAYS: 用戶的訊息含金融/股票口語內容時, 先正規化再處理; 回答重要結論時, 用 speak.py 語音朗讀重點。"
---

# 語音正規化 + 語音回覆 (Voice Normalize & Speak)

## 功能

1. **語音正規化** (`speech_normalize.py`): 訂正語音辨識的錯別字 (同音字/近音字/簡體字)
2. **語音回覆** (`speak.py`): 將回答重點用中文語音朗讀, 讓用戶不用盯畫面

## 使用時機

### 正規化 (輸入端)
- 用戶貼上口語/語音辨識文字 → 先正規化再處理
- 金融術語、股票名稱、簡體字 → 自動修正
- 例: "台及電融资增加" → "台積電融資增加"

### 語音回覆 (輸出端)
- 回答重要結論/總結時 → 用 `speak.py` 朗讀重點
- 用戶要求「念出來」「語音回答」「聽重點」→ 立即朗讀
- 長篇技術說明 → 先朗讀摘要, 細節留文字

## 指令

### 正規化
```powershell
# 直接正規化
python speech_normalize.py --text "台及電 融资 权证"

# 其他腳本 import
from speech_normalize import normalize
normalize("台及電 融资")   # → "台積電 融資"
```

### 語音回覆
```powershell
# 朗讀文字
python speak.py "台積電今天融資增加"

# 朗讀檔案
python speak.py --file result.txt

# 調整語速/音量
python speak.py "重點摘要" --rate 2 --volume 100
```

## 工作流程

### 處理用戶口語輸入
1. 偵測用戶訊息是否含口語/語音辨識特徵 (錯別字、簡體字、口語詞)
2. 用 `normalize()` 正規化
3. 以正規化後的內容理解意圖並執行任務

### 回答用戶
1. 完成任務/分析後, 準備一段 1-3 句的中文重點摘要
2. 用 `speak.py` 朗讀摘要 (讓用戶聽到重點)
3. 完整細節仍寫在文字回覆中 (供事後參考)

## 注意事項

- `speak.py` 使用 Windows SAPI, 離線運作, 不需 API key
- 若系統無中文語音, 會用預設語音 (可能英文腔), 建議在 Windows 設定安裝中文語音
- 正規化字典在 `speech_normalize.py` 的 `CORRECTIONS` 字典, 可隨時擴充
- 語音朗讀會阻塞終端 (直到念完), 長文字建議先摘要再朗讀
