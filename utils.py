from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def verify_password(plain_password, hashed_password):
    # Truncate password if longer than 72 characters to avoid bcrypt limitation
    if len(plain_password) > 72:
        plain_password = plain_password[:72]
    return pwd_context.verify(plain_password, hashed_password)


def get_password_hash(password):
    # Truncate password if longer than 72 characters to avoid bcrypt limitation
    if len(password) > 72:
        password = password[:72]
    return pwd_context.hash(password)