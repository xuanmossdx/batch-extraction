import os
import zipfile
import tarfile
import rarfile
import py7zr
import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext, ttk

def extract_archive(file_path, dest_dir, log):
    try:
        if file_path.endswith(".zip"):
            with zipfile.ZipFile(file_path, 'r') as zf:
                zf.extractall(dest_dir)

        elif file_path.endswith(".rar"):
            with rarfile.RarFile(file_path, 'r') as rf:
                rf.extractall(dest_dir)

        elif file_path.endswith((".tar", ".tar.gz", ".tgz")):
            with tarfile.open(file_path, 'r:*') as tf:
                tf.extractall(dest_dir)

        elif file_path.endswith(".7z"):
            with py7zr.SevenZipFile(file_path, mode='r') as sz:
                sz.extractall(path=dest_dir)

        else:
            log.insert(tk.END, f"❌ 不支持的格式: {file_path}\n")
            return False

        log.insert(tk.END, f"✅ 解压完成: {file_path}\n")

        # 解压成功后再删除
        try:
            os.remove(file_path)
            log.insert(tk.END, f"🗑 已删除原文件: {file_path}\n")
        except Exception as e:
            log.insert(tk.END, f"⚠️ 删除失败 {file_path}: {e}\n")

        return True

    except Exception as e:
        log.insert(tk.END, f"⚠️ 解压失败 {file_path}: {e}\n")
        return False

def process_folder(folder, log, progress_var, progress_bar):
    # 支持的压缩格式
    extensions = (".zip", ".rar", ".tar", ".tar.gz", ".tgz", ".7z")

    # 递归获取文件列表
    file_list = []
    for dirpath, _, files in os.walk(folder):
        for file in files:
            if file.endswith(extensions):
                file_list.append(os.path.join(dirpath, file))

    total_files = len(file_list)
    if total_files == 0:
        messagebox.showinfo("提示", "未找到任何支持的压缩文件！")
        return

    log.insert(tk.END, f"🔍 共找到 {total_files} 个压缩包\n")
    root.update_idletasks()

    for idx, file_path in enumerate(file_list, start=1):
        extract_archive(file_path, os.path.dirname(file_path), log)
        progress_var.set(int(idx / total_files * 100))
        progress_bar.update_idletasks()

    messagebox.showinfo("完成", "所有压缩包已处理完成！")

def choose_folder():
    folder = filedialog.askdirectory()
    if folder:
        log_box.insert(tk.END, f"📂 选择的文件夹: {folder}\n")
        process_folder(folder, log_box, progress_var, progress_bar)

# Tkinter GUI
root = tk.Tk()
root.title("📦 批量解压工具")
root.geometry("700x550")
root.configure(bg='#f0f0f0')

# 创建一个框架来容纳按钮，使其居中
button_frame = tk.Frame(root, bg='#f0f0f0')
button_frame.pack(pady=20)

btn = tk.Button(button_frame, text="📂 选择文件夹并解压", command=choose_folder, 
                font=("微软雅黑", 12, "bold"), bg='#4CAF50', fg='white', 
                padx=20, pady=10, relief='raised', bd=3)
btn.pack()

# 创建一个框架来容纳进度条
progress_frame = tk.Frame(root, bg='#f0f0f0')
progress_frame.pack(pady=10)

progress_var = tk.IntVar()
progress_bar = ttk.Progressbar(progress_frame, orient="horizontal", length=600, mode="determinate", variable=progress_var)
progress_bar.pack()

# 创建一个框架来容纳日志框
log_frame = tk.Frame(root, bg='#f0f0f0')
log_frame.pack(pady=10, padx=20, fill='both', expand=True)

log_box = scrolledtext.ScrolledText(log_frame, width=80, height=20, font=("微软雅黑", 10), 
                                    bg='white', fg='black', relief='sunken', bd=2)
log_box.pack(fill='both', expand=True)

root.mainloop()
