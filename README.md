# 一日巨星 One-Day Superstar

用手機 Safari 打開網站，出道成為偶像：私信訂閱、模擬直播（前鏡頭只在本機顯示，不會上傳）、視訊簽售會。所有粉絲與觀眾皆為模擬。

Play: https://laolaomove-okok.github.io/yiri-star/

## 內容包（台詞與介面文字）

所有粉絲台詞與介面文字都放在 `content/` 的 JSON 檔，支援繁中、英、日、韓四種語言。

- **在 App 裡改**：「我的 → 設定 → 內容包管理」可以匯出、匯入、還原預設，匯入時會自動檢查格式。
- **改內建預設**：編輯 `content/*.json` → `python3 tools/check_i18n.py` → `python3 tools/build_pack.py`。
- 完整說明：[CONTENT_PACK_GUIDE.md](CONTENT_PACK_GUIDE.md)
- 主題包範例：`content/themes/`


## 音效來源（全部 CC0 公共領域，freesound.org）

放在 `media/sfx/`，已裁切並統一音量。

| 檔案 | 原始音效 | 作者 |
|---|---|---|
| applause.mp3 | Large crowd applause（#160493） | Bansemer |
| encore.mp3 | Applause encore（#324369） | Zihris |
| cheer_s.mp3 | Medium crowd cheering（#400586） | misjoc |
| swell.mp3 | Crowd Cheering（#730908） | SoundBiterSFX |
| clap_big.mp3 | Choir Concert（#735575） | pluralz |
| scream.mp3 | Crowd Cheer（#346685） | deleted_user_2104797 |
| whistle.mp3 | CRWDCheer（#763829） | ShangusBurger |
| laugh.mp3 | crowd laugh（#76693） | moxobna |
| laugh_s.mp3 | Crowd laugh（#324894） | deleted_user_2104797 |

影片 `media/*.mp4` 為專案自行以 AI 生成。

### 音效包 3（sfx-pack-3）

- `r_pulse.mp3`：Thank you Crowd Chant（wordwiz1，CC0），整齊齊喊，墊在喊名字語音底下
- `r_waa.mp3`：群體驚呼（CHallSmith，CC0）
- `r_yes.mp3`：年輕聲音齊喊 Yeah（phantastonia，CC0）
- `r_iloveyou.mp3`：大群女生尖叫（craigsmith，CC0）
- `zh_*.mp3`：中文群眾台詞（安可、再來一首、我們也愛你、好～、有～、辛苦了、加油、永遠在一起、三二一、哇），專案自行以本地語音合成並疊加製作
- `mc_*.mp3`、`pa_seat.mp3`：主持人／場館廣播，專案自行合成
