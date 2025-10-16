import tkinter as tk
from tkinter import filedialog, messagebox

class NotepadApp:
    def __init__(self, master):
        self.root = master
        self.current_file = None
        self.text_area = None  # 나중에 UI 설정 시 생성됨
        self.setup_ui()

    def setup_ui(self):
        """UI의 모든 구성요소를 설정합니다."""
        self.root.title("제목 없음 - 메모장")
        self.root.geometry("800x600")

        # --- 메뉴바 생성 ---
        menu_bar = tk.Menu(self.root)

        # '파일' 메뉴
        file_menu = tk.Menu(menu_bar, tearoff=0)
        file_menu.add_command(label="새로 만들기", command=self.new_file)
        file_menu.add_command(label="열기", command=self.open_file)
        file_menu.add_command(label="저장", command=self.save_file)
        file_menu.add_command(label="다른 이름으로 저장", command=self.save_as_file)
        file_menu.add_separator()
        file_menu.add_command(label="끝내기", command=self.root.quit)
        menu_bar.add_cascade(label="파일", menu=file_menu)

        # '편집' 메뉴
        edit_menu = tk.Menu(menu_bar, tearoff=0)
        edit_menu.add_command(label="실행 취소", command=self.undo)
        edit_menu.add_command(label="다시 실행", command=self.redo)
        edit_menu.add_separator()
        edit_menu.add_command(label="잘라내기", command=self.cut_text)
        edit_menu.add_command(label="복사", command=self.copy_text)
        edit_menu.add_command(label="붙여넣기", command=self.paste_text)
        menu_bar.add_cascade(label="편집", menu=edit_menu)

        self.root.config(menu=menu_bar)

        # --- 텍스트 위젯 및 스크롤바 생성 ---
        frame = tk.Frame(self.root)
        frame.pack(fill="both", expand=True)

        scrollbar = tk.Scrollbar(frame)
        scrollbar.pack(side="right", fill="y")

        self.text_area = tk.Text(frame, yscrollcommand=scrollbar.set, undo=True)
        self.text_area.pack(side="left", fill="both", expand=True)

        scrollbar.config(command=self.text_area.yview)

    # --- 파일 관련 메서드 ---
    def new_file(self):
        self.text_area.delete(1.0, tk.END)
        self.root.title("제목 없음 - 메모장")
        self.current_file = None

    def open_file(self):
        file_path = filedialog.askopenfilename(
            defaultextension=".txt",
            filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
        )
        if not file_path:
            return
        try:
            with open(file_path, "r", encoding="utf-8") as file:
                self.text_area.delete(1.0, tk.END)
                self.text_area.insert(tk.END, file.read())
            self.root.title(f"{file_path} - 메모장")
            self.current_file = file_path
        except Exception as e:
            messagebox.showerror("오류", f"파일을 열 수 없습니다:\n{e}")

    def save_file(self):
        if self.current_file:
            try:
                with open(self.current_file, "w", encoding="utf-8") as file:
                    file.write(self.text_area.get(1.0, tk.END))
                self.root.title(f"{self.current_file} - 메모장")
            except Exception as e:
                messagebox.showerror("오류", f"파일을 저장할 수 없습니다:\n{e}")
        else:
            self.save_as_file()

    def save_as_file(self):
        file_path = filedialog.asksaveasfilename(
            initialfile="제목 없음.txt",
            defaultextension=".txt",
            filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
        )
        if not file_path:
            return
        try:
            with open(file_path, "w", encoding="utf-8") as file:
                file.write(self.text_area.get(1.0, tk.END))
            self.root.title(f"{file_path} - 메모장")
            self.current_file = file_path
        except Exception as e:
            messagebox.showerror("오류", f"파일을 저장할 수 없습니다:\n{e}")

    # --- 편집 관련 메서드 ---
    def cut_text(self):
        self.text_area.event_generate("<<Cut>>")

    def copy_text(self):
        self.text_area.event_generate("<<Copy>>")

    def paste_text(self):
        self.text_area.event_generate("<<Paste>>")

    def undo(self):
        try:
            self.text_area.edit_undo()
        except tk.TclError:
            pass  # undo 스택이 비어있을 때 오류 무시

    def redo(self):
        try:
            self.text_area.edit_redo()
        except tk.TclError:
            pass  # redo 스택이 비어있을 때 오류 무시

if __name__ == "__main__":
    root = tk.Tk()
    app = NotepadApp(root)
    root.mainloop()

