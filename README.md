# 🍅 ポモドーロタイマー

ターミナルで動くシンプルなポモドーロタイマーです。

## 使い方

```bash
python timer.py
```

Enter を押すとタイマーが始まります。終了するには `Ctrl+C` を押してください。

## 設定

`timer.py` の先頭にある定数を変更することで時間を調整できます。

| 定数 | デフォルト | 説明 |
|------|-----------|------|
| `WORK_MINUTES` | 60分 | 作業時間 |
| `SHORT_BREAK` | 10分 | 短い休憩 |
| `LONG_BREAK` | 30分 | 長い休憩 |
| `SESSIONS_UNTIL_LONG` | 4セット | 長い休憩までのセット数 |

## 動作環境

- Python 3.x
- Windows / Mac / Linux
