from flaskblog import mail
from flask_mail import Message
import os
import secrets
from PIL import Image
from flaskblog.models import User
from flask import url_for, current_app


def save_picture(form_picture):
    # 如果直接使用 form_picture.filename 作为文件名，可能会导致文件名冲突
    # 所以我们需要生成一个随机的文件名

    # 生成随机的十六进制字符串作为图片文件名
    random_hex = secrets.token_hex(8)
    # 获取上传图片的扩展名
    _, f_ext = os.path.splitext(form_picture.filename)
    picture_filename = random_hex + f_ext
    picture_path = os.path.join(current_app.root_path, 'static/profile_pics', picture_filename)

    # 调整图片大小
    output_size = (125, 125)
    i = Image.open(form_picture)
    i.thumbnail(output_size)

    # 保存图片
    i.save(picture_path)
    return picture_filename


# 发送重置邮件
def send_reset_email(user: User):
    token = user.get_reset_token()
    # sender 这里的邮箱地址必须和 current_app.config['MAIL_USERNAME'] 一致
    # 因为大多数邮件服务提供商都要求发件人地址与认证的邮箱地址匹配
    msg = Message('密码重置请求', sender='743144825@qq.com', recipients=[user.email])
    msg.body = f'''要重置您的密码，请点击以下链接（如果您没有发起此请求，请忽略此邮件）:
        {url_for('users.reset_token', token=token, _external=True)}
        '''
    # _external=True 生成一个完整的 URL，而不是相对路径，即绝对路径

    mail.send(msg)