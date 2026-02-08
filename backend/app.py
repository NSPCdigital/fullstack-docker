from flask import Flask
from flask_restful import Api
from flask_jwt_extended import JWTManager
from flask_cors import CORS
from flasgger import Swagger
from config import Config
from models import db, bcrypt
from resources import UserRegister, UserLogin, TaskList, TaskResource

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)
bcrypt.init_app(app)
jwt = JWTManager(app)
CORS(app)
api = Api(app)
swagger = Swagger(app)

with app.app_context():
    db.create_all()

api.add_resource(UserRegister, '/register')
api.add_resource(UserLogin, '/login')
api.add_resource(TaskList, '/tasks')
api.add_resource(TaskResource, '/tasks/<int:task_id>')

if __name__ == '__main__':
    # Ważne: host='0.0.0.0' pozwala na połączenia z zewnątrz kontenera
    app.run(host='0.0.0.0', port=5000, debug=True)