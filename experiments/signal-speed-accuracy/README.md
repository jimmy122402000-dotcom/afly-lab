# Speed vs Accuracy｜手速與準確率

A modeled comparison using the Signal Switch game's 15-second scoring rules: correct +1, trap −1, immediate next opportunity after a click. Fixed interval and independent random error on each attempt. This is not a human study or a browser benchmark.

| Profile | Interval | Trap error | 1,000-round mean |
|---|---:|---:|---:|
| Fast 快手 | 180 ms | 35% | 24.856 |
| Careful 穩手 | 320 ms | 3% | 43.232 |

Run `python3 simulate.py` from this folder; Python standard library only. Seeds 0–999 make results reproducible. Four assertions test perfect, all-trap, slow, and repeatability scenarios. The careful profile scored 18.376 more on average under these assumptions; this does not prove careful strategy always wins.

中文：兩種假設的玩家各模擬一千場，並非真人實驗。此規則及參數下，較慢且少失誤的玩家平均分數較高。
