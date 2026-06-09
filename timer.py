import time
import sys
import os

# ==============================
# 設定（ここを変えると時間が変わる）
# ==============================
WORK_MINUTES = 60       # 作業時間（分）
SHORT_BREAK = 10         # 短い休憩（分）
LONG_BREAK = 30         # 長い休憩（分）
SESSIONS_UNTIL_LONG = 4 # 何セットで長い休憩にするか

# ==============================
# 画面をきれいに表示するための道具
# ==============================

def clear():
    """画面を消す"""
    os.system('cls' if os.name == 'nt' else 'clear')

def beep(times=1):
    """音を鳴らす（ターミナルのベル音）"""
    for _ in range(times):
        print('\a', end='', flush=True)
        time.sleep(0.3)

def draw_box(lines, width=40):
    """四角い枠を描いて、中に文字を表示する"""
    border = '═' * (width - 2)
    print(f'╔{border}╗')
    for line in lines:
        # 枠の幅に合わせて左右にスペースを入れる
        padding = width - 2 - len(line)
        left = padding // 2
        right = padding - left
        print(f'║{" " * left}{line}{" " * right}║')
    print(f'╚{border}╝')

def format_time(seconds):
    """秒を「MM:SS」の形式に変換する（例: 90秒 → 01:30）"""
    m = seconds // 60
    s = seconds % 60
    return f'{m:02d}:{s:02d}'

def progress_bar(elapsed, total, width=30):
    """進捗バーを作る（例: [████████░░░░░░] 60%）"""
    filled = int(width * elapsed / total)
    bar = '█' * filled + '░' * (width - filled)
    return f'[{bar}]'

# ==============================
# タイマーの本体
# ==============================

def run_timer(label, emoji, total_seconds, session_num, total_sessions):
    """
    タイマーを実際に動かす関数。
    label      : 画面に表示するラベル（例: "作業中"）
    emoji      : 絵文字（例: 🍅）
    total_seconds: 何秒カウントするか
    session_num: 今何セット目か
    total_sessions: 全部で何セットか
    """
    start = time.time()

    while True:
        elapsed = int(time.time() - start)
        remaining = total_seconds - elapsed

        if remaining <= 0:
            break

        clear()

        # 画面に表示する内容を組み立てる
        lines = [
            '',
            f'{emoji}  {label}',
            '',
            f'  {format_time(remaining)}  ',
            '',
            progress_bar(elapsed, total_seconds),
            '',
            f'セッション {session_num} / {total_sessions}',
            '',
            'Ctrl+C で終了',
        ]

        draw_box(lines, width=42)
        time.sleep(1)

    # タイマーが終わったら音を鳴らす
    beep(3)

def show_finish(label):
    """終了メッセージを表示する"""
    clear()
    lines = [
        '',
        f'✅  {label} 終了！',
        '',
        '何かキーを押して次へ進む',
        '',
    ]
    draw_box(lines, width=42)
    input()  # キー入力を待つ

# ==============================
# メイン（プログラムの始まり）
# ==============================

def main():
    session = 0  # 今何セット目かを数える変数

    clear()
    print()
    print('  🍅 ポモドーロタイマー へようこそ！')
    print()
    print(f'  作業時間   : {WORK_MINUTES} 分')
    print(f'  短い休憩   : {SHORT_BREAK} 分')
    print(f'  長い休憩   : {LONG_BREAK} 分（{SESSIONS_UNTIL_LONG} セットごと）')
    print()
    print('  Enter で開始...')
    input()

    try:
        while True:
            session += 1

            # --- 作業タイム ---
            run_timer(
                label='作業中',
                emoji='🍅',
                total_seconds=WORK_MINUTES * 60,
                session_num=session,
                total_sessions=SESSIONS_UNTIL_LONG,
            )
            show_finish('作業')

            # --- 休憩タイム ---
            # セッション数が4の倍数のときは長い休憩
            if session % SESSIONS_UNTIL_LONG == 0:
                run_timer(
                    label='長い休憩',
                    emoji='🌿',
                    total_seconds=LONG_BREAK * 60,
                    session_num=session,
                    total_sessions=SESSIONS_UNTIL_LONG,
                )
                show_finish('長い休憩')
                session = 0  # セッションをリセット
            else:
                run_timer(
                    label='短い休憩',
                    emoji='☕',
                    total_seconds=SHORT_BREAK * 60,
                    session_num=session,
                    total_sessions=SESSIONS_UNTIL_LONG,
                )
                show_finish('短い休憩')

    except KeyboardInterrupt:
        # Ctrl+C を押したとき
        clear()
        print()
        print('  お疲れ様でした！👏')
        print()
        sys.exit(0)

if __name__ == '__main__':
    main()
