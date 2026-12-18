import tkinter as tk
from tkinter import filedialog, messagebox


class Contacto:
    def __init__(self, nombre, celular):
        self.nombre = nombre.strip()
        self.celular = celular.strip()

    def __str__(self):
        return f"{self.nombre} - {self.celular}"


class AgendaApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Gestión de Contactos - CRUD")
        self.resizable(False, False)
        self.contactos = []

        tk.Label(self, text="Nombre:").grid(row=0, column=0, padx=8, pady=5, sticky="e")
        self.ent_nombre = tk.Entry(self, width=28)
        self.ent_nombre.grid(row=0, column=1, columnspan=3, padx=8, pady=5)

        tk.Label(self, text="Celular:").grid(row=1, column=0, padx=8, pady=5, sticky="e")
        self.ent_celular = tk.Entry(self, width=28)
        self.ent_celular.grid(row=1, column=1, columnspan=3, padx=8, pady=5)

        botones = [
            ("Create", self.crear),
            ("Read", self.leer_archivo),
            ("Update", self.actualizar),
            ("Delete", self.eliminar),
        ]
        for i, (texto, cmd) in enumerate(botones):
            tk.Button(self, text=texto, width=8, command=cmd).grid(row=2, column=i, padx=4, pady=6)

        self.lista = tk.Listbox(self, width=42, height=10, exportselection=False)
        self.lista.grid(row=3, column=0, columnspan=4, padx=8, pady=5)
        self.lista.bind("<<ListboxSelect>>", self.seleccionar)

        tk.Button(self, text="Descargar / Guardar TXT", width=36, command=self.guardar_archivo).grid(
            row=4, column=0, columnspan=4, padx=8, pady=(2, 10)
        )

    def refrescar(self):
        self.lista.delete(0, tk.END)
        for c in self.contactos:
            self.lista.insert(tk.END, str(c))

    def limpiar(self):
        self.ent_nombre.delete(0, tk.END)
        self.ent_celular.delete(0, tk.END)
        self.lista.selection_clear(0, tk.END)

    def seleccionar(self, _=None):
        sel = self.lista.curselection()
        if sel:
            c = self.contactos[sel[0]]
            self.ent_nombre.delete(0, tk.END)
            self.ent_celular.delete(0, tk.END)
            self.ent_nombre.insert(0, c.nombre)
            self.ent_celular.insert(0, c.celular)

    def obtener_indice(self, nombre):
        sel = self.lista.curselection()
        if sel:
            return sel[0]
        return next((i for i, c in enumerate(self.contactos) if c.nombre.lower() == nombre.lower()), None)

    def crear(self):
        nom, cel = self.ent_nombre.get().strip(), self.ent_celular.get().strip()
        if not nom or not cel:
            return messagebox.showwarning("Aviso", "Ingrese nombre y celular.")
        if any(c.nombre.lower() == nom.lower() or c.celular == cel for c in self.contactos):
            return messagebox.showwarning("Aviso", "El contacto o número ya existe.")
        self.contactos.append(Contacto(nom, cel))
        self.refrescar()
        self.limpiar()

    def leer_archivo(self):
        ruta = filedialog.askopenfilename(filetypes=[("Archivos de texto", "*.txt")])
        if not ruta:
            return
        self.contactos.clear()
        with open(ruta, "r", encoding="utf-8") as f:
            for linea in f:
                for sep in (" - ", "!", ",", "|", ":"):
                    if sep in linea:
                        nom, cel = linea.split(sep, 1)
                        if nom.strip() and cel.strip():
                            self.contactos.append(Contacto(nom, cel))
                        break
        self.refrescar()
        self.limpiar()

    def actualizar(self):
        nom, cel = self.ent_nombre.get().strip(), self.ent_celular.get().strip()
        idx = self.obtener_indice(nom)
        if idx is None or not nom or not cel:
            return messagebox.showwarning("Aviso", "Seleccione un contacto válido y complete los datos.")
        if any(i != idx and (c.nombre.lower() == nom.lower() or c.celular == cel) for i, c in enumerate(self.contactos)):
            return messagebox.showwarning("Aviso", "El nombre o número ya pertenece a otro contacto.")
        self.contactos[idx] = Contacto(nom, cel)
        self.refrescar()
        self.limpiar()

    def eliminar(self):
        idx = self.obtener_indice(self.ent_nombre.get().strip())
        if idx is None:
            return messagebox.showwarning("Aviso", "Seleccione o escriba el nombre del contacto a eliminar.")
        self.contactos.pop(idx)
        self.refrescar()
        self.limpiar()

    def guardar_archivo(self):
        if not self.contactos:
            return messagebox.showwarning("Aviso", "La lista de contactos está vacía.")
        ruta = filedialog.asksaveasfilename(
            defaultextension=".txt",
            initialfile="friendsContact.txt",
            filetypes=[("Archivos de texto", "*.txt")],
        )
        if ruta:
            with open(ruta, "w", encoding="utf-8") as f:
                f.writelines(f"{c}\n" for c in self.contactos)
            messagebox.showinfo("Éxito", "Archivo de contactos guardado correctamente.")

AgendaApp().mainloop()
