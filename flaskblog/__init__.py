from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_bcrypt import Bcrypt
from flask_login import LoginManager
from flask_mail import Mail
from flaskblog.config import Config


db = SQLAlchemy()
# 用于加密密码
bcrypt = Bcrypt()
login_manager = LoginManager()
# 设置登录视图函数的端点（函数名），这跟 url_for() 函数的参数是一样的
# 当未登录用户尝试访问需要登录的页面时，会被重定向到这个端点
login_manager.login_view = 'users.login'
login_manager.login_message_category = 'info'
# 电子邮件功能
mail = Mail()




def create_app(config_class=Config):
    app = Flask(__name__)
    # 从 Config 类中加载配置项
    app.config.from_object(Config)

    # 初始化扩展
    db.init_app(app)
    bcrypt.init_app(app)
    login_manager.init_app(app)
    mail.init_app(app)

    # 我们在这里导入 routes，因为 routes 也需要导入 app，如果在顶部导入，会造成循环导入问题
    from flaskblog.users.routes import users
    from flaskblog.posts.routes import posts
    from flaskblog.main.routes import main
    from flaskblog.errors.handlers import errors
    # 注册蓝图
    app.register_blueprint(users)
    app.register_blueprint(posts)
    app.register_blueprint(main)
    app.register_blueprint(errors)

    return app