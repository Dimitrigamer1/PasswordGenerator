import customtkinter as ctk
import random
import time

ctk.set_appearance_mode("dark"  )
ctk.set_default_color_theme("blue")

window = ctk.CTk()
window.title("Password Generator")

lower = "abcdefghijklmnopqrstuvwxyz"
upper = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
digits = "0123456789"
symbols = "!@#$%^&*()[];'\,./{}:|<>?+-* _-+="

levels = {"Low": lower, "Normal": lower + upper, "Strong": lower + upper + digits + symbols}

ALPHABET = levels["Strong"]
KEY = 3

def generate():
    chars = levels[difficulty_seg.get()]
    password = ""

    for i in range(int(sl_len.get())):
        password += random.choice(chars)

    ent_pass.delete(0, "end")
    ent_pass.insert(0, password)

def show_len(value):
    lbl_len.configure(text=f"Password len: {int(value)}")

def caesar(text, shift):
    result = ""

    for c in text:
        result += ALPHABET[(ALPHABET.index(c) + shift) % len(ALPHABET)]

    return result

def encrypt():
    ent_enc.delete(0, "end")
    ent_enc.insert(0, caesar(ent_pass.get(), KEY))

def decrypt():
    ent_enc.delete(0, "end")
    ent_enc.insert(0, caesar(ent_pass.get(), -KEY))

def copy():
    window.clipboard_clear()
    window.clipboard_append(ent_pass.get())
    copy_btn.configure(text="Copied")
    window.after(1000, lambda: copy_btn.configure(text="Copy"))

def clear():
    ent_pass.delete(0, "end")
    ent_enc.delete(0, "end")

current_pass = ""
dots = ""

def show_pass():
    global current_pass, dots

    if show_btn.cget("text") == "👁" and ent_pass.get() != "":
        current_pass = ent_pass.get()
        current_pass_len = len(current_pass)
        ent_pass.delete(0, "end")

        dots = "•"
        dots_for_insert = ""

        for lens in range(current_pass_len):
            dots_for_insert += dots

        ent_pass.insert(0, dots_for_insert)
        ent_pass.configure(state="disabled")
        show_btn.configure(text="🙈")

    elif show_btn.cget("text") == "🙈":
        ent_pass.configure(state="normal")
        ent_pass.delete(0, "end")
        ent_pass.insert(0, current_pass)
        show_btn.configure(text="👁")

title = ctk.CTkLabel(
    window, text="Password Generator",
    font=("Times", 40),
)
title.pack(pady=(10, 10))

crypt_lbl = ctk.CTkLabel(
    window, text=f"Cryptography Caesar: Key: {KEY}",
    font=("Times", 25),
)
crypt_lbl.pack(pady=(10, 10))

difficulty_seg = ctk.CTkSegmentedButton(
    window,
    values=list(levels),
    font=("Comic Sans MS", 15),
)
difficulty_seg.pack(pady=(10, 10))
difficulty_seg.set("Normal")

sl_len = ctk.CTkSlider(
    window,
    from_=6, to=20, number_of_steps=14, width=200,
    command=show_len,
)
sl_len.place(x=300, y=170)
sl_len.set(10)

lbl_len = ctk.CTkLabel(
    window, text=f"Password len: 10",
    font=("Comic Sans MS", 17),
)
lbl_len.place(x=150, y=165)

generate_btn = ctk.CTkButton(
    window, text="Generate",
    font=("Comic Sans MS", 15, "bold"),
    width=100, height=30, command=generate
)
generate_btn.place(x=500, y=170)
window.bind("<Return>", lambda event: generate())

passwd_lbl = ctk.CTkLabel(
    window, text="Password :",
    font=("Comic Sans MS", 19)
)
passwd_lbl.place(x=150, y=212)

ent_pass = ctk.CTkEntry(
    window, placeholder_text="Enter Password: ",
    font=("Comic Sans MS", 17, "bold"), width=230, height=25
)
ent_pass.place(x=260, y=210)

show_btn = ctk.CTkButton(
    master=ent_pass,
    text="👁",
    fg_color=ent_pass.cget("fg_color"),
    bg_color=ent_pass.cget("fg_color"),
    text_color=("black", "white"),
    hover=False,
    border_width=0,
    width=24,
    height=20,
    command=show_pass
)
show_btn.place(relx=0.9935, rely=0.43, anchor="e")

copy_btn = ctk.CTkButton(
    window, text="Copy",
    font=("Comic Sans MS", 15, "bold"), width=100, height=30,
    command=copy
)
copy_btn.place(x=500, y=210)

enc_lbl = ctk.CTkLabel(
    window, text="Encrypted: ",
    font=("Comic Sans MS", 19)
)
enc_lbl.place(x=150, y=272)

ent_enc = ctk.CTkEntry(
    window, placeholder_text="",
    font=("Comic Sans MS", 15, "bold"),
    width=230, height=30
)
ent_enc.place(x=260, y=272)

enc_btn = ctk.CTkButton(
    window, text="Encrypt ↓",
    font=("Comic Sans MS", 15, "bold"), width=130, height=30,
    command=encrypt
)
enc_btn.place(x=150, y=310)

dec_btn = ctk.CTkButton(
    window, text="Decrypt ↑",
    font=("Comic Sans MS", 15, "bold"), width=130, height=30,
    command=decrypt
)
dec_btn.place(x=320, y=310)

cls_btn = ctk.CTkButton(
    window, text="Clear",
    font=("Comic Sans MS", 15, "bold"), width=100, height=30,
    command=clear
)
cls_btn.place(x=500, y=310)

credit_label = ctk.CTkLabel(
    window, text="Created by ItzRealDim!",
    font=("times", 15), corner_radius=8,
    border_width=2
)

credit_label.place(x=540, y=415)

def change_bg(value):
    ctk.set_appearance_mode(value)

    if button.get() == "Light":
        ent_pass.configure(placeholder_text_color="#CCCCCC")
    else:
        ent_pass.configure(placeholder_text_color="#1a1a1a")

button = ctk.CTkSegmentedButton(
    window,
    values=["Dark", "Light"],
    command=change_bg,
)

button.place(x=600, y=10)
button.set("Dark")

window.bind("<Escape>", lambda event: window.quit())

window.resizable(False, False)
window.geometry("700x450")
window.mainloop()