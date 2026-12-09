from sqlalchemy import create_engine
from models import Base

#Создаем подключение к файлу базы
engine = create_engine('sqlite:///univer.db')

#Создаем таблицы
Base.metadata.create_all(engine)