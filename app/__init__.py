# from flask import Flask
# from flask_sqlalchemy import SQLAlchemy

# db = SQLAlchemy()


# def create_app():
#     app = Flask(__name__)

#     app.config["SECRET_KEY"] = "Your_secret_key"
#     app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///todo.db"
#     app.config["SQLALCHEMY_TRACK_MODIFICATION"] = False

#     # db.__init__(app)  #to conn DataBase
#     db.init_app(app)  # ✅ Correct method

#     from app.routes.auth import auth_bp

#     # from app.routes.auth import tasks_bp
#     from app.routes.task import task_bp

#     app.register_blueprint(auth_bp)
#     # app.register_blueprint(tasks_bp)
#     app.register_blueprint(task_bp)

#     return app


from flask import Flask
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


def create_app():
    app = Flask(__name__)

    app.config["SECRET_KEY"] = "Your_secret_key"
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///todo.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False  # ✅ fixed typo

    db.init_app(app)  # ✅ Correct method

    from app.routes.auth import auth_bp
    from app.routes.task import task_bp  # ✅ Now matches file

    app.register_blueprint(auth_bp)
    app.register_blueprint(task_bp)

    return app
