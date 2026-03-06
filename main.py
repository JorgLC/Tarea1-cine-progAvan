from models import *
from enums import *
from datetime import datetime

#Usuarios
usuario1=Usuario(1, "Jorge", "jorge.lazcano.cam14@email.com", "775 215 8858", 100)
usuario2=Usuario(2, "Alessandro", "geragonlez@gmail.com", "775 100 8919", 67)
usuario3=Usuario(3, "Sofia", "sofia.martinez@gmail.com", "775 123 4567", 89)
usuario4=Usuario(4, "Diego", "diego.gonzalez@gmail.com", "775 987 6543", 120)
usuario5=Usuario(5, "Valentina", "valentina.lopez@gmail.com", "775 456 7890", 95)
usuario6=Usuario(6, "Mateo", "mateo.romero@gmail.com", "775 321 0987", 110)
usuario7=Usuario(7, "Camila", "camila.sanchez@gmail.com", "775 567 8901", 105)
usuario8=Usuario(8, "Santiago", "santiago.rodriguez@gmail.com", "775 432 1098", 115)
usuario9=Usuario(9, "Isabella", "isabella.lopez@gmail.com", "775 654 3210", 90)
usuario10=Usuario(10, "Sebastian", "sebastian.garcia@gmail.com", "775 210 9876", 100)

usuario2.login()
usuario4.logout()
usuario7.actualizar_datos("sacam@gmail.com", "775 555 4321")
usuario10.crear_reserva()
usuario3.consultar_promociones()
usuario10.cancelar_reserva()

#empleados
empleado1=Empleado(1, "Ana", "ana.martinez@cinepolis.com", "775 555 1234", 1, Rol.taq.value, datetime(2023, 1, 1, 8, 17))
empleado2=Empleado(2, "Luis", "luis.gomez@cinepolis.com", "775 555 5678", 2, Rol.ad.value, datetime(2023, 1, 1, 7, 16))
empleado3=Empleado(3, "Maria", "maria.lopez@cinepolis.com", "775 555 9012", 3, Rol.taq.value, datetime(2023, 1, 1, 9, 18))
empleado4=Empleado(4, "Carlos", "carlos.rodriguez@cinepolis.com", "775 555 3456", 4, Rol.taq.value, datetime(2023, 1, 1, 10, 19))
empleado5=Empleado(5, "Sofia", "sofia.lopez@cinepolis.com", "775 555 7890", 5, Rol.lim.value, datetime(2023, 1, 1, 8, 17))
empleado6=Empleado(6, "Jorge", "jorge.lopez@cinepolis.com", "775 555 0987", 6, Rol.taq.value, datetime(2023, 1, 1, 9, 18))
empleado7=Empleado(7, "Valentina", "valentina.lopez@cinepolis.com", "775 555 4321", 7, Rol.taq.value, datetime(2023, 1, 1, 10, 19))
empleado8=Empleado(8, "Diego", "diego.gonzalez@cinepolis.com", "775 555 7890", 8, Rol.lim.value, datetime(2023, 1, 1, 8, 17))
empleado9=Empleado(9, "Camila", "camila.sanchez@cinepolis.com", "775 555 1234", 9, Rol.taq.value, datetime(2023, 1, 1, 9, 18))
empleado10=Empleado(10, "Santiago", "santiago.lopez@cinepolis.com", "775 555 0987", 10, Rol.lim.value, datetime(2023, 1, 1, 10, 19))

empleado5.login()
empleado2.marcar_entrada()
empleado10.gestionar_funciones()
empleado2.gestionar_funciones()

#Salas
sala1=Sala(1, "Sala 1", "Nivel 1", TipoSala.s2d.value, 60, False)
sala2=Sala(2, "Sala 2", "Nivel 1", TipoSala.s2d.value, 60, False)
sala3=Sala(3, "Sala 3", "Nivel 1", TipoSala.s3d.value, 50, False)
sala4=Sala(4, "Sala 4", "Nivel 2", TipoSala.IMAX.value, 40, True)
sala5=Sala(5, "Sala 5", "Nivel 2", TipoSala.IMAX.value, 40, True)
sala6=Sala(6, "Sala 6", "Nivel 1", TipoSala.s2d.value, 60, False)
sala7=Sala(7, "Sala 7", "Nivel 2", TipoSala.s3d.value, 50, False)
sala8=Sala(8, "Sala VIP A", "Zona VIP", TipoSala.s2d.value, 20, True)
sala9=Sala(9, "Sala VIP B", "Zona VIP", TipoSala.s3d.value, 20, True)
sala10=Sala(10, "Sala Macro", "Nivel 2", TipoSala.IMAX.value, 100, False)

sala1.obtener_sala()
sala10.limpiarEspacio()
sala8.verificar_disponibilidad()
sala3.ajustar_aforo(45)
sala4.obtener_sala()

#Productos
productos=[]
productos.append(Productos(1, "Palomitas Grandes", 85.0, "Snacks"))
productos.append(Productos(2, "Refresco Mediano", 45.0, "Bebidas"))
productos.append(Productos(3, "Hot Dog", 60.0, "Comida"))
productos.append(Productos(4, "Nachos con Queso", 70.0, "Snacks"))
productos.append(Productos(5, "Chocolate Crunch", 35.0, "Dulces"))
productos.append(Productos(6, "Agua Ciel 600ml", 30.0, "Bebidas"))  
productos.append(Productos(7, "Combo Pareja", 210.0, "Combos"))
productos.append(Productos(8, "Entrada 2D Adulto", 80.0, "Boletos"))
productos.append(Productos(9, "Entrada 3D Niño", 65.0, "Boletos"))
productos.append(Productos(10, "Cubeta Promocional", 150.0, "Promos"))
productos.append(Productos(11, "Coca Cola 600ml", 20.0, "Comida"))

miStock = {"Coca Cola 600ml": 100, "Palomitas Grandes":50, "Refresco Mediano":50,"Hot Dog":20, "Nachos con Queso":10, "Chocolate Crunch":20, "Agua Ciel 600ml":70, "Combo Pareja":30, "Entrada 2D Adulto":200, "Entrada 3D Niño":200, "Cubeta Promocional":100}
zonaDeComida1=ZonaComida(productos, miStock, 1,"zona comida", "planta baja")
print(f"\n[SISTEMA]: La {zonaDeComida1.nombreE} ha recibido exitosamente {len(zonaDeComida1.listaProductos)} productos en su sistema.")
zonaDeComida1.mostrar_productos()
zonaDeComida1.vender_producto("Coca Cola 600ml", 2)
zonaDeComida1.vender_producto("Cubeta Promocional", 2)
zonaDeComida1.actualizar_inventario("Coca Cola 600ml", 50)
zonaDeComida1.limpiarEspacio()


#Peliculas
pelicula1 = Pelicula(1, "Marty Supreme", 120, "C", "Acción")
pelicula2 = Pelicula(2, "Interestelar", 169, "B", "Ciencia Ficción")
pelicula3 = Pelicula(3, "Oppenheimer", 180, "C", "Drama/Histórico")
pelicula4 = Pelicula(4, "Minions", 91, "AA", "Animación")
pelicula5 = Pelicula(5, "Five Nights at Freddy's", 110, "B", "Terror")
pelicula6 = Pelicula(6, "EndGame", 181, "B", "Acción/Sci-Fi")
pelicula7 = Pelicula(7, "Spiderman: No Way Home", 148, "B", "Acción")
pelicula8 = Pelicula(8, "Planeta de los simios", 112, "B", "Ciencia Ficción")
pelicula9 = Pelicula(9, "Fragmentado", 117, "B15", "Thriller")
pelicula10 = Pelicula(10, "Smile", 115, "C", "Terror")
pelicula1.obtener_sinopsis()
print("\n")
pelicula5.obtener_sinopsis()
pelicula4.esAptaPublico()
pelicula3.esAptaPublico()

#Funciones
funcion1=Funcion(1, pelicula1.titulo, sala1, datetime(2026, 3, 5, 16, 0), 80.0)
funcion2=Funcion(2, pelicula2.titulo, sala2, datetime(2026, 3, 5, 18, 30), 85.0)
funcion3=Funcion(3, pelicula3.titulo, sala4, datetime(2026, 3, 5, 20, 0), 120.0)
funcion4=Funcion(4, pelicula4.titulo, sala3, datetime(2026, 3, 5, 14, 0), 75.0)
funcion5=Funcion(5, pelicula5.titulo, sala7, datetime(2026, 3, 5, 22, 15), 90.0)
funcion6=Funcion(6, pelicula6.titulo, sala10, datetime(2026, 3, 5, 17, 0), 110.0)
funcion7=Funcion(7, pelicula7.titulo, sala6, datetime(2026, 3, 5, 19, 45), 85.0)
funcion8=Funcion(8, pelicula8.titulo, sala1, datetime(2026, 3, 5, 13, 0), 80.0)
funcion9=Funcion(9, pelicula9.titulo, sala5, datetime(2026, 3, 5, 21, 0), 120.0)
funcion10=Funcion(10, pelicula10.titulo, sala8, datetime(2026, 3, 5, 23, 30), 150.0)

funcion9.obtener_detalles()
funcion1.calcular_asientos_lib()
funcion3.obtener_detalles()

#Promociones
promo1=Promocion("CINEM421", "Descuento del 20% en cualquier funcion", 20, datetime(2026, 10, 10))
promo2=Promocion("2X1VISA", "2x1 en funciones 2D pagando con VISA", 50, datetime(2026, 12, 31))
promo3=Promocion("MARTES2X1", "2x1 en funciones 2D los martes y miercoles", 50, datetime(2026, 12, 31))

#reservas
reserva1=Reserva(1, usuario1, funcion1, Estado.pagada.value)
reserva2=Reserva(2, usuario10, funcion5, Estado.pendiente.value)
reserva3=Reserva(3, usuario8, funcion3, Estado.cancelada.value)
reserva4=Reserva(4, usuario3, funcion7, Estado.pagada.value)
reserva5=Reserva(5, usuario5, funcion2, Estado.pendiente.value)
reserva6=Reserva(6, usuario4, funcion4, Estado.pagada.value)
reserva7=Reserva(7, usuario6, funcion6, Estado.cancelada.value)
reserva8=Reserva(8, usuario2, funcion1, Estado.pendiente.value)
reserva9=Reserva(9, usuario9, funcion9, Estado.pagada.value)
reserva10=Reserva(10, usuario7, funcion10, Estado.pendiente.value)


reserva1.generar_ticket()
promo1.validar(reserva1.usuario.nombre)
reserva1.aplicar_promocion(promo1)
reserva1.confirmar_pago()

reserva2.generar_ticket()
promo3.validar(reserva2.usuario.nombre)
reserva2.aplicar_promocion(promo3)
reserva2.confirmar_pago()

reserva8.generar_ticket()
promo2.validar(reserva8.usuario.nombre)
reserva8.aplicar_promocion(promo2)
reserva8.confirmar_pago()