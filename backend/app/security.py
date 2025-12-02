from flask_security import SQLAlchemyUserDatastore
from . import db
from .models import User, Role

user_datastore = SQLAlchemyUserDatastore(db, User, Role)
