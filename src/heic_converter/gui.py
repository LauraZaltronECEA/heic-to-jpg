import tkinter as tk
from tkinter import filedialog, messagebox
from tkinterdnd2 import DND_FILES, TkinterDnD

from .converter import HeicConverter


class App(TkinterDnD.Tk):
    def __init__(self):
        super().__init__()
        self.title("HEIC Converter")
        self.geometry("500x300")
        self.converter = HeicConverter()

        self._build_ui()

    def _build_ui(self):
        label = tk.Label(
            self,
            text="Drag & drop .heic files here\nor click to select",
            font=("Arial", 14),
        )
        label.pack(expand=True, fill="both", padx=20, pady=20)

        btn = tk.Button(
            self,
            text="SELECT HEIC FILES",
            command=self.select_files,
            font=("Arial", 10),
        )
        btn.pack(pady=(0, 20))

        label.drop_target_register(DND_FILES)
        label.dnd_bind("<<Drop>>", self.on_drop)

    def convert_files(self, files: list[str]):
        converted = []
        for file in files:
            file = file.strip()
            if not file.lower().endswith(".heic"):
                continue
            output_path = file.replace(".heic", ".jpg")
            try:
                self.converter.convert(file, output_path)
                converted.append(output_path)
            except Exception as e:
                messagebox.showerror(
                    "Conversion Error",
                    f"Failed to convert:\n{file}\n\n{e}",
                )

        if converted:
            messagebox.showinfo(
                "Done",
                "Converted:\n" + "\n".join(converted),
            )

    def on_drop(self, event):
        files = event.data.replace("{", "").replace("}", "").split()
        self.convert_files(files)

    def select_files(self):
        files = filedialog.askopenfilenames(
            title="Select HEIC files",
            filetypes=[("HEIC Images", "*.heic")],
        )
        if files:
            self.convert_files(list(files))


def run():
    app = App()
    app.mainloop()
