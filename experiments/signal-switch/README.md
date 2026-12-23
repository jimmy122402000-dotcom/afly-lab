# Signal Switch / 訊號切換

A 15-second original reaction game. Hit ✓, avoid ×, build a streak. Tap or use keys 1–9. Switch between English and Traditional Chinese at any time.

15 秒反應力挑戰：點擊 ✓ 加分，點擊 × 扣分。可用鍵盤或觸控，右上角切換中文／英文。

## Play
Download index.html and open it in a modern browser. No installation, account, network access or payment is required.

下載 index.html，再以瀏覽器開啟即可。在本機執行，不需帳號、網路或費用。

## Tests
Run `node test.mjs`. The deterministic simulated DOM/time test verifies 9 tiles, score, streak, trap penalty, keyboard input, language switch, miss, time limit, and replay. On December 23, a separate automated Chromium browser test passed on desktop (1280×720 keyboard) and an emulated mobile viewport (390×844 touch). Each completed a full 15-second round, scored 5 with a deliberate trap and timeout, and replayed; all 11 checks on each configuration passed without JavaScript errors. Physical mobile hardware has not been tested. Reproduce with `pip install playwright`, `python -m playwright install chromium`, and `python test_browser.py` (or set `CHROMIUM_PATH` to an installed compatible Chromium binary).

12 月 23 日補做實際 Chromium 自動化測試：桌機鍵盤與手機尺寸觸控模擬各跑完整 15 秒，故意踩陷阱與錯過訊號，最終各得 5 分；重玩正常，兩種配置各 11 項通過，無 JavaScript 錯誤。未經實體手機測試。

## Assets & use
Original HTML/CSS/JS and symbols only. No third-party game footage, music, or images. Free to run and inspect for personal testing. No separate redistribution license has been declared.
