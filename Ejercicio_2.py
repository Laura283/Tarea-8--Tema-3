#-----COMPOSICIÓN-----
class SistemaArmas:
    def __init__(self, plataforma, numCanones=0, numMisiles=0, numTorpedos=0):
        self.plataforma = plataforma   # referencia a la Plataforma que lo contiene
        self.numCanones = numCanones
        self.numMisiles = numMisiles
        self.numTorpedos = numTorpedos

    def dispararArma(self, tipo:str):
        if tipo == "misil_aa" and isinstance(self.plataforma, Fragata):
            self.plataforma.dispararMisilAA()

        elif tipo == "misil_antibuque" and isinstance(self.plataforma, Corbeta):
            self.plataforma.dispararMisilAntibuque()

        elif tipo == "torpedo" and isinstance(self.plataforma, Submarino):
            self.plataforma.lanzarTorpedo()

        else:
            print("Esta plataforma no puede usar ese tipo de arma.")


class SistemaSensores:
    def __init__(self, plataforma, tieneRadar=True, tieneSonar=True, rangoDeteccionKm=50):
        self.plataforma = plataforma
        self.tieneRadar = tieneRadar
        self.tieneSonar = tieneSonar
        self.rangoDeteccionKm = rangoDeteccionKm

    def escanearSuperficie(self):
        lista = [p for p in self.plataforma.clasesFlota if not isinstance(p, Submarino)]
        print(f"Escaneo superficie: {lista}")

    def escanearSubmarinos(self):
        lista = [p for p in self.plataforma.clasesFlota if isinstance(p, Submarino)]
        print(f"Escaneo submarinos: {lista}")


#---------------------------------------------------------
class PlataformaNaval:
    def __init__(self, nombre:str, pais:str, eslora:float, desplazamiento:float,
                 velocidadMaxima:float, velocidad:float, vida:int):

        if velocidad > velocidadMaxima:
            raise ValueError("La velocidad no puede ser mayor a la máxima")
        if vida < 0:
            raise ValueError("La vida no puede ser negativa")

        self.nombre = nombre
        self.pais = pais
        self.eslora = eslora
        self.desplazamiento = desplazamiento
        self.velocidadMaxima = velocidadMaxima
        self.velocidad = velocidad
        self.vida = vida

        self.clasesFlota = []              # plataformas vinculadas a flotas
        self.SistemaArmas = SistemaArmas(self)
        self.SistemaSensores = SistemaSensores(self)

    def comanda(self, capitan):
        print(f"{self.nombre} es comandada por {capitan.nombre}")

    def navegar(self, rumbo:float, velocidad:float):
        if velocidad > self.velocidadMaxima:
            print("Velocidad excede el límite")
        else:
            self.velocidad = velocidad
            print(f"Navegando a rumbo {rumbo}° a {velocidad} nudos")

    def detenerse(self):
        self.velocidad = 0
        print(f"{self.nombre} se ha detenido")

    def recibirDanio(self):
        if self.vida > 0:
            self.vida -= 1
            print(f"{self.nombre} ha recibido daño.")
            if self.vida == 0:
                print(f"{self.nombre} ha quedado fuera de servicio.")

    def estaOperativa(self):
        return self.vida > 0

    def disparar(self):
        print(f"{self.nombre} disparó un arma.")


#-----HERENCIA-----
class Fragata(PlataformaNaval):
    def __init__(self, nombre, pais, eslora, desplazamiento, velMax, vel, vida,
                 misilesAntiaereos, helicopterosEmb, rolPrincipal):

        super().__init__(nombre, pais, eslora, desplazamiento, velMax, vel, vida)
        self.misilesAntiaereos = misilesAntiaereos
        self.helicopterosEmb = helicopterosEmb
        self.rolPrincipal = rolPrincipal

    def dispararMisilAA(self):
        if self.misilesAntiaereos > 0:
            self.misilesAntiaereos -= 1
            self.disparar()
        else:
            print("No quedan misiles AA.")


class Corbeta(PlataformaNaval):
    def __init__(self, nombre, pais, eslora, desplazamiento, velMax, vel, vida,
                 misilesAntibuque, autonomiaDias):

        super().__init__(nombre, pais, eslora, desplazamiento, velMax, vel, vida)
        self.misilesAntibuque = misilesAntibuque
        self.autonomiaDias = autonomiaDias

    def dispararMisilAntibuque(self):
        if self.misilesAntibuque > 0:
            self.misilesAntibuque -= 1
            self.disparar()
        else:
            print("No quedan misiles antibuque.")


class Submarino(PlataformaNaval):
    def __init__(self, nombre, pais, eslora, desplazamiento, velMax, vel, vida,
                 profundidadMaxima, tipoPropulsion, tubosLanzatorpedos):

        super().__init__(nombre, pais, eslora, desplazamiento, velMax, vel, vida)
        self.profundidadMaxima = profundidadMaxima
        self.tipoPropulsion = tipoPropulsion
        self.tubosLanzatorpedos = tubosLanzatorpedos
        self.profundidad = 0

    def sumergirse(self, profundidad:int):
        if profundidad <= self.profundidadMaxima:
            self.profundidad = profundidad
            print(f"{self.nombre} sumergido a {profundidad} m.")
        else:
            print("Profundidad excede el límite.")

    def emerger(self):
        self.profundidad = 0
        print(f"{self.nombre} ha emergido.")

    def lanzarTorpedo(self):
        if self.tubosLanzatorpedos > 0:
            self.tubosLanzatorpedos -= 1
            self.disparar()
        else:
            print("No quedan torpedos.")


#-----AGREGACIÓN-----
class ClaseFlota:
    def __init__(self, nombre:str, zonaOperacion:str):
        self.nombre = nombre
        self.zonaOperacion = zonaOperacion
        self.plataformas = []

    def agregarPlataforma(self, plataforma:PlataformaNaval):
        if plataforma not in self.plataformas:
            self.plataformas.append(plataforma)
            plataforma.clasesFlota.append(self)
            print(f"{plataforma.nombre} agregado a flota {self.nombre}.")
        else:
            print("La plataforma ya pertenece a esta flota.")

    def retirarPlataforma(self, plataforma:PlataformaNaval):
        if plataforma in self.plataformas:
            self.plataformas.remove(plataforma)
            plataforma.clasesFlota.remove(self)
            print(f"{plataforma.nombre} retirado de flota {self.nombre}.")
        else:
            print("La plataforma no pertenece a esta flota.")


#-----ASOCIACIÓN-----
class Capitan:
    def __init__(self, nombre:str, rango:str, aniosExperiencia:int):
        self.nombre = nombre
        self.rango = rango
        self.aniosExperiencia = aniosExperiencia
        self.mando = None

    def asumirMando(self, plataforma:PlataformaNaval):
        self.mando = plataforma
        plataforma.comanda(self)

import tkinter as tk
from tkinter import ttk, simpledialog, messagebox
import random

# --------- Plataforma visual para mover en canvas ---------
class PlataformaVisual:
    def __init__(self, plataforma, canvas, x, y, color):
        self.plataforma = plataforma
        self.canvas = canvas
        self.x = x
        self.y = y
        self.color = color
        self.radius = 20
        self.id = canvas.create_oval(x-self.radius, y-self.radius,
                                     x+self.radius, y+self.radius,
                                     fill=color)
        self.text_id = canvas.create_text(x, y, text=self.plataforma.nombre[:2])

    def mover(self):
        # Movimiento simple en dirección aleatoria, velocidad afecta distancia
        dx = random.randint(-1, 1) * self.plataforma.velocidad
        dy = random.randint(-1, 1) * self.plataforma.velocidad
        self.x += dx
        self.y += dy
        # Limitar dentro del canvas
        self.x = max(self.radius, min(self.canvas.winfo_width()-self.radius, self.x))
        self.y = max(self.radius, min(self.canvas.winfo_height()-self.radius, self.y))
        self.canvas.coords(self.id, self.x-self.radius, self.y-self.radius,
                           self.x+self.radius, self.y+self.radius)
        self.canvas.coords(self.text_id, self.x, self.y)

    def quitar_vida(self, cantidad):
        self.plataforma.vida -= cantidad
        if self.plataforma.vida <= 0:
            self.plataforma.vida = 0
            self.canvas.itemconfig(self.id, fill="gray")
            messagebox.showinfo("Hundido", f"{self.plataforma.nombre} ha sido destruido!")

# --------- Aplicación principal ---------
class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Simulador de Flota Naval Interactivo")

        # Canvas
        self.canvas = tk.Canvas(root, width=900, height=600, bg="lightblue")
        self.canvas.grid(row=0, column=0, rowspan=20)

        # Panel de control
        self.control_frame = tk.Frame(root)
        self.control_frame.grid(row=0, column=1, sticky="n")

        # Lista de plataformas visuales
        self.plataformas_visuales = []
        self.plataforma_activa = None
        self.objetivo = None  # Plataforma objetivo para disparo

        # Selector de plataforma activa
        tk.Label(self.control_frame, text="Plataforma activa:").pack()
        self.selector = ttk.Combobox(self.control_frame, values=[])
        self.selector.pack()
        self.selector.bind("<<ComboboxSelected>>", self.cambiar_plataforma_activa)

        # Selector de objetivo
        tk.Label(self.control_frame, text="Seleccionar objetivo:").pack()
        self.selector_objetivo = ttk.Combobox(self.control_frame, values=[])
        self.selector_objetivo.pack()
        self.selector_objetivo.bind("<<ComboboxSelected>>", self.cambiar_objetivo)

        # Crear nueva plataforma
        tk.Button(self.control_frame, text="Crear plataforma", command=self.crear_plataforma).pack(pady=5)

        # Atributos
        tk.Label(self.control_frame, text="Velocidad:").pack()
        self.velocidad_var = tk.DoubleVar()
        tk.Entry(self.control_frame, textvariable=self.velocidad_var).pack()

        tk.Label(self.control_frame, text="Vida:").pack()
        self.vida_var = tk.IntVar()
        tk.Entry(self.control_frame, textvariable=self.vida_var).pack()

        tk.Button(self.control_frame, text="Actualizar atributos", command=self.actualizar_atributos).pack(pady=5)

        # Acciones
        tk.Button(self.control_frame, text="Disparar a objetivo", command=self.disparar_arma).pack(pady=5)
        tk.Button(self.control_frame, text="Escanear superficie", command=self.escanear_superficie).pack(pady=5)
        tk.Button(self.control_frame, text="Escanear submarinos", command=self.escanear_submarinos).pack(pady=5)

        # Acciones específicas
        tk.Label(self.control_frame, text="Acciones específicas").pack(pady=5)
        tk.Button(self.control_frame, text="Sumergirse (Submarino)", command=self.submarino_sumergirse).pack(fill='x')
        tk.Button(self.control_frame, text="Emerger (Submarino)", command=self.submarino_emerger).pack(fill='x')
        tk.Button(self.control_frame, text="Lanzar helicóptero (Fragata)", command=self.lanzar_helicoptero).pack(fill='x')
        tk.Button(self.control_frame, text="Llamar patrulla (Corbeta)", command=self.llamar_patrulla).pack(fill='x')

        # Detectar clic en canvas
        self.canvas.bind("<Button-1>", self.seleccionar_con_click)

        # Iniciar loop de movimiento
        self.root.after(100, self.loop_movimiento)

    # --------- Loop de movimiento ---------
    def loop_movimiento(self):
        for pv in self.plataformas_visuales:
            if pv.plataforma.vida > 0:
                pv.mover()
        self.root.after(100, self.loop_movimiento)  # 10 fps aprox

    # --------- Crear plataforma ---------
    def crear_plataforma(self):
        tipo = simpledialog.askstring("Tipo", "Ingrese tipo (Fragata/Corbeta/Submarino):")
        nombre = simpledialog.askstring("Nombre", "Ingrese nombre:")
        velocidad = simpledialog.askfloat("Velocidad", "Velocidad inicial:")
        vida = simpledialog.askinteger("Vida", "Vida inicial:")
        x, y = random.randint(50, 850), random.randint(50, 550)
        color = random.choice(["red","green","yellow","orange","purple"])

        # Crear instancia según tipo
        if tipo.lower() == "fragata":
            p = Fragata(nombre, "ES", 100, 3000, velocidad, velocidad, vida, misilesAntiaereos=5, helicopterosEmb=2, rolPrincipal="AA")
        elif tipo.lower() == "corbeta":
            p = Corbeta(nombre, "ES", 70, 1500, velocidad, velocidad, vida, misilesAntibuque=3, autonomiaDias=10)
        elif tipo.lower() == "submarino":
            p = Submarino(nombre, "ES", 80, 2000, velocidad, velocidad, vida, profundidadMaxima=200, tipoPropulsion="Diesel", tubosLanzatorpedos=4)
        else:
            messagebox.showwarning("Error","Tipo no válido")
            return

        pv = PlataformaVisual(p, self.canvas, x, y, color)
        self.plataformas_visuales.append(pv)

        # Actualizar selectores
        self.selector["values"] = [pv.plataforma.nombre for pv in self.plataformas_visuales]
        self.selector_objetivo["values"] = [pv.plataforma.nombre for pv in self.plataformas_visuales]

    # --------- Selección ---------
    def cambiar_plataforma_activa(self, event):
        nombre = self.selector.get()
        for pv in self.plataformas_visuales:
            if pv.plataforma.nombre == nombre:
                self.plataforma_activa = pv.plataforma

    def cambiar_objetivo(self, event):
        nombre = self.selector_objetivo.get()
        for pv in self.plataformas_visuales:
            if pv.plataforma.nombre == nombre:
                self.objetivo = pv

    def seleccionar_con_click(self, event):
        for pv in self.plataformas_visuales:
            dist = ((event.x - pv.x)**2 + (event.y - pv.y)**2)**0.5
            if dist <= pv.radius:
                self.plataforma_activa = pv.plataforma
                self.selector.set(pv.plataforma.nombre)
                break

    # --------- Actualizar atributos ---------
    def actualizar_atributos(self):
        if self.plataforma_activa:
            self.plataforma_activa.velocidad = self.velocidad_var.get()
            self.plataforma_activa.vida = self.vida_var.get()
            messagebox.showinfo("Actualizado", f"Atributos de {self.plataforma_activa.nombre} actualizados")

    # --------- Disparo a objetivo ---------
    def disparar_arma(self):
        if self.plataforma_activa and self.objetivo:
            # Solo si no es el mismo
            if self.plataforma_activa != self.objetivo.plataforma:
                # Reducir vida según tipo
                if isinstance(self.plataforma_activa, Fragata):
                    self.objetivo.quitar_vida(2)
                elif isinstance(self.plataforma_activa, Corbeta):
                    self.objetivo.quitar_vida(3)
                elif isinstance(self.plataforma_activa, Submarino):
                    self.objetivo.quitar_vida(4)
            else:
                messagebox.showwarning("Error", "No puedes dispararte a ti mismo")

    # --------- Escaneo ---------
    def escanear_superficie(self):
        if self.plataforma_activa:
            lista = [pv.plataforma.nombre for pv in self.plataformas_visuales if not isinstance(pv.plataforma, Submarino)]
            messagebox.showinfo("Escaneo superficie", f"Plataformas detectadas: {lista}")

    def escanear_submarinos(self):
        if self.plataforma_activa:
            lista = [pv.plataforma.nombre for pv in self.plataformas_visuales if isinstance(pv.plataforma, Submarino)]
            messagebox.showinfo("Escaneo submarinos", f"Submarinos detectados: {lista}")

    # --------- Acciones específicas ---------
    def submarino_sumergirse(self):
        if isinstance(self.plataforma_activa, Submarino):
            profundidad = random.randint(1, self.plataforma_activa.profundidadMaxima)
            self.plataforma_activa.sumergirse(profundidad)
        else:
            messagebox.showwarning("Error", "Solo submarinos pueden sumergirse")

    def submarino_emerger(self):
        if isinstance(self.plataforma_activa, Submarino):
            self.plataforma_activa.emerger()
        else:
            messagebox.showwarning("Error", "Solo submarinos pueden emerger")

    def lanzar_helicoptero(self):
        if isinstance(self.plataforma_activa, Fragata):
            if self.plataforma_activa.helicopterosEmb > 0:
                self.plataforma_activa.helicopterosEmb -= 1
                messagebox.showinfo("Helicóptero", f"Helicóptero lanzado desde {self.plataforma_activa.nombre}")
            else:
                messagebox.showwarning("Sin helicópteros", "No quedan helicópteros disponibles")
        else:
            messagebox.showwarning("Error", "Solo fragatas pueden lanzar helicópteros")

    def llamar_patrulla(self):
        if isinstance(self.plataforma_activa, Corbeta):
            messagebox.showinfo("Patrulla", f"{self.plataforma_activa.nombre} ha llamado a una patrulla")
        else:
            messagebox.showwarning("Error", "Solo corbetas pueden llamar patrullas")

# --------- Ejecutar ---------
if __name__ == "__main__":
    root = tk.Tk()
    app = App(root)
    root.mainloop()
