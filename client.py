import socket
import threading
import tkinter as tk
from tkinter import simpledialog, scrolledtext

# ================= CONNECTION ================= #

HOST = '127.0.0.1'
PORT = 5555

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

# ================= GUI ================= #

root = tk.Tk()
root.withdraw()

nickname = simpledialog.askstring("Nickname", "Enter your name:")

gui_done = False
running = True

# ================= GUI THREAD ================= #

def gui_loop():

    global chat_label
    global text_area
    global msg_entry
    global gui_done

    window = tk.Tk()
    window.title(f"Chat App - {nickname}")
    window.geometry("500x600")
    window.config(bg="#1e1e1e")

    chat_label = tk.Label(
        window,
        text="Live Chat",
        bg="#1e1e1e",
        fg="white",
        font=("Arial", 20, "bold")
    )

    chat_label.pack(pady=10)

    text_area = scrolledtext.ScrolledText(window)
    text_area.pack(padx=20, pady=10)
    text_area.config(state='disabled')

    msg_entry = tk.Entry(
        window,
        font=("Arial", 14)
    )

    msg_entry.pack(padx=20, pady=10, fill=tk.X)

    send_button = tk.Button(
        window,
        text="Send",
        command=write,
        bg="#00aaff",
        fg="white",
        font=("Arial", 12, "bold")
    )

    send_button.pack(pady=10)

    gui_done = True

    window.protocol("WM_DELETE_WINDOW", stop)

    window.mainloop()

# ================= WRITE MESSAGE ================= #

def write():

    message = f"{nickname}: {msg_entry.get()}"

    client.send(message.encode())

    msg_entry.delete(0, tk.END)

# ================= RECEIVE MESSAGE ================= #

def receive():

    global running

    while running:

        try:

            message = client.recv(1024).decode()

            if message == 'NICK':
                client.send(nickname.encode())

            else:
                if gui_done:

                    text_area.config(state='normal')

                    text_area.insert('end', message + "\n")

                    text_area.yview('end')

                    text_area.config(state='disabled')

        except:
            print("Error")
            client.close()
            break

# ================= STOP ================= #

def stop():

    global running

    running = False

    root.destroy()

    client.close()

    exit(0)

# ================= THREADS ================= #

gui_thread = threading.Thread(target=gui_loop)
receive_thread = threading.Thread(target=receive)

gui_thread.start()
receive_thread.start()