from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import SessionLocal
from models import Reserva
from schemas import ReservaCreate

router = APIRouter()


# 🔥 Conexión a la base de datos
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# 🔥 CREAR RESERVA (POST)
@router.post("/")
def crear_reserva(data: ReservaCreate, db: Session = Depends(get_db)):

    nueva_reserva = Reserva(
        nombre=data.nombre_cliente,
        email=data.correo,
        telefono=data.telefono,
        destino_id=data.oferta_id,
        cantidad_personas=data.cantidad_personas,
        fecha_viaje=data.fecha_viaje,

        # campos obligatorios en tu BD
        metodo_pago="efectivo",
        precio_total=1000,
        estado="Pendiente"
    )

    db.add(nueva_reserva)

    try:
        db.commit()
        db.refresh(nueva_reserva)

        return {
            "mensaje": "Reserva creada correctamente",
            "id": nueva_reserva.id
        }

    except Exception as e:
        db.rollback()
        return {
            "error": str(e)
        }


# 🔥 VER RESERVAS (GET) - AÑADIDO
@router.get("/")
def obtener_reservas(db: Session = Depends(get_db)):
    reservas = db.query(Reserva).all()

    return [
        {
            "id": r.id,
            "nombre": r.nombre,
            "email": r.email,
            "telefono": r.telefono,
            "destino_id": r.destino_id,
            "cantidad_personas": r.cantidad_personas,
            "fecha_viaje": r.fecha_viaje,
            "metodo_pago": r.metodo_pago,
            "precio_total": r.precio_total,
            "estado": r.estado
        }
        for r in reservas
    ]

@router.patch("/{id}/estado")
def cambiar_estado_reserva(id: int, nuevo_estado: str, db: Session = Depends(get_db)):
    from fastapi import HTTPException  # Importación local para no alterar tus imports de arriba
    
    # Buscar la reserva usando tu modelo Reserva y el ID de la ruta
    reserva = db.query(Reserva).filter(Reserva.id == id).first()
    
    # Validación por si el ID no existe en MySQL
    if not reserva:
        raise HTTPException(
            status_code=404, 
            detail=f"No se encontró ninguna reserva con el ID {id}"
        )
    
    # Actualizar la columna estado mapeada en tu models.py
    reserva.estado = nuevo_estado
    
    try:
        db.commit()
        db.refresh(reserva)
        
        return {
            "mensaje": "Estado de la reserva actualizado correctamente",
            "id": reserva.id,
            "nuevo_estado": reserva.estado
        }
    except Exception as e:
        db.rollback()
        return {
            "error": f"Error al actualizar el estado: {str(e)}"
        }


# 🔥 ELIMINAR RESERVA (DELETE) - AÑADIDO
@router.delete("/{id}")
def eliminar_reserva(id: int, db: Session = Depends(get_db)):
    from fastapi import HTTPException  # Importación local para no alterar tus imports de arriba
    
    # Buscar la reserva antes de intentar borrarla
    reserva = db.query(Reserva).filter(Reserva.id == id).first()
    
    # Validación por si el registro no existe
    if not reserva:
        raise HTTPException(
            status_code=404, 
            detail=f"No se pudo eliminar: No existe la reserva con el ID {id}"
        )
    
    try:
        db.delete(reserva)
        db.commit()  # Confirmar borrado definitivo en MySQL
        
        return {
            "mensaje": f"La reserva con el ID {id} fue eliminada exitosamente"
        }
    except Exception as e:
        db.rollback()
        return {
            "error": f"Error al intentar eliminar: {str(e)}"
        }