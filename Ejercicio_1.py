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

#_____________________
# ------PROGRAMA------
capitan1 = Capitan("Juan Perez", "Comodoro", 15)
capitan2 = Capitan("Maria Lopez", "Capitán de Fragata", 10)
capitan3 = Capitan("Carlos Ramirez", "Capitán de Corbeta", 8)

fragata1 = Fragata("Fragata A", "España", 140, 5000, 30, 0, 100, 
                   misilesAntiaereos=10, helicopterosEmb=2, rolPrincipal="Defensa AA")
corbeta1 = Corbeta("Corbeta B", "Italia", 90, 1500, 28, 0, 80, 
                   misilesAntibuque=8, autonomiaDias=15)
submarino1 = Submarino("Submarino C", "Alemania", 70, 2000, 25, 0, 90, 
                       profundidadMaxima=300, tipoPropulsion="Diesel-Eléctrico", tubosLanzatorpedos=6)

capitan1.asumirMando(fragata1)
capitan2.asumirMando(corbeta1)
capitan3.asumirMando(submarino1)

flota_atlantico = ClaseFlota("Flota del Atlántico", "Atlántico Norte")

flota_atlantico.agregarPlataforma(fragata1)
flota_atlantico.agregarPlataforma(corbeta1)
flota_atlantico.agregarPlataforma(submarino1)

def mostrar_info_plataforma(plataforma):
    print(f"\n--- {plataforma.nombre} ---")
    print(f"País: {plataforma.pais}")
    print(f"Eslora: {plataforma.eslora} m, Desplazamiento: {plataforma.desplazamiento} t")
    print(f"Velocidad máxima: {plataforma.velocidadMaxima} nudos, Velocidad actual: {plataforma.velocidad}")
    print(f"Vida: {plataforma.vida}")
    print(f"Capitán: {plataforma.comanda.__self__.nombre if hasattr(plataforma, 'comanda') else 'Sin capitán'}")
    if isinstance(plataforma, Fragata):
        print(f"Misiles AA: {plataforma.misilesAntiaereos}, Helicópteros: {plataforma.helicopterosEmb}, Rol: {plataforma.rolPrincipal}")
    elif isinstance(plataforma, Corbeta):
        print(f"Misiles Antibuque: {plataforma.misilesAntibuque}, Autonomía: {plataforma.autonomiaDias} días")
    elif isinstance(plataforma, Submarino):
        print(f"Profundidad máxima: {plataforma.profundidadMaxima} m, Propulsión: {plataforma.tipoPropulsion}, Tubos: {plataforma.tubosLanzatorpedos}")
    print(f"Sistemas: Armas y Sensores conectados")

for p in flota_atlantico.plataformas:
    mostrar_info_plataforma(p)

# --- Simulación ---
print("\n--- SIMULACIÓN ---")

print("\nFlota ordena ataque:")
for p in flota_atlantico.plataformas:
    if isinstance(p, Fragata):
        p.SistemaArmas.dispararArma("misil_aa")
    elif isinstance(p, Corbeta):
        p.SistemaArmas.dispararArma("misil_antibuque")
    elif isinstance(p, Submarino):
        p.SistemaArmas.dispararArma("torpedo")

print("\nFragata navega rumbo 90 a 20 nudos:")
fragata1.navegar(90, 20)

print("\nCorbeta recibe daño:")
corbeta1.recibirDanio()

print("\nSubmarino se sumerge 200 m:")
submarino1.sumergirse(200)

print("\nFragata despega helicóptero:")
if fragata1.helicopterosEmb > 0:
    fragata1.helicopterosEmb -= 1
    print("Helicóptero despegado")
else:
    print("No hay helicópteros disponibles")

print("\n--- Estado operativo de cada plataforma ---")
for p in flota_atlantico.plataformas:
    print(f"{p.nombre} operativa: {p.estaOperativa()}")

# Información final
print("\n--- Información final de la flota ---")
for p in flota_atlantico.plataformas:
    mostrar_info_plataforma(p)
