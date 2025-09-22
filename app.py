from flask import Flask
from models import db
from routes import register_routes

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///todo.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

# 绑定 db 到 app
db.init_app(app)

# 创建数据库表
with app.app_context():
    db.create_all()

# 注册路由
register_routes(app)

if __name__ == "__main__":
    app.run(debug=True)
