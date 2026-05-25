from fastapi import APIRouter, HTTPException,Depends
from jose import jwt
from passlib.context import CryptContext
from app.database import cur
from fastapi import Depends
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm

router = APIRouter()

pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)

SECRET_KEY = "mysecretkey"
ALGORITHM ="HS256"
oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="login"
)

@router.post("/login")
def login(
    form_data: OAuth2PasswordRequestForm = Depends()
):

    cur.execute(
        """
        SELECT * FROM employee
        WHERE name = %s
        """,
        (form_data.username,)
    )

    user = cur.fetchone()

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    stored_password = user[5]

    if not pwd_context.verify(
        form_data.password,
        stored_password
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid password"
        )

    token = jwt.encode(
        {"user_id": user[0],
         "role": user[6]
         },
        SECRET_KEY,
        algorithm=ALGORITHM
    )

    print(token)
    return {
        "access_token": token,
        "token_type": "bearer"
    }

def verify_token(token: str = Depends(oauth2_scheme)):
    def admin_or_manager(user):
        if user["role"] not in ["admin","manager"]:
            raise HTTPException(
                status_code=403,
                detail="Access denied"
            )
    try:
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )
        return payload
    except:
        raise HTTPException(
            status_code=401,
            detail="Invalid token"
        )
def admin_or_manager(user):
        if user["role"] not in ["admin","manager"]:
            raise HTTPException(
                status_code=403,
                detail="Access denied"
            )