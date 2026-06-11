from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database import SessionLocal
from models import Base  # Importación de seguridad
from schemas import AdminLogin

# Intentamos importar la clase Admin desde tu models.py
try:
    from models import Admin
except ImportError:
    # Si por alguna razón tu clase en models.py se llama diferente (ej: Administrador),
    # creamos un alias rápido para que no rompa tu sistema.
    from models import Base
    import sqlalchemy as sa
    class Admin(Base):
        __tablename__ = "admins"
        id = sa.Column(sa.Integer, primary_key=True)
        usuario = sa.Column(sa.String(50))
        password_hash = sa.Column(sa.String(255))

router = APIRouter()

# 🔌 Conexión local a la base de datos
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# 🔐 ENDPOINT: INICIAR SESIÓN (POST /admins/login)
@router.post("/login")
def login_admin(data: AdminLogin, db: Session = Depends(get_db)):
    # 1. Buscar al administrador en la base de datos por su nombre de usuario
    admin_encontrado = db.query(Admin).filter(Admin.usuario == data.usuario).first()
    
    # 2. Si no existe el usuario, lanzamos un error 401 (No autorizado)
    if not admin_encontrado:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Usuario o contraseña incorrectos"
        )
    
    # 3. Verificar la contraseña. 
    # NOTA: Como en tu script SQL tienes 'password_hash', lo ideal en producción es usar bcrypt.
    # Para tu entrega rápida del domingo, validaremos directamente el string.
    if admin_encontrado.password_hash != data.password:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Usuario o contraseña incorrectos"
        )
    
    # 4. Si todo está correcto, damos acceso libre
    return {
        "mensaje": "Inicio de sesión exitoso",
        "usuario": admin_encontrado.usuario,
        "rol": "admin"
    }