#definig how my db should look
from sqlalchemy import Column, BigInteger, String
from databases.mysql import Base

class User(Base):
    __tablename__ = "users"

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    username = Column(String(100), unique=True, nullable=False)
    email = Column(String(255), unique=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    user_role = Column(String(50), default="USER", nullable=False)

    
