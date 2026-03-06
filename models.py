from enums import *
from datetime import datetime
#Modulo personas
class Persona():
    def __init__(self,a,b,c,d):
        self.idPersona=a
        self.nombre=b
        self.email=c
        self.telefono=d
    def login(self):
        print(f"El usuario {self.nombre}, inicio sesion correctamente.\n")

    def logout(self):
        print("Se cerro la sesion correctamente.\n")
    
    def actualizar_datos(self, nc, nd):
        print(f"\n[SISTEMA]: Actualizando datos de {self.nombre}...")
        print(f"email: {self.email}\nTelefono: {self.telefono}")
        self.email=nc
        self.telefono=nd
        print(f"\nNuevos datos:\nEmail: {nc}\nTelefono: {nd}\n")

class Usuario(Persona):
    def __init__(self,idPersona, nombre, email, telefono, puntosFid):
        super().__init__(idPersona, nombre, email, telefono)
        self.puntosFidelidad=puntosFid
        self.historialReservas=[]

    def crear_reserva(self):
        print("Se ha creado la reserva correctamente.")
        self.historialReservas.append(f"Reserva creada el {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} por: {self.nombre}")
        for x in self.historialReservas:
            print(f"{x}")
        print("\n")
    def consultar_promociones(self):
        print("\n<<Promociones>>\n")
        print("- Martes y miercoles al 2x1 \n- 2x1 en 2D pagando con VISA \n- 2x1 al presentar tu ultimo ticket en taquilla de una sala 2D.\n - 20% de descuento con el cupon 'CINEMA'\n")
    def cancelar_reserva(self):
        print("La reserva se ha cancelado correctamente.\n")

class Empleado(Persona):
    def __init__(self, idPersona, nombre, email, telefono, idEmp,rol,schedule):
        super().__init__(idPersona, nombre, email, telefono)
        self.idEmpleado=idEmp
        self.rol=rol
        self.horario=schedule.strftime("%H:%M") 
    def marcar_entrada(self):
        ahora = datetime.now()
        print(f"Hora de entrada de {self.nombre}: {ahora}")
    def gestionar_funciones(self):
        if self.rol!=Rol.ad.value:
            print(f"({self.nombre} - {self.rol})Se ha denegado el acceso.\nRol requerido: {Rol.ad.value}")
        else:
            print(f"({self.nombre} - {self.rol})Se ha concedido el acceso\n Bienvenido {self.nombre}")

#Infraestructura
class Espacio():
    def __init__(self,idEspacio, nombreE, ubicacion):
        self.idEspacio=idEspacio
        self.nombreE=nombreE
        self.ubicacion=ubicacion
    def verificar_disponibilidad(self):
        print(f"El espacio {self.nombreE} esta disponible para su uso.")
    def limpiarEspacio(self):
        print(f"El espacio {self.nombreE} ha sido limpiado.")
        
class Sala(Espacio):
    def __init__(self, idEspacio, nombreE, ubicacion, tipo, capacidad, VIP):
        super().__init__(idEspacio, nombreE, ubicacion)
        self.tipo=tipo
        self.capacidad=capacidad
        self.vip=VIP
    def ajustar_aforo(self, nAforo):
        self.tipo=nAforo
    def obtener_sala(self):
        print(f"ID: {self.idEspacio} | {self.nombreE} - {self.ubicacion} | {self.tipo}({self.capacidad}) | VIP: {self.vip}")

class ZonaComida(Espacio):
    def __init__(self,listaProductos, stock, idEspacio, nombreE, ubicacion):
        super().__init__(idEspacio, nombreE, ubicacion)
        self.listaProductos=listaProductos
        self.stock=stock
    def vender_producto(self,nombreProducto,cantidad):
        if nombreProducto in self.stock and self.stock[nombreProducto] >= cantidad:
            self.stock[nombreProducto]-=cantidad
            print(f"Venta de {cantidad} {nombreProducto}(s)")
        else:
            print(f"[ERROR]: La venta no pudo realizarse, stock disponible: {self.stock[nombreProducto]}")
    def actualizar_inventario(self,nuevoStock,nombreProducto):
        if nombreProducto in self.stock:
            self.stock[nombreProducto]+=nuevoStock
            print("[SISTEMA]: Inventario actualizado")
        else:
            self.stock[nombreProducto]=nuevoStock
    def mostrar_productos(self):
        print(f"------- Lista de objetos ({len(self.listaProductos)}) --------")
        for x in self.listaProductos:
            x.mostrar_detalle()
        print("----- Fin de la lista -----")

#Logica de funciones
class Pelicula():
    def __init__(self, idPelicula, titulo, duracion, clasificacion,genero):
        self.idPelicula=idPelicula
        self.titulo=titulo
        self.duracion=duracion
        self.clasificacion=clasificacion
        self.genero=genero
    def obtener_sinopsis(self):
        match self.idPelicula:
            case 1:
                print("Marty Supreme \n(2025), dirigida por Josh Safdie y protagonizada por Timothée Chalamet, es un drama deportivo ambientado en los años 50 que narra la ascensión de Marty Mauser, un joven prodigio y estafador del tenis de mesa. Inspirada libremente en la leyenda del ping-pong Marty Reisman, la película sigue a un personaje obsesivo y ambicioso que busca transformar un deporte despreciado en un espectáculo de masas, enfrentando desafíos, apuestas ilegales y la búsqueda de la grandeza. ")
            case 2:
                print("Interestelar \n(2014) es una épica de ciencia ficción dirigida por Christopher Nolan que sigue a un grupo de astronautas, liderados por el expiloto Cooper, en una misión desesperada a través de un agujero de gusano cerca de Saturno. Buscan un nuevo hogar habitable para la humanidad, ya que la Tierra se está volviendo inhabitable debido a plagas y crisis climáticas. ")
            case 3:
                print("Oppenheimer \n(2023), dirigida por Christopher Nolan, es un thriller biográfico que narra la vida de J. Robert Oppenheimer. Se centra en su papel como líder del Proyecto Manhattan durante la Segunda Guerra Mundial, el desarrollo de la primera bomba atómica y el profundo dilema moral y las consecuencias políticas que enfrentó después de su creación. ")
            case 4:
                print("Minions \n(2015) es una precuela de Mi villano favorito que narra cómo estas criaturas amarillas, cuyo propósito es servir al villano más despreciable, caen en depresión tras perder a sus amos. Kevin, Stuart y Bob emprenden un viaje para buscar un nuevo jefe, terminando trabajando para la supervillana Scarlet Overkill")
            case 5:
                print("Five Nights at Freddy's(FNAF)\n es una franquicia de terror centrada en un guardia nocturno, frecuentemente Mike Schmidt, que debe sobrevivir cinco noches en la pizzería 'Freddy Fazbear's Pizza'. Los animatrónicos del local cobran vida, poseídos por las almas de niños asesinados por William Afton, y buscan venganza.")
            case 6:
                print("EndGame \nDespués de los eventos devastadores de 'Avengers: Infinity War', el universo está en ruinas debido a las acciones de Thanos, el Titán Loco. Con la ayuda de los aliados que quedaron, los Vengadores deberán reunirse una vez más para intentar detenerlo y restaurar el orden en el universo de una vez por todas.")
            case 7:
                print("Spiderman: No Way Home \nTras revelarse la identidad de Peter Parker como Spider-Man por Mysterio, su vida y reputación se desmoronan. Desesperado, recurre al Doctor Strange para borrar el secreto de la mente de todos, pero el hechizo sale mal, abriendo el multiverso y atrayendo a peligrosos villanos de otras realidades, obligando a Peter a aprender qué significa realmente ser un héro")
            case 8:
                print("Planeta de los simios \nGeorge Taylor forma parte de la tripulación de una nave espacial en una misión de larga duración que se estrella en un planeta desconocido y aparentemente carente de vida inteligente. Sin embargo, pronto se dará cuenta de que está gobernado por una raza de simios mentalmente muy desarrollados que esclavizan a unos seres humanos que son incapaces de comunicarse. Cuando su líder, el doctor Zaius, descubre que Taylor posee el don de la palabra, decide eliminarlo.")
            case 9:
                print("Fragmentado \n(2016) es un thriller psicológico dirigido por M. Night Shyamalan. La trama sigue a Kevin (James McAvoy), un hombre con trastorno de identidad disociativo y 23 personalidades, quien secuestra a tres adolescentes. El conflicto central surge con la inminente aparición de una temida personalidad número 24, 'la Bestia', mientras la psiquiatra de Kevin intenta comprender su fragmentación. ")
            case 10:
                print("Smile \nDespués de presenciar un incidente extraño y traumático que involucra a un paciente, la Dra. Rose Cotter comienza a experimentar sucesos aterradores que no puede explicar. A medida que un terror abrumador comienza a apoderarse de su vida, Rose debe enfrentar su inquietante pasado para poder sobrevivir y escapar de su nueva y horrible realidad.")
    def esAptaPublico(self):
        if self.clasificacion=="A" or self.clasificacion=="AA":
            print(f"\nLa pelicula {self.titulo}, es apta para todo publico")
        else:
            print(f"\nLa pelicula {self.titulo}, no es apta para todo publico")

class Funcion():
    def __init__(self, idFuncion, pelicula, salaF, horarioInicio, precioBase):
        self.idFuncion=idFuncion
        self.pelicula=pelicula
        self.salaF=salaF
        self.horarioInicio=horarioInicio
        self.precioBase=precioBase
        self.asientosOcupados=["A2"]
    def calcular_asientos_lib(self):
        self.salaF.capacidad-len(self.asientosOcupados)
        print(f"asientos ocupados: {self.asientosOcupados}")
    
    def obtener_detalles(self):
        print(f"ID: {self.idFuncion} {self.pelicula} | Sala: {self.salaF.nombreE} | Inicia: {self.horarioInicio} | (${self.precioBase})")

#gestion comercial
class Promocion():
    def __init__(self, codigo, descripcion, percentDescuento, fechaExp):
        self.codigo=codigo
        self.descripcion=descripcion
        self.percentDescuento=percentDescuento
        self.fechaExp=fechaExp
        self.limFecha=datetime.now()
    def validar(self,usuarioNombre):
        print(f"Validando cupon {self.codigo} para {usuarioNombre}...")
        if self.fechaExp < self.limFecha:
            print(f"[SISTEMA]: {usuarioNombre}, El cupon {self.codigo} ({self.descripcion}) ha vencido el {self.fechaExp}")
        else:
            print(f"[SISTEMA]: {usuarioNombre}, su cupon {self.codigo} ({self.descripcion}), es valido")

    def aplicar_descuento(self, monto):
        ahorro=monto*(self.percentDescuento / 100)
        return monto-ahorro

class Reserva():
    def __init__(self, idReserva, usuario, funcion, estado):
        self.idReserva=idReserva
        self.usuario=usuario
        self.funcion=funcion
        self.asientos=[]
        self.estado=estado
        self.montoTotal=funcion.precioBase

    def confirmar_pago(self):
        self.estado=Estado.pagada.value
        print(f"[SISTEMA]: Resumen de la reserva {self.idReserva}: ")
        print("-----------------------------------")
        print(f"Usuario: {self.usuario.nombre}\nPelicula: {self.funcion.pelicula}({self.funcion.horarioInicio})\nSala: {self.funcion.salaF.nombreE}\nAsientos: {self.asientos}\nMonto Total: ${self.montoTotal:.2f}\nEstado: {self.estado}")
        print("-----------------------------------")

    def generar_ticket(self):
        print("\n>>> Iniciando proceso de reserva...")
        print(f"usuario: {self.usuario.nombre} (Puntos: {self.usuario.puntosFidelidad})\nPelicula: '{self.funcion.pelicula}' | funcion: {self.funcion.salaF.nombreE}({self.funcion.salaF.tipo})")
        self.asientos=input("Seleccione sus asientos (separados por coma): ")
        self.asientos=[asiento.strip() for asiento in self.asientos.split(",")]
        print("[SISTEMA]: Verificando espacios disponibles...")
        for i in self.asientos:
            if i in self.funcion.asientosOcupados:
                print(f"[ERROR]: el asiento {self.funcion.asientosOcupados}, esta ocupado.")
                print("[SISTEMA]: Por favor, seleccione asientos disponibles.")
                self.generar_ticket()
        self.montoTotal=self.funcion.precioBase*len(self.asientos)
        print(f"[SISTEMA]: Asientos bloqueados con exito: {self.asientos}")
        print(f"Monto Base: ${self.montoTotal:.2f}")

    def aplicar_promocion(self, promocion):
        self.montoTotal = promocion.aplicar_descuento(self.montoTotal)
        return self.montoTotal
