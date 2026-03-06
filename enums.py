from enum import Enum
class Rol(Enum):
    taq = "Taquillero"
    ad = "Administrador"
    lim = "Limpieza"

class TipoSala(Enum):
    s2d = "2D"
    s3d = "3D"
    IMAX = "IMAX"

class Estado(Enum):
    pendiente="PENDIENTE"
    pagada="PAGADA"
    cancelada="CANCELADA"

class Productos():
    def __init__(self, idProducto, nombreP, precioP, categoriaP):
        self.idProducto=idProducto
        self.nombreP=nombreP
        self.precioP=precioP    
        self.categoriaP=categoriaP
    def mostrar_detalle(self):
        print(f"ID: {self.idProducto} | {self.nombreP} (${self.precioP}) - categoria: {self.categoriaP}")