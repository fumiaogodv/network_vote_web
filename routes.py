from pkgutil import get_data

from flask import render_template, request
from models import db, Toupiao
from collections import Counter

def register_routes(app):
    @app.route("/")
    def main():
        tou = Toupiao.query.all()
        return render_template("index.html", item=tou)

    @app.route("/toupiao", methods=["GET", "POST"])
    def toupiao_page():
        message=" "
        tou = Toupiao.query.all()
        if request.method == "POST":
            name = request.form.get("name")
            telephomenum = request.form.get("telephomenum")
            quesitionone = request.form.get("quesitionone")
            favorite_game = request.form.get("favorite_game")
            passwords=request.form.get("passwords")
            email=request.form.get("email")
            gender=request.form.get("gender")
            messages=request.form.get("messages")
            day_time=request.form.get("metting")
            birthdate=request.form.get("birthdate")
            num=request.form.get("num")
            favorite_movie = request.form.getlist("favorite_movie")

            exist_phonenum=Toupiao.query.filter_by(telephomenum=telephomenum).first()
            exist_email=Toupiao.query.filter_by(email=email).first()

            if exist_phonenum:          #手机号和邮件唯一性判断
                message = "该手机号已投票"
            elif  exist_email:
                message="该邮箱地址已注册"
            elif name and telephomenum and num and email and passwords:
                new_toupiao = Toupiao(
                    name=name,
                    telephomenum=telephomenum,
                    quesitionone=quesitionone,
                    favorite_game=favorite_game,
                    favorite_movie=",".join(favorite_movie),
                    num=num,
                    birthdate=birthdate,
                    messages=messages,
                    email=email,
                    passwords=passwords,
                    gender=gender,
                    day_time=day_time,
                )
                db.session.add(new_toupiao)
                db.session.commit()
                tou = Toupiao.query.all()
                return render_template("index.html", item=tou)
        return render_template("toupiao.html", item=tou,message=message)


