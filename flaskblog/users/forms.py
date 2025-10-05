from flask_wtf import FlaskForm
from flask_wtf.file import FileField, FileAllowed
from wtforms import StringField, PasswordField, SubmitField, BooleanField, ValidationError
from wtforms.validators import DataRequired, Length, Email, EqualTo
from flaskblog.models import User
from flask_login import current_user


class RegistrationForm(FlaskForm):
    # 我们需要确保用户确实输入了用户名内容，并且希望限制用户名的长度在 2~20个字符以内
    username = StringField('用户名', validators=[DataRequired(message='用户名不能为空'), Length(min=2, max=20)])
    email = StringField('邮箱', validators=[DataRequired(message='邮箱不能为空'), Email(message='请输入有效的邮箱地址')])
    password = PasswordField('密码', validators=[DataRequired(message='密码不能为空')])
    # 这里我们需要确认密码的内容跟上面的密码内容是一致的
    confirm_password = PasswordField('确认密码', validators=[DataRequired(message='请再次输入密码'), EqualTo('password', message='两次输入的密码必须一致')])
    # 提交按钮
    submit = SubmitField('注册')

    # ///////////////////
    # 创建自定义验证检查

    # 这个验证函数会在 validate_on_submit() 调用时自动被调用
    def validate_username(self, username):
        finded_user = User.query.filter_by(username=username.data).first()
        if finded_user:
            raise ValidationError('该用户名已被使用，请更换其他用户名。')
        
    def validate_email(self, email):
        finded_email = User.query.filter_by(email=email.data).first()
        if finded_email:
            raise ValidationError('该邮箱已被注册，请更换其他邮箱。')


class LoginForm(FlaskForm):
    email = StringField('邮箱', validators=[DataRequired(message='邮箱不能为空'), Email()])
    password = PasswordField('密码', validators=[DataRequired(message='密码不能为空')])
    # 这里添加一个记住按钮选项，这将允许用户在浏览器关闭后使用 Cookies 保持登录状态一段时间
    remember = BooleanField('记住我')
    submit = SubmitField('登录')


class UpdateAccountForm(FlaskForm):
    # 我们需要确保用户确实输入了用户名内容，并且希望限制用户名的长度在 2~20个字符以内
    username = StringField('用户名', validators=[DataRequired(message='用户名不能为空'), Length(min=2, max=20)])
    email = StringField('邮箱', validators=[DataRequired(message='邮箱不能为空'), Email(message='请输入有效的邮箱地址')])
    picture = FileField('更新头像', validators=[FileAllowed(['jpg', 'png'], message='只能上传 jpg 或 png 格式的图片')])
    # 提交按钮
    submit = SubmitField('更新')

    # ///////////////////
    # 创建自定义验证检查

    # 这个验证函数会在 validate_on_submit() 调用时自动被调用
    def validate_username(self, username):
        # 如果用户名相同我们就不用验证
        if username.data != current_user.username:
            finded_user = User.query.filter_by(username=username.data).first()
            if finded_user:
                raise ValidationError('该用户名已被使用，请更换其他用户名。')
        
    def validate_email(self, email):
        # 如果电子邮件相同我们就不用验证
        if email.data != current_user.email:
            finded_email = User.query.filter_by(email=email.data).first()
            if finded_email:
                raise ValidationError('该邮箱已被注册，请更换其他邮箱。')
            

class RequestResetForm(FlaskForm):
    email = StringField('邮箱', validators=[DataRequired(message='邮箱不能为空'), Email(message='请输入有效的邮箱地址')])
    submit = SubmitField('请求密码重置')

    def validate_email(self, email):
        finded_email = User.query.filter_by(email=email.data).first()
        if finded_email is None:
            raise ValidationError('该邮箱未注册，请检查后重新输入。')
        

class ResetPasswordForm(FlaskForm):
    password = PasswordField('密码', validators=[DataRequired(message='密码不能为空')])
    confirm_password = PasswordField('确认密码', validators=[DataRequired(message='请再次输入密码'), EqualTo('password', message='两次输入的密码必须一致')])
    submit = SubmitField('重置密码')