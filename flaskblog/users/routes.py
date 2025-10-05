from flask import Blueprint, render_template, url_for, flash, redirect, request
from flaskblog import db, bcrypt
from flaskblog.models import User, Post
from flaskblog.users.forms import (RegistrationForm, LoginForm, UpdateAccountForm, RequestResetForm, ResetPasswordForm)
from flaskblog.users.utils import save_picture, send_reset_email
from flask_login import login_user, current_user, logout_user, login_required


users = Blueprint('users', __name__)


@users.route("/register", methods=['GET', 'POST'])
def register():
    # 如果用户已经登录，就不允许再访问注册页面，直接重定向到主页
    if current_user.is_authenticated:
        return redirect(url_for('main.home'))

    form = RegistrationForm()

    # //////////
    # 表单验证
    if form.validate_on_submit():

        # 密码哈希处理
        hashed_password = bcrypt.generate_password_hash(form.password.data).decode('utf-8')
        # 创建用户对象
        user = User(username=form.username.data, email=form.email.data, password=hashed_password)
        db.session.add(user)
        db.session.commit()

        # 这里使用 flash message，第二个参数是类别 （bootstrap 会用到，跟 class 作用一样）
        flash(f'您的账户已成功创建！现在您可以进行登录了', 'success')
        # 重定向到登录页面，这里 url_for 的参数是指定路由的函数名
        return redirect(url_for('users.login'))

    return render_template('register.html', title='Register', form=form)


@users.route("/login", methods=['GET', 'POST'])
def login():
    # 如果用户已经登录，就不允许再访问注册页面，直接重定向到主页
    if current_user.is_authenticated:
        return redirect(url_for('main.home'))
    
    form = LoginForm()

    # //////////
    # 表单验证
    if form.validate_on_submit():
        # 检查数据库，看看用户名和密码是否正确
        user = User.query.filter_by(email=form.email.data).first()
        if user and bcrypt.check_password_hash(user.password, form.password.data):
            login_user(user, remember=form.remember.data)
            next_page = request.args.get('next')
            # flash('您已成功登录！', 'success')
            return redirect(next_page) if next_page else redirect(url_for('main.home'))
        else:
            flash('登录失败，请检查邮箱和密码是否正确', 'danger')

    return render_template('login.html', title='Login', form=form)


@users.route("/logout")
def logout():
    # 这里不需要任何参数，因为用户都能自然的进到这了，就说明用户已经登录了
    logout_user()
    return redirect(url_for('main.home'))


@users.route("/account", methods=['GET', 'POST'])
@login_required
def account():
    form = UpdateAccountForm()

    # //////////
    # 表单验证
    if form.validate_on_submit():
        if form.picture.data:
            # 如果用户上传了头像图片，我们就保存并更新头像
            picture_file = save_picture(form.picture.data)
            current_user.image_file = picture_file
        
        # 我们可以直接通过 current_user 来更新用户信息，因为 current_user 本身就是一个 User 模型实例
        current_user.username = form.username.data
        current_user.email = form.email.data
        db.session.commit()
        flash('账户信息已更新！', 'success')
        return redirect(url_for('users.account'))
    elif request.method == 'GET':
        # 如果是 GET 请求，我们就把当前用户的信息填充到表单中
        form.username.data = current_user.username
        form.email.data = current_user.email

    image_file = url_for('static', filename='profile_pics/' + current_user.image_file)
    return render_template('account.html', title='Account', image_file=image_file, form=form)


@users.route("/user/<string:username>")
def user_posts(username):
    # 设置分页
    page = request.args.get('page', 1, type=int)
    user = User.query.filter_by(username=username).first_or_404()
    posts = Post.query.filter_by(author=user)\
                .order_by(Post.date_posted.desc())\
                .paginate(per_page=2, page=page)

    # 这里用作参数名称的任何变量名，我们都可以在模板中使用
    return render_template('user_posts.html', posts=posts, user=user)


# 这里我们需要两个路由，一个用于请求重置密码，另一个用于实际重置密码
@users.route("/reset_password", methods=['GET', 'POST'])
def reset_request():
    # 如果用户已经登录，就不允许再访问注册页面，直接重定向到主页
    if current_user.is_authenticated:
        return redirect(url_for('main.home'))
    
    form = RequestResetForm()
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data).first()
        # 发送重置邮件
        send_reset_email(user)
        flash('已发送密码重置邮件，请检查您的邮箱。', 'info')
        return redirect(url_for('users.login'))
    
    return render_template('reset_request.html', title='重置密码', form=form)


# 这个路由包含一个动态部分 token，实际重置密码
@users.route("/reset_password/<token>", methods=['GET', 'POST'])
def reset_token(token):
    # 如果用户已经登录，就不允许再访问注册页面，直接重定向到主页
    if current_user.is_authenticated:
        return redirect(url_for('main.home'))

    # 验证令牌是否有效
    user = User.verify_reset_token(token)
    if user is None:
        flash('该令牌无效或已过期，请重新尝试。', 'warning')
        return redirect(url_for('reset_request'))
    
    form = ResetPasswordForm()
    if form.validate_on_submit():
        hashed_password = bcrypt.generate_password_hash(form.password.data).decode('utf-8')
        user.password = hashed_password
        db.session.commit()
        flash('您的密码已经更新！现在您可以进行登录了', 'success')
        return redirect(url_for('users.login'))

    return render_template('reset_token.html', title='重置密码', form=form)