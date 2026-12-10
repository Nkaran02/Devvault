from databases.mysql import Base, engine

from models.user import User

def init_db():
    print("Registerd Tables:", Base.metadata.tables.keys())
    Base.metadata.create_all(bind=engine)
    print("Tables created successfully")

