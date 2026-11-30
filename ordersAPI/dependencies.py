from models import db
from sqlalchemy.orm import sessionmaker

def get_session():
    # Abrir uma sessao
    Session = sessionmaker(bind=db)
    session = Session()
    return session