# voice-normalize-speak

語音輸入正規化 + 語音回覆工具（第一版）。

兩個輕量、無外部依賴的 Python 腳本，解決「鍵盤不好用、改用語音輸入，但語音辨識錯字多」的問題，並讓 AI 能用中文語音把重點念給你聽。

## 功能

| 腳本 | 用途 |
|---|---|
| `speech_normalize.py` | 把語音辨識的錯字/簡體字，依金融與日常上下文訂正成正確繁體中文 |
| `speak.py` | 用 Windows SAPI 把文字用中文語音念出來（TTS） |

## 安裝

只需要 Python 3.8+，**不需要安裝任何套件**（`speak.py` 用 Windows 內建的 SAPI）。

```bash
# 直接複製整個資料夾到你的筆電即可使用
```

## 使用

### 1. 正規化文字

```bash
# 直接傳文字
python speech_normalize.py --text "台及電融资,鸿海权证,均线支撑"
# → 台積電融資,鴻海權證,均線支撐

# 從標準輸入讀取
echo "台及電" | python speech_normalize.py
```

### 2. 作為函式呼叫（供其他腳本 import）

```python
from speech_normalize import normalize
print(normalize("台及電今天融资增加"))   # → 台積電今天融資增加
```

### 3. 語音回覆（TTS）

```bash
python speak.py "全域語音技能就緒"
python speak.py --file 報告.txt
python speak.py --rate 5 "加快一點"
python speak.py --list-voices
```

## 正規化涵蓋範圍（第一版）

- **股票名稱**：台積電、鴻海、華邦電、聯發科、英業達、國泰金、台達電、聯電…
- **金融術語**：融資、融券、權證、期權、漲停、均線、支撐、壓力、法人預估、聯準會…
- **常用專有名詞**：GitHub、VS Code、Python、Flask、dashboard…
- **真實語音錯字**：筆店→筆電、證卷→證券、主角本→主腳本、窄入→載入…
- **簡體→繁體**：常用字（媽、攪、熱、鍋、雞、蔥、貓、蟬…）

> 正規化是**長期累積**的。發現新錯字，直接加進 `speech_normalize.py` 的 `CORRECTIONS` 或 `S2T` 字典即可。

## 加新規則

編輯 `speech_normalize.py`：

- 錯字修正 → 加進 `CORRECTIONS` 字典：`"錯字": "正確字"`
- 簡繁轉換 → 加進 `S2T` 字典：`"簡體": "繁體"`

改完直接跑 `python speech_normalize.py --text "..."` 驗證。

## 檔案結構

```
voice-normalize-speak/
├── speech_normalize.py   # 正規化核心
├── speak.py              # 語音回覆 (TTS)
├── SKILL.md              # VS Code 全域 skill 說明
├── test_normalize.py     # 測試
├── requirements.txt      # (無強制依賴)
├── .gitignore
└── README.md
```

## 授權

MIT
