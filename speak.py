#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
語音回覆工具 (Text-to-Speech)
==============================
用途: 將文字轉為中文語音輸出, 讓用戶不用盯畫面就能聽到重點。

使用方式:
  1. 直接執行:
       python speak.py "台積電今天融資增加"
       python speak.py --file result.txt

  2. 其他腳本 import:
       from speak import speak
       speak("台積電今天融資增加")

  3. 搭配 speech_normalize:
       from speech_normalize import normalize
       from speak import speak
       text = normalize("台及電融资增加")
       speak(text)

技術: Windows SAPI (System.Speech), 離線, 不需 API key。
"""

import subprocess
import sys
import os


def speak(text, rate=0, volume=100):
    """
    將文字轉為語音輸出 (Windows SAPI)。

    參數:
        text: 要朗讀的文字
        rate: 語速 (-10 ~ 10, 0=正常)
        volume: 音量 (0~100)
    """
    if not text or not isinstance(text, str):
        return

    # 用 PowerShell 呼叫 Windows SAPI
    # 轉義雙引號
    escaped = text.replace('"', '`"')

    ps_script = f'''
Add-Type -AssemblyName System.Speech
$synth = New-Object System.Speech.Synthesis.SpeechSynthesizer
$synth.Rate = {rate}
$synth.Volume = {volume}
$synth.Speak("{escaped}")
'''

    try:
        subprocess.run(
            ["powershell", "-NoProfile", "-NonInteractive", "-Command", ps_script],
            capture_output=True,
            timeout=120,
        )
    except subprocess.TimeoutExpired:
        print("⚠️ 語音輸出逾時")
    except Exception as e:
        print(f"⚠️ 語音輸出失敗: {e}")


def speak_file(filepath):
    """朗讀檔案內容"""
    if not os.path.exists(filepath):
        print(f"❌ 檔案不存在: {filepath}")
        return
    with open(filepath, encoding="utf-8") as f:
        text = f.read()
    speak(text)


def list_voices():
    """列出可用的中文語音"""
    ps_script = '''
Add-Type -AssemblyName System.Speech
$synth = New-Object System.Speech.Synthesis.SpeechSynthesizer
$synth.InstalledVoice | ForEach-Object { "$($_.Name) [$($_.Culture)]" }
'''
    result = subprocess.run(
        ["powershell", "-NoProfile", "-NonInteractive", "-Command", ps_script],
        capture_output=True,
        text=True,
        timeout=15,
    )
    voices = result.stdout.strip()
    if voices:
        print("已安裝語音:")
        print(voices)
    else:
        print("⚠️ 未找到語音, 請在 Windows 設定 > 時間與語言 > 語音 中安裝")


def main():
    import argparse
    parser = argparse.ArgumentParser(description="語音回覆工具 (TTS)")
    parser.add_argument("text", nargs="?", help="要朗讀的文字")
    parser.add_argument("--file", type=str, help="朗讀檔案內容")
    parser.add_argument("--rate", type=int, default=0, help="語速 (-10~10)")
    parser.add_argument("--volume", type=int, default=100, help="音量 (0~100)")
    parser.add_argument("--list-voices", action="store_true", help="列出中文語音")
    args = parser.parse_args()

    if args.list_voices:
        list_voices()
    elif args.file:
        speak_file(args.file)
    elif args.text:
        speak(args.text, rate=args.rate, volume=args.volume)
    else:
        # 從 stdin 讀取
        text = sys.stdin.read().strip()
        if text:
            speak(text, rate=args.rate, volume=args.volume)


if __name__ == "__main__":
    main()
