from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()  # 先创建 db 对象，不绑定 app

class Toupiao(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(10), nullable=False)
    telephomenum = db.Column(db.String(10), unique=True, nullable=False)
    quesitionone = db.Column(db.String(10), nullable=True)
    favorite_game = db.Column(db.String(10), nullable=True)
    aaaa = db.Column(db.String(20), nullable=True, default="")
    favorite_movie = db.Column(db.String(200))
    num = db.Column(db.Integer, nullable=False)  # 整数
    passwords = db.Column(db.String(64), nullable=False)  # 密码一般设大一点
    email = db.Column(db.String(120), unique=True, nullable=False)  # 邮箱长度一般长一些
    birthdate = db.Column(db.String(10), nullable=True)  # 用字符串存日期
    day_time = db.Column(db.String(10), nullable=True)  # 用字符串存时间
    gender = db.Column(db.Enum('male', 'female'), nullable=True)  # 枚举
    messages = db.Column(db.Text, nullable=True)  # 长文本

    #将名字,电话,密码,邮件,年龄设为非空,和前面的逻辑判断对应