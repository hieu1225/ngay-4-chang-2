import logging
from pynput import keyboard, mouse
import pygetwindow as gw
from pathlib import Path

# --- BIẾN TOÀN CỤC ĐỂ LƯU TẠM ---
# key_buffer: Lưu chuỗi ký tự đang được gõ.
# current_window_for_buffer: Lưu tên cửa sổ của chuỗi đó.
key_buffer = ""
current_window_for_buffer = ""

# --- CẤU HÌNH FILE LOG (Lưu ở thư mục Downloads) ---
try:
    downloads_folder = Path.home() / "Downloads"
    downloads_folder.mkdir(parents=True, exist_ok=True)
    LOG_FILE = downloads_folder / "activity_log_v2.txt"
except Exception:
    LOG_FILE = "activity_log_v2.txt" # Lưu ở thư mục hiện tại nếu có lỗi

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.DEBUG,
    format='%(asctime)s | %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

# --- CÁC HÀM XỬ LÝ ---

def get_active_window_title():
    """Lấy tiêu đề của cửa sổ đang được focus."""
    try:
        window = gw.getActiveWindow()
        return window.title if window else "No Active Window"
    except Exception:
        return "Unknown Window"

def flush_buffer():
    """HÀM XẢ BUFFER: Ghi chuỗi ký tự đã lưu vào file log và xóa buffer."""
    global key_buffer, current_window_for_buffer
    if key_buffer:
        log_message = f"[{current_window_for_buffer}] - TYPED: \"{key_buffer}\""
        logging.info(log_message)
        key_buffer = "" # Xóa buffer sau khi ghi

def on_press(key):
    """Hàm được gọi mỗi khi có một phím được nhấn."""
    global key_buffer, current_window_for_buffer

    # Lấy cửa sổ hiện tại và kiểm tra xem có phải đã chuyển cửa sổ không
    active_window = get_active_window_title()
    if active_window != current_window_for_buffer:
        flush_buffer() # Nếu chuyển cửa sổ, xả buffer cũ trước
        current_window_for_buffer = active_window

    # Xử lý các phím đặc biệt
    if key == keyboard.Key.space:
        key_buffer += " "
        flush_buffer() # Xả buffer khi gặp dấu cách
    elif key == keyboard.Key.enter:
        key_buffer += "\n" # Thêm ký tự xuống dòng vào buffer
        flush_buffer() # Xả buffer khi nhấn Enter
    elif key == keyboard.Key.backspace:
        key_buffer = key_buffer[:-1] # Xóa ký tự cuối cùng
    # Bỏ qua các phím chức năng khác như Shift, Ctrl, Alt...
    elif hasattr(key, 'char') and key.char is not None:
        key_buffer += key.char

def on_click(x, y, button, pressed):
    """Hàm được gọi mỗi khi chuột được click."""
    if pressed:
        # Trước khi ghi log click, xả buffer nếu có
        flush_buffer()
        
        window_title = get_active_window_title()
        log_message = f"[{window_title}] - CLICK: {button} at ({x}, {y})"
        logging.info(log_message)

# --- KHỞI CHẠY VÀ QUẢN LÝ LISTENER ---
print(f"Starting smart activity logger... Log file: {LOG_FILE}")
print("Press Ctrl+C to stop.")

# Thiết lập listener
k_listener = keyboard.Listener(on_press=on_press)
m_listener = mouse.Listener(on_click=on_click)

k_listener.start()
m_listener.start()

try:
    k_listener.join()
finally:
    # Đảm bảo buffer cuối cùng được ghi lại trước khi thoát
    flush_buffer() 
    print("Activity logger stopped. Final log saved.")