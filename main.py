from flask import Flask, render_template, request, flash, redirect, url_for, session
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime, timedelta
from modules import *


now = datetime.now()
@app.before_request
def func():
    session.permanent = True
    app.permanent_session_lifetime = timedelta(days=30)


@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method=='POST':
        username=request.form.get('username')
        password=request.form.get('password')
        admin='False'
        job = 'False'

        if not username or not password:
            flash('Все поля должны быть заполнены!')
            return render_template('register.html')
        
        new_user = Profile(username=username, password=password, admin=admin, job=job)

        try:
            db.session.add(new_user)
            db.session.commit()
            flash("Пользователь успешно создан", "success")
            return redirect(url_for('login'))
        
        except Exception as e:
            db.session.rollback()
            flash("Ошибка: возможно, такой никнейм уже занят.", "error")
            return render_template('register.html')
        
    return render_template('register.html')


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/biznes/')
def money():
    products=Product.query.all()
    return render_template('biznes.html', products=products)

@app.route('/requests')
def requests():
    user_id=session.get('user_id')
    if user_id:
        user = Profile.query.filter_by(id=user_id).first()
        if user.admin == 'True':
            req=Reqests.query.all()
            return render_template('requests.html', request=req)
        else:
            return redirect(url_for('index'))
    else:
        return redirect(url_for('login'))

@app.route('/company/')
def company():
    return render_template('company.html')

@app.route('/logout')
def logout():
    session.clear()
    flash("Вы успешно вышли из системы", "success")
    return redirect(url_for('login'))


@app.route('/adminpannel')
def adminpannel():
    user_id = session.get('user_id')
    if not user_id:
        flash("Пожалуйста, войдите в систему", "error")
        return redirect(url_for('login'))
    
    user = Profile.query.get(user_id)
    if not user or user.admin != 'True':
        flash("Доступ запрещён", "error")
        return redirect(url_for('index'))
    
    return render_template(
        'adminprofile.html', 
        user_id=user.id, 
        username=user.username, 
        job=user.job
    )

@app.route('/profile')
def profile():
    user_id = session.get('user_id')
    if not user_id:
        flash("Пожалуйста, войдите в систему", "error")
        return redirect(url_for('login'))
    
    profile = Profile.query.get(user_id)
    if not profile:
        session.clear()
        flash("Пользователь не найден", "error")
        return redirect(url_for('login'))
    
    messages = Message.query.filter_by(to=profile.username).all()
    
    hidpassword = "*" * len(profile.password)

    return render_template(
        'profile.html', 
        user_id=profile.id, 
        username=profile.username, 
        password=hidpassword, 
        messages=messages
    )


@app.route('/tehnology/')
def tech():
    return render_template('tehnology.html')


@app.route('/create/', methods=["GET", "POST"])
def create():
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        theme = request.form.get('theme')
        about = request.form.get('about')

        if not username or not email or not theme or not about:
            flash("Все поля обязательны!", "error")
            return render_template('create.html')

        user = Profile.query.filter_by(username=username).first()
        if user:
            
            new_request = Reqests(username=username, email=email, theme=theme, about=about)
            try:
                db.session.add(new_request)
                db.session.commit()

                flash("Заявка успешно отправлена!", "success")
                return redirect(url_for('index'))
            except Exception as e:
                db.session.rollback()
                flash("Ошибка: возможно, такой пользователь или email уже существует.", "error")
                return render_template('create.html')

    return render_template('create.html')


@app.route('/login/', methods=['GET', 'POST'])
def login():
    if 'user_id' in session:
        user_id = session['user_id']
        user = Profile.query.get(user_id) 
        
        if user:
            if user.admin == 'True': 
                return redirect(url_for('adminpannel'))
            else:
                return redirect(url_for('profile'))
        else:
            session.clear() 
    
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        if not username or not password:
            flash("Все поля обязательны!", "error")
            return render_template('login.html')

        user = Profile.query.filter_by(username=username).first()
        
        if user:
            if password == user.password:
                session['user_id'] = user.id
                session['username'] = user.username
                
                if user.admin == 'True':
                    return redirect(url_for('adminpannel'))
                else:
                    return redirect(url_for('profile'))
            else:
                flash('Неправильный пароль', "error")
        else:
            flash('Такого пользователя не найдено', "error")

    return render_template('login.html')




@app.route('/buy/')
def buy():
    return render_template('buy.html')


@app.route('/proekt/')
def proekt():
    return render_template('proekt.html')

@app.route('/viewreports', methods=['GET', 'POST'])
def viewreports():
    user_id=session.get('user_id')
    if user_id:
        user = Profile.query.filter_by(id=user_id).first()
        if user.admin == 'True':
            report=Report.query.all()
            if request.method == 'POST':
                fromm = request.form.get('from')
                to = request.form.get('to_user')
                inmessage = request.form.get('reply_text')
                time = (now.strftime("%d.%m.%Y %H:%M"))

                if not inmessage:
                    flash("Все поля обязательны!", "error")
                    return render_template('viewreports.html')
        
                message = Message(fromm=fromm, to = to, inmessage = inmessage, time = time)

                try:
                    db.session.add(message)
                    db.session.commit()

                    flash("Ответ успешно отправлен!", "success")
                    return redirect(url_for('viewreports'))
            
                except Exception as e:
                    db.session.rollback()
                    flash("Ошибка", "error")
                    return render_template('viewreports.html')
            
            return render_template('viewreports.html', report=report)
        else:
            return redirect(url_for('index'))
    else:
        return redirect(url_for('login'))

@app.route('/report', methods=["GET", "POST"])
def report():
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        theme = request.form.get('theme')
        about = request.form.get('about')

        if not username or not email or not theme or not about:
            flash("Все поля обязательны!", "error")
            return render_template('report.html')
        
        user = Profile.query.filter_by(username=username).first()
        if user:

            new_report = Report(username=username, email=email, theme=theme, about=about)
            try:
                db.session.add(new_report)
                db.session.commit()

                flash("Заявка успешно отправлена!", "success")
                return redirect(url_for('index'))
            except Exception as e:
                print('не успех')
                db.session.rollback()
                flash("Ошибка: возможно, такой пользователь или email уже существует.", "error")
                return render_template('report.html')

    return render_template('report.html')


@app.route('/addproduct', methods=["GET", "POST"])
def addproduct():
    if request.method == 'POST':
        name = request.form.get('name')
        description = request.form.get('description')
        price_str = request.form.get('price')
        image = request.form.get('image')

        if not name or not description or not price_str or not image:
            flash("Все поля обязательны!", "error")
            return render_template('addproduct.html')

        new_product = Product(name=name, description=description, price=price_str, image=image)
        db.session.add(new_product)
        db.session.commit()
        flash("Товар добавлен!", "success")
        return redirect(url_for('money'))

    return render_template('addproduct.html')


with app.app_context():
    db.create_all()

if __name__ == '__main__':
    app.run(debug=True)