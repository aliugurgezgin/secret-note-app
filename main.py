from tkinter import *
from tkinter import messagebox
import base64
from unittest import result

window = Tk()
window.title("secret note")
window.config(padx=50, pady=50)

def save_note():
    title = entry.get()
    secret = text.get("1.0", "end-1c")
    key = entry2.get()

    if title == "" or secret == "" or key == "":
        messagebox.showwarning("Hata","Lütfen gerekli alanları doldur !")
    else:
        encrypted = encrypt(key, secret)
        with open(" Mysecret.txt", "a",encoding="utf-8") as file:
            file.write(f"{title}\n {encrypted}\n\n")

        entry.delete(0, "end")
        text.delete("1.0", "end")
        entry2.delete(0, "end")


def encrypt(key,message):
    key_bytes = key.encode("utf-8")
    message_bytes = message.encode("utf-8")
    result = []

    for i in range(len(message_bytes)):
        key_byte = key_bytes[i % len(key_bytes)]
        result.append((message_bytes[i] + key_byte) % 256)
    return base64.b64encode(bytes(result)).decode("utf-8")


def decrypt(key,message):
    key_bytes = key.encode("utf-8")
    message_bytes = base64.b64decode(message)
    result = []
    for i in range(len(message_bytes)):
        key_byte = key_bytes[i % len(key_bytes)]
        result.append((message_bytes[i] - key_byte) % 256)
    return bytes(result).decode("utf-8")

def open_note():
    secret = text.get("1.0", "end-1c")
    key = entry2.get()

    if secret == "" or key == "":
        messagebox.showwarning("Hata", "şifreli notu ve şifreyi gir")
    else:
        try:
            decrypted = decrypt(key, secret)
            text.delete("1.0", "end")
            text.insert("1.0", decrypted)
        except ValueError:
            messagebox.showwarning("Hata","Not çözülmedi notu yada şifreyi kotrol edin")

#image
image = PhotoImage(file="secret_note_app_100x100.png")
image.config(width=100, height=100)
image_label = Label(window, image=image)
image_label.pack()


#label1
label = Label(text="Bir başlık gir")
label.pack()

entry = Entry(width=40)
entry.pack()

#multiline
label2 = Label(text="Notunuzu girin")
label2.pack()

text = Text(width=30,height=15)
text.pack()

#şifre
label3 = Label(text="Bir şifre girin")
label3.pack()

entry2 = Entry(width=40)
entry2.pack()

#butonlar
button = Button(text="Kaydet ve Şifrele", command=save_note)
button.pack()

button2 = Button(text="Şifreyi Aç", command=open_note)
button2.pack()


window.mainloop()


