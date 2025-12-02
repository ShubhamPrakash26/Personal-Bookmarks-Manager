from app import create_app

def create_wsgi_app():
    return create_app()

app = None  # Don't create app at import time

if __name__ == "__main__":
    app = create_app()
    app.run()
