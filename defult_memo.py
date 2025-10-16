import tkinter as tk
from tkinter import filedialog
from tkinter import messagebox

# 1. 기본 창 생성
root = tk.Tk()
root.title("제목 없음 - 메모장")
root.geometry("800x600")

# 현재 열린 파일 경로를 저장할 변수
current_file = None

# 2. 파일 메뉴 기능 함수 정의
def new_file():
    """새 파일 만들기"""
    global current_file
    text_area.delete(1.0, tk.END)
    root.title("제목 없음 - 메모장")
    current_file = None

def open_file():
    """파일 열기"""
    global current_file
    file_path = filedialog.askopenfilename(filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")])
    if not file_path:
        return
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            text_area.delete(1.0, tk.END)
            text_area.insert(tk.END, file.read())
        root.title(f"{file_path} - 메모장")
        current_file = file_path
    except Exception as e:
        messagebox.showerror("오류", f"파일을 열 수 없습니다:\n{e}")

def save_file():
    """파일 저장"""
    global current_file
    if current_file:
        try:
            with open(current_file, "w", encoding="utf-8") as file:
                file.write(text_area.get(1.0, tk.END))
            root.title(f"{current_file} - 메모장")
        except Exception as e:
            messagebox.showerror("오류", f"파일을 저장할 수 없습니다:\n{e}")
    else:
        save_as_file()

def save_as_file():
    """다른 이름으로 저장"""
    global current_file
    file_path = filedialog.asksaveasfilename(initialfile="제목 없음.txt", defaultextension=".txt", filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")])
    if not file_path:
        return
    try:
        with open(file_path, "w", encoding="utf-8") as file:
            file.write(text_area.get(1.0, tk.END))
        root.title(f"{file_path} - 메모장")
        current_file = file_path
    except Exception as e:
        messagebox.showerror("오류", f"파일을 저장할 수 없습니다:\n{e}")

# 3. 메뉴바 생성
menu_bar = tk.Menu(root)

file_menu = tk.Menu(menu_bar, tearoff=0)
file_menu.add_command(label="새로 만들기", command=new_file)
file_menu.add_command(label="열기", command=open_file)
file_menu.add_command(label="저장", command=save_file)
file_menu.add_command(label="다른 이름으로 저장", command=save_as_file)
file_menu.add_separator()
file_menu.add_command(label="끝내기", command=root.quit)
menu_bar.add_cascade(label="파일", menu=file_menu)

root.config(menu=menu_bar)

# 4. 텍스트 위젯 및 스크롤바 생성
frame = tk.Frame(root)
frame.pack(fill="both", expand=True)
scrollbar = tk.Scrollbar(frame)
scrollbar.pack(side="right", fill="y")
text_area = tk.Text(frame, yscrollcommand=scrollbar.set)
text_area.pack(side="left", fill="both", expand=True)
scrollbar.config(command=text_area.yview)
root.mainloop()

