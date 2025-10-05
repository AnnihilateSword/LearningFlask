import os


class Config:
    # 这两个配置项是 SQLAlchemy 所需的，也比较建议配置在环境变量中
    # TODO：SQLALCHEMY_DATABASE_URI = os.environ.get('SQLALCHEMY_DATABASE_URI
    # 用于表单安全性的密钥
    SECRET_KEY = 'c0dc915af1077b7ad84ed7f7f0c1edfe'
    # 配置 SQLite 数据库，使其与应用程序实例文件夹相对应
    SQLALCHEMY_DATABASE_URI = "sqlite:///site.db"

    MAIL_SERVER = 'smtp.qq.com'
    MAIL_PORT = 587
    MAIL_USE_TLS = True
    MAIL_USERNAME = os.environ.get('EMAIL_USER')  # 使用 QQ 不是完整邮箱，例如 743144825
    MAIL_PASSWORD = os.environ.get('EMAIL_PASS')  # 这里填入你的邮箱授权码