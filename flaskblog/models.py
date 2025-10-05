from flaskblog import db, login_manager
from datetime import datetime
from flask_login import UserMixin
from itsdangerous import TimestampSigner
from flask import current_app

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# 参考文档：
# https://flask-sqlalchemy.readthedocs.io/en/stable/models/#initializing-the-base-class
# https://docs.sqlalchemy.org/en/20/orm/declarative_tables.html
class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(20), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)

    # 我们将对图像文件进行 hash 处理
    image_file = db.Column(db.String(20), nullable=False, default='default.jpg')
    password = db.Column(db.String(60), nullable=False)

    # 一个用户可以有多篇文章，但是一篇文章只能有一个作者
    # posts 属性是一个列表，包含了该用户的所有文章
    # 'Post' 是我们将要创建的另一个模型类
    # 反向引用 backref 允许我们通过 post.author 访问用户
    # lazy=True 意味着 SQLAlchemy 会在需要时加载数据（而不是一次性加载所有数据）
    # 这里 posts 并不是数据库中的一个实际字段，而是 SQLAlchemy 创建的一个关系属性
    posts = db.relationship('Post', backref='author', lazy=True)


    # 生成一个带有时间戳的令牌，用于密码重置
    def get_reset_token(self):
        s = TimestampSigner(current_app.config['SECRET_KEY'])
        return s.sign(str(self.id)).decode('utf-8')
    
    # 验证令牌的有效性，过期时间为 30 分钟
    @staticmethod
    def verify_reset_token(token, expiration=1800):
        s = TimestampSigner(current_app.config['SECRET_KEY'])
        try:
            user_id = s.unsign(token, max_age=expiration).decode('utf-8')
        except Exception:
            return None
        return User.query.get(int(user_id))

    # 当我们打印一个 User 对象时，返回的信息
    def __repr__(self):
        return f"User('{self.username}', '{self.email}', '{self.image_file}')"


class Post(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    date_posted = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    content = db.Column(db.Text, nullable=False)

    # 这个字段是一个外键，链接到 user 表的 id 字段
    # 这表示每篇文章都关联到一个用户
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)

    def __repr__(self):
        return f"Pose('{self.title}', '{self.date_posted}')"