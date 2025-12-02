import os
from app import create_app, db
from app.security import user_datastore
from flask_migrate import Migrate

app = create_app()

# Fix for CLI commands
app.app_context().push()
