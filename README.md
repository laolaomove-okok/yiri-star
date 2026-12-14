# 一日巨星 One-Day Superstar

用手機 Safari 打開網站，出道成為偶像：私信訂閱、模擬直播（前鏡頭只在本機顯示，不會上傳）、視訊簽售會。所有粉絲與觀眾皆為模擬。

Play: https://laolaomove-okok.github.io/yiri-star/

## 內容包（台詞與介面文字）

所有粉絲台詞與介面文字都放在 `content/` 的 JSON 檔，支援繁中、英、日、韓四種語言。

- **在 App 裡改**：「我的 → 設定 → 內容包管理」可以匯出、匯入、還原預設，匯入時會自動檢查格式。
- **改內建預設**：編輯 `content/*.json` → `python3 tools/check_i18n.py` → `python3 tools/build_pack.py`。
- 完整說明：[CONTENT_PACK_GUIDE.md](CONTENT_PACK_GUIDE.md)
- 主題包範例：`content/themes/`


## 音效來源（CC0 公共領域）

- 演唱會歡呼：Freesound #397434「Crowd Cheer」by FoolBoyMedia（CC0）
- 演唱會尖叫：BigSoundBank #0236、#0237「Shouts and Applauses of Teens」by Denis Chardonnet（CC0）
