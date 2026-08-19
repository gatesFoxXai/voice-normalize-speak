#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""測試 speech_normalize.normalize() 的基本案例。

執行: python test_normalize.py
"""

from speech_normalize import normalize

CASES = [
    # (輸入, 期望輸出)
    ("台及電融资", "台積電融資"),
    ("鸿海权证", "鴻海權證"),
    ("均线支撑", "均線支撐"),
    ("bit hub", "GitHub"),
    ("vs code", "VS Code"),
    ("筆店還原", "筆電還原"),
    ("證卷登入", "證券登入"),
    ("主角本卡住", "主腳本卡住"),
    ("窄入 dll", "載入 dll"),
    ("低著腳踏車", "騎著腳踏車"),
    ("住了一鍋湯", "煮了一鍋湯"),
    ("关着手机看新闻", "關著手機看新聞"),
]


def main():
    passed = 0
    failed = 0
    for src, expected in CASES:
        got = normalize(src)
        ok = got == expected
        mark = "✅" if ok else "❌"
        print(f"{mark} {src!r:24} → {got!r:24} (期望 {expected!r})")
        if ok:
            passed += 1
        else:
            failed += 1

    print(f"\n結果: {passed} 通過, {failed} 失敗")
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
