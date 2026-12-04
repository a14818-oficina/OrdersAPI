# bibliotecas da aplicaçao 
pip install fastapi uvicorn sqlalchemy passlib[crypt] python-jose[cryptography] python-dotenv python-multipart

# Executar a aplicaçao 
uvicorn main:app --reload

# Modulo para migrar classes para a base de dados 
pip install alembic
alembic init alembic

# Configuraçoes alembic
No ficheiro alembic.init, alterrar o caminho da base de dados(sqlalchemy.url)
No ficheiro env.py, importar a variavel Base 
import sys
import os 
sys.apth.append(os.path.abspath(os.path.join(os.path.dirname(__file__),"..")))

Ainda no ficheiro env.py,antes da linha target_metadata:
from models import Base
target_metadata = Base.metadata

# Criar o ficheiro de migraçao
alembic revision --autogenerate -m "nome_migracao"

# Executar a migracao
alembic upgrade head

# Dependencia
# É uma funçao que retorna um valor que vai ser passada como parametro
# para outra funçao 

# Se der erro ao testar a password encriptada executar no terminal
py -m pip uninstall passlib bcrypt
py -m pip install passlib==1.7.4 bcrypt==4.0.1 