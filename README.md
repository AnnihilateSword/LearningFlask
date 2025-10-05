# Part 1 - Getting Started

创建虚拟环境

```shell
python -m virtualenv venv -p python3.11.9
```

安装 flask

```shell
pip3 install flask
```

命令行中打开 python 解释器如果没有任何报错，说明我们安装成功

> VSCode 可以用 ctrl+shift+p 使用 `Python: Select Interpreter`

```shell
(venv) D:\Dev\Web\Flask>python
Python 3.11.9 (tags/v3.11.9:de54cf5, Apr  2 2024, 10:12:12) [MSC v.1938 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license" for more information.
Ctrl click to launch VS Code Native REPL
>>> import flask
>>> 
```

创建一个新文件夹

```shell
mkdir Flask_Blog
```

flask 官方文档： https://flask.palletsprojects.com/en/stable/

在 /Flask_Blog 中创建一个文件 flaskblog.py

可以将官方文档中快速开始的示例粘贴过来： https://flask.palletsprojects.com/en/stable/quickstart/

```python
from flask import Flask

app = Flask(__name__)

@app.route("/")
def hello_world():
    return "<p>Hello, World!</p>"
```

运行 flask 项目

```shell
cd Flask_Blog
```

```shell
set FLASK_APP=flaskblog.py
```

![](./2025-10-01-Learning-Flask/1.png)

添加调试模式，这样当我们项目文件更改时，我们不需要停止 flask 项目，网页就可以响应更改

```shell
set FLASK_DEBUG=1
```

另一种启动方式是直接用 python 解释器运行，这样可以不用每次都设置环境变量

```python
from flask import Flask

app = Flask(__name__)

@app.route("/")
def hello_world():
    return "<p>Hello, World!</p>"

if __name__ == "__main__":
    app.run(host='localhost', port=5000, debug=True)
```

```shell
python flaskblog.py
```

运行结果是一样的

```shell
(venv) D:\Dev\Web\Flask\Flask_Blog>python flaskblog.py
 * Serving Flask app 'flaskblog'
 * Debug mode: on
WARNING: This is a development server. Do not use it in a production deployment. Use a production WSGI server instead.
 * Running on http://localhost:5000
Press CTRL+C to quit
 * Restarting with stat
 * Debugger is active!
 * Debugger PIN: 447-042-086
```

我们可以再添加一个 about 页面

```python
from flask import Flask

app = Flask(__name__)


@app.route("/")
def hello():
    return "<h1>Home Page</h1>"


@app.route("/about")
def about():
    return "<h1>About Page</h1>"


if __name__ == "__main__":
    app.run(host='localhost', port=5000, debug=True)

```

我们可以让同一个函数处理多个路由，就像这样

```python
@app.route("/")
@app.route("/home")
def hello():
    return "<h1>Home Page</h1>"
```

![](./2025-10-01-Learning-Flask/2.png)

# Part 2 - Templates

使用模板，首先我们需要在项目根目录下创建一个 templates 目录，复刻之前的两个页面，我们创建 /templates/home.html 和 /templates/about.html

home.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Home</title>
</head>
<body>
    <h1>Home Page</h1>
</body>
</html>
```

about.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>About</title>
</head>
<body>
    <h1>About Page</h1>
</body>
</html>
```

flaskblog.py

```python
from flask import Flask, render_template

app = Flask(__name__)


@app.route("/")
@app.route("/home")
def hello():
    return render_template('home.html')


@app.route("/about")
def about():
    return render_template('about.html')


if __name__ == "__main__":
    app.run(host='localhost', port=5000, debug=True)
```

```shell
python flaskblog.py
```

运行会得到同样的结果

接下来让我们给模板传递一些虚拟数据，比如文章的帖子：

```python
from flask import Flask, render_template

app = Flask(__name__)

# 模拟一些博客文章数据
posts = [
    {
        'author': 'Corey Schafer',
        'title': 'Blog Post 1',
        'content': 'First post content',
        'date_posted': 'April 20, 2025'
    },
    {
        'author': 'Jane Doe',
        'title': 'Blog Post 2',
        'content': 'Second post content',
        'date_posted': 'April 21, 2025'
    }
]


@app.route("/")
@app.route("/home")
def hello():
    # 这里用作参数名称的任何变量名，我们都可以在模板中使用
    return render_template('home.html', posts=posts)


@app.route("/about")
def about():
    return render_template('about.html', title='About')


if __name__ == "__main__":
    app.run(host='localhost', port=5000, debug=True)

```

flask 使用的模板引擎是 Jinjia，它允许我们在模板中编写代码，在 VSCode 中可以获取提示，安装 Better Jinja 插件，然后进行如下操作：

![](./2025-10-01-Learning-Flask/3.png)

home.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    {% if title %}
        <title>Flask Blog - {{ title }}</title>
    {% else %}
        <title>Flask Blog</title>
    {% endif %}
</head>
<body>
    {% for post in posts %}
        <h1>{{ post.title }}</h1>
        <p>By {{ post.author }} on {{ post.date_posted }}</p>
        <p>{{ post.content }}</p>
    {% endfor %}
</body>
</html>
```

about.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    {% if title %}
        <title>Flask Blog - {{ title }}</title>
    {% else %}
        <title>Flask Blog</title>
    {% endif %}
</head>
<body>
    <h1>About Page</h1>
</body>
</html>
```

## 模板继承

可以发现我们的模板文件有很多相似的部分，而这些部分我们可以用继承的方式减少代码重复。

我们将在模板目录中创建一个新模板，并将其命名为 layout.html

layout.html

 ```html
 <!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    {% if title %}
        <title>Flask Blog - {{ title }}</title>
    {% else %}
        <title>Flask Blog</title>
    {% endif %}
</head>
<body>
    {% block content %}{% endblock content %}
</body>
</html>
 ```

home.html

> 像这里，我们指明我们继承 layout.html，并且要插入一些内容到 blcok content 中

```html
{% extends "layout.html" %}
{% block content %}
    {% for post in posts %}
        <h1>{{ post.title }}</h1>
        <p>By {{ post.author }} on {{ post.date_posted }}</p>
        <p>{{ post.content }}</p>
    {% endfor %}
{% endblock content %}
```

about.html

```html
{% extends "layout.html" %}
{% block content %}
    <h1>About Page</h1>
{% endblock content %}
```

flaskblog.py

```python
from flask import Flask, render_template

app = Flask(__name__)

# 模拟一些博客文章数据
posts = [
    {
        'author': 'Corey Schafer',
        'title': 'Blog Post 1',
        'content': 'First post content',
        'date_posted': 'April 20, 2025'
    },
    {
        'author': 'Jane Doe',
        'title': 'Blog Post 2',
        'content': 'Second post content',
        'date_posted': 'April 21, 2025'
    }
]


@app.route("/")
@app.route("/home")
def hello():
    # 这里用作参数名称的任何变量名，我们都可以在模板中使用
    return render_template('home.html', posts=posts)


@app.route("/about")
def about():
    return render_template('about.html', title='About')


if __name__ == "__main__":
    app.run(host='localhost', port=5000, debug=True)

```

运行结果一样

```shell
python flaskblog.py
```

> 如果我们不使用模板继承，那么我们必须对应用程序中的每个模板进行这些更改，这不仅很容易搞砸，而且一旦我们网站上的页面数量增长到一定程度，维护起来就几乎不可能了。


接下来让我们加入 Bootstrap，修改 layout.html 即可，参考文档： https://getbootstrap.com/docs/5.3/getting-started/introduction/

layout.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <!-- Bootstrap CSS -->
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.8/dist/css/bootstrap.min.css" rel="stylesheet" integrity="sha384-sRIl4kxILFvY47J16cr9ZwB07vP4J8+LH7qKQnuqkuIAvNWLzeN8tE5YBujZqJLB" crossorigin="anonymous">

    {% if title %}
        <title>Flask Blog - {{ title }}</title>
    {% else %}
        <title>Flask Blog</title>
    {% endif %}
</head>
<body>
    <div class="container">
        {% block content %}{% endblock content %}
    </div>
    <!-- Bootstrap JS -->
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.8/dist/js/bootstrap.bundle.min.js" integrity="sha384-FKyoEForCGlyvwx9Hj09JcYn3nv7wiPVlz7YYwJrWVcXK/BmnVDxM+D2scQbITxI" crossorigin="anonymous"></script>
    <script src="https://cdn.jsdelivr.net/npm/@popperjs/core@2.11.8/dist/umd/popper.min.js" integrity="sha384-I7E8VVD/ismYTF4hNIPjVp/Zjvgyol6VFvRkX/vR+Vc4jQkC+hVqc2pM8ODewa9r" crossorigin="anonymous"></script>
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.8/dist/js/bootstrap.min.js" integrity="sha384-G/EV+4j2dNv+tEPo3++6LCgdCROaejBqfUeNjuKAiuXbjrxilcCdDz6ZAVfHWe1Y" crossorigin="anonymous"></script>
</body>
</html>
```

![](./2025-10-01-Learning-Flask/Pasted%20image%2020251001185249.png)

我们有了一个基本的布局模板，让我们在网站上添加一个导航栏和一些全局样式，在根目录下新建一个 css 文件 /static/main.css

## 最终代码

main.css

```css
body {
    background: #fafafa;
    color: #333333;
    margin-top: 5rem;
}

h1,
h2,
h3,
h4,
h5,
h6 {
    color: #444444;
}

.bg-steel {
    background-color: #5f788a;
}

.site-header .navbar-nav .nav-link {
    color: #cbd5db;
}

.site-header .navbar-nav .nav-link:hover {
    color: #ffffff;
}

.site-header .navbar-nav .nav-link.active {
    font-weight: 500;
}

.content-section {
    background: #ffffff;
    padding: 10px 20px;
    border: 1px solid #dddddd;
    border-radius: 3px;
    margin-bottom: 20px;
}

.article-title {
    color: #444444;
}

a.article-title:hover {
    color: #428bca;
    text-decoration: none;
}

.article-content {
    white-space: pre-line;
}

.article-img {
    height: 65px;
    width: 65px;
    margin-right: 16px;
}

.article-metadata {
    padding-bottom: 1px;
    margin-bottom: 4px;
    border-bottom: 1px solid #e3e3e3
}

.article-metadata a:hover {
    color: #333;
    text-decoration: none;
}

.article-svg {
    width: 25px;
    height: 25px;
    vertical-align: middle;
}

.account-img {
    height: 125px;
    width: 125px;
    margin-right: 20px;
    margin-bottom: 16px;
}

.account-heading {
    font-size: 2.5rem;
}
```

layout.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <!-- Bootstrap CSS -->
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.8/dist/css/bootstrap.min.css" rel="stylesheet" integrity="sha384-sRIl4kxILFvY47J16cr9ZwB07vP4J8+LH7qKQnuqkuIAvNWLzeN8tE5YBujZqJLB" crossorigin="anonymous">
    <link rel="stylesheet" href="{{ url_for('static', filename='main.css') }}">

    {% if title %}
        <title>Flask Blog - {{ title }}</title>
    {% else %}
        <title>Flask Blog</title>
    {% endif %}
</head>
<body>
<header class="site-header">
      <nav class="navbar navbar-expand-md navbar-dark bg-steel fixed-top">
        <div class="container">
          <a class="navbar-brand mr-4" href="/">Flask Blog</a>
          <button class="navbar-toggler" type="button" data-toggle="collapse" data-target="#navbarToggle" aria-controls="navbarToggle" aria-expanded="false" aria-label="Toggle navigation">
            <span class="navbar-toggler-icon"></span>
          </button>
          <div class="collapse navbar-collapse" id="navbarToggle">
            <div class="navbar-nav mr-auto">
              <a class="nav-item nav-link" href="/">Home</a>
              <a class="nav-item nav-link" href="/about">About</a>
            </div>
            <!-- Navbar Right Side -->
            <div class="navbar-nav">
              <a class="nav-item nav-link" href="/login">Login</a>
              <a class="nav-item nav-link" href="/register">Register</a>
            </div>
          </div>
        </div>
      </nav>
    </header>
    <main role="main" class="container">
      <div class="row">
        <div class="col-md-8">
          {% block content %}{% endblock content %}
        </div>
        <div class="col-md-4">
          <div class="content-section">
            <h3>Our Sidebar</h3>
            <p class='text-muted'>You can put any information here you'd like.
              <ul class="list-group">
                <li class="list-group-item list-group-item-light">Latest Posts</li>
                <li class="list-group-item list-group-item-light">Announcements</li>
                <li class="list-group-item list-group-item-light">Calendars</li>
                <li class="list-group-item list-group-item-light">etc</li>
              </ul>
            </p>
          </div>
        </div>
      </div>
    </main>

    <!-- Bootstrap JS -->
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.8/dist/js/bootstrap.bundle.min.js" integrity="sha384-FKyoEForCGlyvwx9Hj09JcYn3nv7wiPVlz7YYwJrWVcXK/BmnVDxM+D2scQbITxI" crossorigin="anonymous"></script>
    <script src="https://cdn.jsdelivr.net/npm/@popperjs/core@2.11.8/dist/umd/popper.min.js" integrity="sha384-I7E8VVD/ismYTF4hNIPjVp/Zjvgyol6VFvRkX/vR+Vc4jQkC+hVqc2pM8ODewa9r" crossorigin="anonymous"></script>
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.8/dist/js/bootstrap.min.js" integrity="sha384-G/EV+4j2dNv+tEPo3++6LCgdCROaejBqfUeNjuKAiuXbjrxilcCdDz6ZAVfHWe1Y" crossorigin="anonymous"></script>
</body>
</html>
```

home.html

```html
{% extends "layout.html" %}
{% block content %}
    {% for post in posts %}
        <article class="media content-section">
          <div class="media-body">
            <div class="article-metadata">
              <a class="mr-2" href="#">{{ post.author }}</a>
              <small class="text-muted">{{ post.date_posted }}</small>
            </div>
            <h2><a class="article-title" href="#">{{ post.title }}</a></h2>
            <p class="article-content">{{ post.content }}</p>
          </div>
        </article>
    {% endfor %}
{% endblock content %}
```

about.html

```html
{% extends "layout.html" %}
{% block content %}
    <h1>About Page</h1>
{% endblock content %}
```

flaskblog.py

```python
from flask import Flask, render_template

app = Flask(__name__)

# 模拟一些博客文章数据
posts = [
    {
        'author': 'Corey Schafer',
        'title': 'Blog Post 1',
        'content': 'First post content',
        'date_posted': 'April 20, 2025'
    },
    {
        'author': 'Jane Doe',
        'title': 'Blog Post 2',
        'content': 'Second post content',
        'date_posted': 'April 21, 2025'
    }
]


@app.route("/")
@app.route("/home")
def hello():
    # 这里用作参数名称的任何变量名，我们都可以在模板中使用
    return render_template('home.html', posts=posts)


@app.route("/about")
def about():
    return render_template('about.html', title='About')


if __name__ == "__main__":
    app.run(host='localhost', port=5000, debug=True)
```

> 其实这些样式暂时并不是核心，只是为了教学目的，看起来更美观，也可以参考 bootstrap 如何在 flask 项目中使用


# Part 3 - Forms and User Input

接下来看看如何创建表单以及如何验证用户输入，我们将要创建的应用程序将允许用户创建账户、登录、发帖和注销等操作。

马上就会变得复杂起来，我们必须进行不同类型的验证检查，以确保用户输入的信息没有问题，确保密码匹配等等，可能还需要编写一些正则表达式以确保他们输入了有效的电子邮件，但幸运的是，这个过程非常常见，我们不必重新造轮子。市面上已经有扩展程序完成了所有艰苦的工作，最受欢迎的 Flask 表单工具目前是 WT Forms

安装

```shell
pip3 install flask-wtf
```

## 表单管理类

在根目录下创建 forms.py 管理我们的表单：

```python
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, BooleanField
from wtforms.validators import DataRequired, Length, Email, EqualTo


class RegistrationForm(FlaskForm):
    # 我们需要确保用户确实输入了用户名内容，并且希望限制用户名的长度在 2~20个字符以内
    username = StringField('用户名', validators=[DataRequired(), Length(min=2, max=20)])
    email = StringField('邮箱', validators=[DataRequired(), Email()])
    password = PasswordField('密码', validators=[DataRequired()])
    # 这里我们需要确认密码的内容跟上面的密码内容是一致的
    confirm_password = PasswordField('确认密码', validators=[DataRequired(), EqualTo('password')])
    # 提交按钮
    submit = SubmitField('注册')


class LoginForm(FlaskForm):
    email = StringField('邮箱', validators=[DataRequired(), Email()])
    password = PasswordField('密码', validators=[DataRequired()])
    # 这里添加一个记住按钮选项，这将允许用户在浏览器关闭后使用 Cookies 保持登录状态一段时间
    remember = BooleanField('记住我')
    submit = SubmitField('登录')
```

当我们使用这些表单时，我们需要为我们的应用程序设置一个密钥。密钥可以防止修改 Cookie 和 跨站点请求伪造攻击等。这很简单，我们只需要转到应用程序文件顶部，在 app 变量下方，我们可以通过 app.config 设置一个密钥，应用程序的密钥只是一些随机字符，在 python 中获取一组好的随机字符的好方法是打开命令行并启动 python 解释器，做下面的操作获取：

```shell
(venv) D:\Dev\Web\Flask\Flask_Blog>python
Python 3.11.9 (tags/v3.11.9:de54cf5, Apr  2 2024, 10:12:12) [MSC v.1938 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license" for more information.
Ctrl click to launch VS Code Native REPL
>>> import secrets
>>> secrets.token_hex(16) 
'c0dc915af1077b7ad84ed7f7f0c1edfe'
>>>
```

接下来在我们的应用程序中使用我们在这里创建的那些表单，添加 app 密钥配置，添加注册和登录页面路由：

flaskblog.py

```python
from flask import Flask, render_template
from forms import RegistrationForm, LoginForm

app = Flask(__name__)
# 用于表单安全性的密钥
app.config['SECRET_KEY'] = 'c0dc915af1077b7ad84ed7f7f0c1edfe'

# 模拟一些博客文章数据
posts = [
    {
        'author': 'Corey Schafer',
        'title': 'Blog Post 1',
        'content': 'First post content',
        'date_posted': 'April 20, 2025'
    },
    {
        'author': 'Jane Doe',
        'title': 'Blog Post 2',
        'content': 'Second post content',
        'date_posted': 'April 21, 2025'
    }
]


@app.route("/")
@app.route("/home")
def hello():
    # 这里用作参数名称的任何变量名，我们都可以在模板中使用
    return render_template('home.html', posts=posts)


@app.route("/about")
def about():
    return render_template('about.html', title='About')


@app.route("/register")
def register():
    form = RegistrationForm()
    return render_template('register.html', title='Register', form=form)


@app.route("/login")
def login():
    form = LoginForm()
    return render_template('login.html', title='Login', form=form)

if __name__ == "__main__":
    app.run(host='localhost', port=5000, debug=True)

```

## 注册页面模板

register.html

```html
{% extends "layout.html" %}
{% block content %}
    <div class="content-section">
        <form method="POST" action="">
            {{ form.hidden_tag() }}
            <fieldset class="form-group">
                <legend class="border-bottom mb4">立即加入</legend>
                <div class="form-group pt-2">
                    {{ form.username.label(class="form-control-label") }}
                    {{ form.username(class="form-control form-control-lg") }}
                </div>
                <div class="form-group pt-2">
                    {{ form.email.label(class="form-control-label") }}
                    {{ form.email(class="form-control form-control-lg") }}
                </div>
                <div class="form-group pt-2">
                    {{ form.password.label(class="form-control-label") }}
                    {{ form.password(class="form-control form-control-lg") }}
                </div>
                <div class="form-group pt-2">
                    {{ form.confirm_password.label(class="form-control-label") }}
                    {{ form.confirm_password(class="form-control form-control-lg") }}
                </div>
            </fieldset>
            <div class="form-group pt-3">
                {{ form.submit(class="btn btn-outline-info") }}
            </div>
        </form>
    </div>
    <div class="border-top pt-3">
        <small class="text-muted">
            已有帐户？<a href="{{ url_for('login') }}" class="ml-2">登录</a>
        </small>
    </div>
{% endblock content %}
```

> `<form method="POST" action="">` 这里 action 如果为空，当提交表单时会返回当前所在的路由

{{ form.hidden_tag() }} 它添加了一个叫做 CSRF 令牌或跨站点请求伪造令牌的东西，之前我们为 app 设置密钥可以保护我们的表单免受某些攻击，这里的 hidden_tag 就是这种保护的一部分，所以这里必须要添加它，我们不需要担心这里底层细节。

> fieldset: https://developer.mozilla.org/zh-CN/docs/Web/HTML/Reference/Elements/fieldset
> legend: https://developer.mozilla.org/zh-CN/docs/Web/HTML/Reference/Elements/legend

<font color=violet>如果你想链接到某处，使用 url_for() 函数总是一个好主意</font>，这里注意 url_for('login') 的参数是接受函数名称，在这里若要构建指向特定功能的 URL，可使用 url_for() 函数。该函数接受函数名称作为其第一个参数，并可接受任意数量的关键字参数，每个关键字参数对应于 URL 规则中的一个变量部分。未知的变量部分将作为查询参数附加到 URL 中。

> url_for 参考文档： https://flask.palletsprojects.com/en/stable/api/#flask.url_for


可以运行来看看效果：

```shell
python flaskblog.py
```

![](./2025-10-01-Learning-Flask/5.png)

可以看到验证器是生效了，我们尝试填满需要输入的信息，然后注册看看：

![](./2025-10-01-Learning-Flask/6.png)

我们得到这个错误的原因是因为它将一个 post 请求提交回同一个注册路由，其中包含我们的表单书籍，但是我们目前不接受该路由中的 post 请求，要接受 post 请求，我们需要在路由中添加一个允许的 methods 方法列表。

我们只需要修改 flaskblog.py

```python
@app.route("/register", methods=['GET', 'POST'])
def register():
    form = RegistrationForm()
    return render_template('register.html', title='Register', form=form)
```

> 路由默认接受 'GET' 请求

这样再次尝试，不会受到错误提示，但是它只是发布数据并将我们直接引导回注册页面，所以我们不知道表单是否经过正确验证。

接下来在我们点击注册，在路由中呈现注册模板之前，让我们进行检查，检查我们是否有 post 数据，并且该数据对于我们的表单是否有效：

同样只需修改 flaskblog.py，新增导入了 flash, redirect, url_for

```python
from flask import Flask, render_template, flash, redirect, url_for

@app.route("/register", methods=['GET', 'POST'])
def register():
    form = RegistrationForm()

    # //////////
    # 表单验证
    if form.validate_on_submit():
        # 这里使用 flash message，第二个参数是类别 （bootstrap 会用到，跟 class 作用一样）
        flash(f'用户 {form.username.data} 创建成功!', 'success')
        # 重定向到首页，这里 url_for 的参数是指定路由的函数名
        return redirect(url_for('home'))

    return render_template('register.html', title='Register', form=form)
```

最后我们还没更新我们的模板来实际显示 flash 消息，所以我们将把它放在我们的 layout.html 模板中，以便所有页面都可以使用它

找到 {% block content %}{% endblock content %} 在上方添加修改成如下代码：

```html
<div class="col-md-8">
  <!-- 参考文档：https://flask.palletsprojects.com/en/stable/api/#flask.get_flashed_messages -->
  {% with messages = get_flashed_messages(with_categories=true) %}
	{% if messages %}
	  {% for category, message in messages %}
		<div class="alert alert-{{ category }} alert-dismissible fade show" role="alert">
		  {{ message }}
		</div>
	  {% endfor %}
	{% endif %}
  {% endwith %}
  {% block content %}{% endblock content %}
</div>
```

这里运行直接报错，说不支持 wtforms 的 Email() 验证器了，并给出了替代方案

![](./2025-10-01-Learning-Flask/7.png)

> 解决方法是安装 email_validator 然后重新运行即可

```python
pip3 install email_validator
```

然后注意这里首页的路由改成 home

```python
@app.route("/")
@app.route("/home")
def home():
    # 这里用作参数名称的任何变量名，我们都可以在模板中使用
    return render_template('home.html', posts=posts)
```

![](./2025-10-01-Learning-Flask/8.gif)

不过现在我们并没有实际为该用户创建账户，我们需要一个数据库，下一部分我们会介绍这个内容。现在我们知道我们表单的内容被验证正确，并给了我们一些反馈。现在让我们在用户输入错误内容时给予一些错误反馈。

例如两次输入不一样的密码，并没有给出错误反馈，用户可能不清楚哪里不对。

对于我们这里的每个字段，如果该字段无效，每个字段实际上都会有一个错误列表，因此我们可以用 if else 流程语句控制并在错误时打印出这些错误。

> 修改部分为添加 `<!-- 表单字段错误检查 -->` 注释的部分

register.html

 ```html
 {% extends "layout.html" %}
{% block content %}
    <div class="content-section">
        <form method="POST" action="">
            {{ form.hidden_tag() }}
            <fieldset class="form-group">
                <legend class="border-bottom mb4">立即加入</legend>
                <div class="form-group pt-2">
                    {{ form.username.label(class="form-control-label") }}

                    <!-- 表单字段错误检查 -->
                    {% if form.username.errors %}
                        {{ form.username(class="form-control form-control-lg is-invalid") }}
                        <div class="invalid-feedback">
                            {% for error in form.username.errors %}
                                <span>{{ error }}</span>
                            {% endfor %}
                        </div>
                    {% else %}
                        {{ form.username(class="form-control form-control-lg") }}
                    {% endif %}
                </div>
                <div class="form-group pt-2">
                    {{ form.email.label(class="form-control-label") }}

                    <!-- 表单字段错误检查 -->
                    {% if form.email.errors %}
                        {{ form.email(class="form-control form-control-lg is-invalid") }}
                        <div class="invalid-feedback">
                            {% for error in form.email.errors %}
                                <span>{{ error }}</span>
                            {% endfor %}
                        </div>
                    {% else %}
                        {{ form.email(class="form-control form-control-lg") }}
                    {% endif %}
                </div>
                <div class="form-group pt-2">
                    {{ form.password.label(class="form-control-label") }}

                    <!-- 表单字段错误检查 -->
                    {% if form.password.errors %}
                        {{ form.password(class="form-control form-control-lg is-invalid") }}
                        <div class="invalid-feedback">
                            {% for error in form.password.errors %}
                                <span>{{ error }}</span>
                            {% endfor %}
                        </div>
                    {% else %}
                        {{ form.password(class="form-control form-control-lg") }}
                    {% endif %}
                </div>
                <div class="form-group pt-2">
                    {{ form.confirm_password.label(class="form-control-label") }}

                    <!-- 表单字段错误检查 -->
                    {% if form.confirm_password.errors %}
                        {{ form.confirm_password(class="form-control form-control-lg is-invalid") }}
                        <div class="invalid-feedback">
                            {% for error in form.confirm_password.errors %}
                                <span>{{ error }}</span>
                            {% endfor %}
                        </div>
                    {% else %}
                        {{ form.confirm_password(class="form-control form-control-lg") }}
                    {% endif %}
                </div>
            </fieldset>
            <div class="form-group pt-3">
                {{ form.submit(class="btn btn-outline-info") }}
            </div>
        </form>
    </div>
    <div class="border-top pt-3">
        <small class="text-muted">
            已有帐户？<a href="{{ url_for('login') }}" class="ml-2">登录</a>
        </small>
    </div>
{% endblock content %}
 ```

现在如果用户两次密码输入不一致会提示错误：

![](./2025-10-01-Learning-Flask/9.png)

不过我们看到提示默认是英文的，让我们定制一下内容并修改成中文，只需要修稿 forms.py

```python
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, BooleanField
from wtforms.validators import DataRequired, Length, Email, EqualTo


class RegistrationForm(FlaskForm):
    # 我们需要确保用户确实输入了用户名内容，并且希望限制用户名的长度在 2~20个字符以内
    username = StringField('用户名', validators=[DataRequired(message='用户名不能为空'), Length(min=2, max=20)])
    email = StringField('邮箱', validators=[DataRequired(message='邮箱不能为空'), Email(message='请输入有效的邮箱地址')])
    password = PasswordField('密码', validators=[DataRequired(message='密码不能为空')])
    # 这里我们需要确认密码的内容跟上面的密码内容是一致的
    confirm_password = PasswordField('确认密码', validators=[DataRequired(message='请再次输入密码'), EqualTo('password', message='两次输入的密码必须一致')])
    # 提交按钮
    submit = SubmitField('注册')


class LoginForm(FlaskForm):
    email = StringField('邮箱', validators=[DataRequired(message='邮箱不能为空'), Email()])
    password = PasswordField('密码', validators=[DataRequired(message='密码不能为空')])
    # 这里添加一个记住按钮选项，这将允许用户在浏览器关闭后使用 Cookies 保持登录状态一段时间
    remember = BooleanField('记住我')
    submit = SubmitField('登录')
```

最终效果：

![](./2025-10-01-Learning-Flask/10.png)

![](./2025-10-01-Learning-Flask/11.png)

## 登录页面模板

接下来让我们创建登录页面，这跟注册页面很相似，所以会快很多

login.html

```html
{% extends "layout.html" %}
{% block content %}
    <div class="content-section">
        <form method="POST" action="">
            {{ form.hidden_tag() }}
            <fieldset class="form-group">
                <legend class="border-bottom mb4">登录</legend>
                <div class="form-group pt-2">
                    {{ form.email.label(class="form-control-label") }}

                    <!-- 表单字段错误检查 -->
                    {% if form.email.errors %}
                        {{ form.email(class="form-control form-control-lg is-invalid") }}
                        <div class="invalid-feedback">
                            {% for error in form.email.errors %}
                                <span>{{ error }}</span>
                            {% endfor %}
                        </div>
                    {% else %}
                        {{ form.email(class="form-control form-control-lg") }}
                    {% endif %}
                </div>
                <div class="form-group pt-2">
                    {{ form.password.label(class="form-control-label") }}

                    <!-- 表单字段错误检查 -->
                    {% if form.password.errors %}
                        {{ form.password(class="form-control form-control-lg is-invalid") }}
                        <div class="invalid-feedback">
                            {% for error in form.password.errors %}
                                <span>{{ error }}</span>
                            {% endfor %}
                        </div>
                    {% else %}
                        {{ form.password(class="form-control form-control-lg") }}
                    {% endif %}
                </div>

                <!-- 记住我 -->
                <div class="form-check pt-2">
                    {{ form.remember(class="form-check-input") }}
                    {{ form.remember.label(class="form-check-label") }}
                </div>
            </fieldset>
            <div class="form-group pt-3">
                {{ form.submit(class="btn btn-outline-info") }}
            </div>
            <small class="text-muted ml-2">
                <!-- TODO：忘记密码链接 -->
                <a href="#">忘记密码</a>
            </small>
        </form>
    </div>
    <div class="border-top pt-3">
        <small class="text-muted">
            需要一个账户？<a href="{{ url_for('register') }}" class="ml-2">现在注册</a>
        </small>
    </div>
{% endblock content %}
```

登录时让我们模拟一下表单验证：

flaskblog.py

```python
@app.route("/login", methods=['GET', 'POST'])
def login():
    form = LoginForm()

    # //////////
    # 表单验证
    if form.validate_on_submit():
        # TODO: 这里我们应该验证用户的邮箱和密码
        # 目前用一些硬编码的值来模拟
        if form.email.data == 'admin@blog.com' and form.password.data == 'password':
            flash('你已成功登录!', 'success')
            return redirect(url_for('home'))
        else:
            flash('登录失败，请检查邮箱和密码是否正确', 'danger')

    return render_template('login.html', title='Login', form=form)
```

登录效果：

![](./2025-10-01-Learning-Flask/12.png)

![](./2025-10-01-Learning-Flask/13.png)


最后再让我们修改一下我们的导航栏，将硬编码链接换成用 url_for 指定

之前是这样 layout.html

```html
<header class="site-header">
      <nav class="navbar navbar-expand-md navbar-dark bg-steel fixed-top">
        <div class="container">
          <a class="navbar-brand mr-4" href="/">Flask Blog</a>
          <button class="navbar-toggler" type="button" data-toggle="collapse" data-target="#navbarToggle" aria-controls="navbarToggle" aria-expanded="false" aria-label="Toggle navigation">
            <span class="navbar-toggler-icon"></span>
          </button>
          <div class="collapse navbar-collapse" id="navbarToggle">
            <div class="navbar-nav mr-auto">
              <a class="nav-item nav-link" href="/">Home</a>
              <a class="nav-item nav-link" href="/about">About</a>
            </div>
            <!-- Navbar Right Side -->
            <div class="navbar-nav">
              <a class="nav-item nav-link" href="/login">Login</a>
              <a class="nav-item nav-link" href="/register">Register</a>
            </div>
          </div>
        </div>
      </nav>
    </header>
```

修改后：

layout.html

```html
<header class="site-header">
      <nav class="navbar navbar-expand-md navbar-dark bg-steel fixed-top">
        <div class="container">
          <a class="navbar-brand mr-4" href="/">Flask Blog</a>
          <button class="navbar-toggler" type="button" data-toggle="collapse" data-target="#navbarToggle" aria-controls="navbarToggle" aria-expanded="false" aria-label="Toggle navigation">
            <span class="navbar-toggler-icon"></span>
          </button>
          <div class="collapse navbar-collapse" id="navbarToggle">
            <div class="navbar-nav mr-auto">
              <a class="nav-item nav-link" href="{{ url_for('home') }}">Home</a>
              <a class="nav-item nav-link" href="{{ url_for('about') }}">About</a>
            </div>
            <!-- Navbar Right Side -->
            <div class="navbar-nav">
              <a class="nav-item nav-link" href="{{ url_for('login') }}">Login</a>
              <a class="nav-item nav-link" href="{{ url_for('register') }}">Register</a>
            </div>
          </div>
        </div>
      </nav>
    </header>
```


# Part 4 - Database with Flask-SQLAlchemy

使用 SQLAlchemy 你可以在不更改 Python 代码的情况下使用不同的数据库

我们将使用 SQLite 数据库进行开发，然后当我们准备好部署此应用程序时，我们将切换到 Postgres 数据库进行生产。

安装 flask-sqlalchemy

```shell
pip3 install flask-sqlalchemy
```

参考文档： https://flask-sqlalchemy.readthedocs.io/en/stable/

导入 SQLAlchemy

flaskblog.py

```python
from flask_sqlalchemy import SQLAlchemy
```

要使用数据库，我们需要选择一个我们希望这个数据库所在的位置，这里我们选择使用 SQLite 因为它最容易启动和运行。

```python
# 配置 SQLite 数据库，使其与应用程序实例文件夹相对应
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///site.db"

db = SQLAlchemy(app)
```

> 这里后面的 /site.db 可以随意命名，这将是数据库文件存放的位置和名称，这里是在我们应用程序同一目录下的文件 `site.db`

SQLAlchemy 的优点是我们可以将数据库结构表示为类，这些类称为模型，以这种方式构建数据库结构实际上非常直观。

每个类在数据库中都将是自己的表，这将是我们数据库的结构。

![](./2025-10-01-Learning-Flask/14.png)

 Table Configuration with Declarative 参考文档： https://docs.sqlalchemy.org/en/20/orm/declarative_tables.html

```python
from flask import Flask, render_template, flash, redirect, url_for
from forms import RegistrationForm, LoginForm
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)
# 用于表单安全性的密钥
app.config['SECRET_KEY'] = 'c0dc915af1077b7ad84ed7f7f0c1edfe'
# 配置 SQLite 数据库，使其与应用程序实例文件夹相对应
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///site.db"

db = SQLAlchemy(app)

# 参考文档：
# https://flask-sqlalchemy.readthedocs.io/en/stable/models/#initializing-the-base-class
# https://docs.sqlalchemy.org/en/20/orm/declarative_tables.html
class User(db.Model):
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
```

> 这里导入了 from datetime import datetime 模块
> 
> 而且注意：这里 posts 并不是数据库中的一个实际字段，而是 SQLAlchemy 创建的一个关系属性

这里可能令人困惑，因为当我们定义 User 和 Post 的关系时，我们在 User 模型中使用大写的 P，但是在 Post 模型中，我们使用小写的 u 作为用户 ID，这是因为在 User 模型中我们引用的是实际的 Post 类，而在外键中我们实际上引用的是表名和表列（table name 和 table column），所以它是小写的。

OK，现在我们有了这些代表数据库结构的数据库模型，我们现在可以使用它们来创建数据库。

这里会在项目的 "Instance" 文件夹中创建 site.db 文件，因为版本变化，多了一个 instance 文件夹

```shell
venv) D:\Dev\Web\Flask\Flask_Blog>python
Python 3.11.9 (tags/v3.11.9:de54cf5, Apr  2 2024, 10:12:12) [MSC v.1938 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license" for more information.
Ctrl click to launch VS Code Native REPL
>>> from flaskblog import db, app
>>> with app.app_context():
...     db.create_all()
... 
>>> 
```

如果你使用 VSCode 可以安装 SQLite Viewer 插件预览 site.db 文件：

![](./2025-10-01-Learning-Flask/15.png)

## 添加用户

现在它是空的，我们可以先用命令行添加 用户 和 帖子：

```shell
(venv) D:\Dev\Web\Flask\Flask_Blog>python
Python 3.11.9 (tags/v3.11.9:de54cf5, Apr  2 2024, 10:12:12) [MSC v.1938 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license" for more information.
Ctrl click to launch VS Code Native REPL
>>> from flaskblog import db, app, User, Post
>>> with app.app_context():
...   user_1 = User(username='Corey', email='C@demo.com', password='password')
...   db.session.add(user_1) 
...   user_2 = User(username='JohnDoe', email='jd@demo.com', password='password')
...   db.session.add(user_2) 
...   db.session.commit()
... 
>>> 
```

> 只有当我们执行 db.session.commit() 时，数据库才会真正的更新

这个例子中我们在数据库中设置的是纯文本密码，但是当我们通过应用程序执行此操作时，我们将对这些密码进行哈希处理，我们也没有为这个用户指定 ID 和 图像文件，ID 是我们的主键，它将自动为这个用户分配一个唯一的 ID，并且我们的图像文件有一个默认值 default.jpg

![](./2025-10-01-Learning-Flask/16.png)

我们也可以用命令行查询：

```shell
This typically means that you attempted to use functionality that needed
the current application. To solve this, set up an application context
with app.app_context(). See the documentation for more information.
>>> with app.app_context():
...   User.query.all()       
... 
[User('Corey', 'C@demo.com', 'default.jpg'), User('JohnDoe', 'jd@demo.com', 'default.jpg')]
>>> with app.app_context():
...   User.query.first()
... 
User('Corey', 'C@demo.com', 'default.jpg')
>>> with app.app_context():
...   User.query.filter_by(username='JohnDoe') 
... 
<flask_sqlalchemy.query.Query object at 0x000001879CEB1E10>
>>> with app.app_context():
...   User.query.filter_by(username='JohnDoe').all()
... 
[User('JohnDoe', 'jd@demo.com', 'default.jpg')]
>>>
```

通过主键获取模型中的数据：

参考文档： https://docs.sqlalchemy.org/en/20/orm/session_basics.html#get-by-primary-key

> <font color=violet>Get by Primary Key</font>
> my_user = session.get(User, 5)

```shell
>>> with app.app_context():
...   db.session.get(User, 2) 
... 
User('JohnDoe', 'jd@demo.com', 'default.jpg')
```


## 创建帖子

接下来，让我们为用户创建一些帖子：

```shell
(venv) D:\Dev\Web\Flask\Flask_Blog>python
Python 3.11.9 (tags/v3.11.9:de54cf5, Apr  2 2024, 10:12:12) [MSC v.1938 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license" for more information.
Ctrl click to launch VS Code Native REPL
>>> from flaskblog import db, app, User, Post 
>>> with app.app_context():
...   user = db.session.get(User, 2) 
...   user.id
...   post_1 = Post(title='Blog 1', content='First Post Content!', user_id=user.id)
...   post_2 = Post(title='Blog 2', content='Second Post Content!', user_id=user.id)
...   db.session.add(post_1)
...   db.session.add(post_2) 
...   db.session.commit()   
... 
2
>>>
```

添加结果：

![](./2025-10-01-Learning-Flask/17.png)

可以在命令行中查看

```shell
>>> with app.app_context():                                                          
...   user = db.session.get(User, 2) 
...   user.posts                    
... 
User('JohnDoe', 'jd@demo.com', 'default.jpg')
[Pose('Blog 1', '2025-10-02 07:17:06.817157'), Pose('Blog 2', '2025-10-02 07:17:06.817157')]
>>>
```

可以遍历循环

```shell
>>> with app.app_context():          
...   user = db.session.get(User, 2)
...   for post in user.posts:
...     print(post.title) 
... 
Blog 1
Blog 2
>>>
```


回想我们的 User 模型，我们不仅允许我们的用户访问该用户的帖子（Post），而且还将 author 反向引用添加到每个 Post 中，这不是我们 Post 模型中的实际列，但它允许我们使用它来访问创建 Post 的用户。如下：

```shell
>>> with app.app_context():
...   post = Post.query.first()
...   post
...   post.user_id
...   post.author
... 
Pose('Blog 1', '2025-10-02 07:17:06.817157')
2
User('JohnDoe', 'jd@demo.com', 'default.jpg')
>>>
```

可以看到我们获取到了这篇帖子的作者 User，这是 SQLalchemy 的一个非常好的功能。


最后让我们删除数据库的数据，以便得到一个干净的数据库，在后面我们将从头开始使用一个干净的数据库。

```shell
>>> with app.app_context():     
...   db.drop_all()
... 
>>> with app.app_context():
...   db.create_all()
... 
```

执行 db.drop_all() 将删除我们所有的数据库的表和行，然后我们可以使用 db.create_all() 再次创建它

## 目前所有代码

我们可以到处我们目前所有依赖的包：

```shell
pip3 freeze > requirements.txt
```

flaskblog.py

```python
from flask import Flask, render_template, flash, redirect, url_for
from forms import RegistrationForm, LoginForm
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)
# 用于表单安全性的密钥
app.config['SECRET_KEY'] = 'c0dc915af1077b7ad84ed7f7f0c1edfe'
# 配置 SQLite 数据库，使其与应用程序实例文件夹相对应
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///site.db"

db = SQLAlchemy(app)

# 参考文档：
# https://flask-sqlalchemy.readthedocs.io/en/stable/models/#initializing-the-base-class
# https://docs.sqlalchemy.org/en/20/orm/declarative_tables.html
class User(db.Model):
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


# 模拟一些博客文章数据
posts = [
    {
        'author': 'Corey Schafer',
        'title': 'Blog Post 1',
        'content': 'First post content',
        'date_posted': 'April 20, 2025'
    },
    {
        'author': 'Jane Doe',
        'title': 'Blog Post 2',
        'content': 'Second post content',
        'date_posted': 'April 21, 2025'
    }
]


@app.route("/")
@app.route("/home")
def home():
    # 这里用作参数名称的任何变量名，我们都可以在模板中使用
    return render_template('home.html', posts=posts)


@app.route("/about")
def about():
    return render_template('about.html', title='About')


@app.route("/register", methods=['GET', 'POST'])
def register():
    form = RegistrationForm()

    # //////////
    # 表单验证
    if form.validate_on_submit():
        # 这里使用 flash message，第二个参数是类别 （bootstrap 会用到，跟 class 作用一样）
        flash(f'用户 {form.username.data} 创建成功!', 'success')
        # 重定向到首页，这里 url_for 的参数是指定路由的函数名
        return redirect(url_for('home'))

    return render_template('register.html', title='Register', form=form)


@app.route("/login", methods=['GET', 'POST'])
def login():
    form = LoginForm()

    # //////////
    # 表单验证
    if form.validate_on_submit():
        # TODO: 这里我们应该验证用户的邮箱和密码
        # 目前用一些硬编码的值来模拟
        if form.email.data == 'admin@blog.com' and form.password.data == 'password':
            flash('你已成功登录!', 'success')
            return redirect(url_for('home'))
        else:
            flash('登录失败，请检查邮箱和密码是否正确', 'danger')

    return render_template('login.html', title='Login', form=form)


if __name__ == "__main__":
    app.run(host='localhost', port=5000, debug=True)

```

forms.py

```python
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, BooleanField
from wtforms.validators import DataRequired, Length, Email, EqualTo


class RegistrationForm(FlaskForm):
    # 我们需要确保用户确实输入了用户名内容，并且希望限制用户名的长度在 2~20个字符以内
    username = StringField('用户名', validators=[DataRequired(message='用户名不能为空'), Length(min=2, max=20)])
    email = StringField('邮箱', validators=[DataRequired(message='邮箱不能为空'), Email(message='请输入有效的邮箱地址')])
    password = PasswordField('密码', validators=[DataRequired(message='密码不能为空')])
    # 这里我们需要确认密码的内容跟上面的密码内容是一致的
    confirm_password = PasswordField('确认密码', validators=[DataRequired(message='请再次输入密码'), EqualTo('password', message='两次输入的密码必须一致')])
    # 提交按钮
    submit = SubmitField('注册')


class LoginForm(FlaskForm):
    email = StringField('邮箱', validators=[DataRequired(message='邮箱不能为空'), Email()])
    password = PasswordField('密码', validators=[DataRequired(message='密码不能为空')])
    # 这里添加一个记住按钮选项，这将允许用户在浏览器关闭后使用 Cookies 保持登录状态一段时间
    remember = BooleanField('记住我')
    submit = SubmitField('登录')

```

/static/main.css

```css
body {
    background: #fafafa;
    color: #333333;
    margin-top: 5rem;
}

h1,
h2,
h3,
h4,
h5,
h6 {
    color: #444444;
}

.bg-steel {
    background-color: #5f788a;
}

.site-header .navbar-nav .nav-link {
    color: #cbd5db;
}

.site-header .navbar-nav .nav-link:hover {
    color: #ffffff;
}

.site-header .navbar-nav .nav-link.active {
    font-weight: 500;
}

.content-section {
    background: #ffffff;
    padding: 10px 20px;
    border: 1px solid #dddddd;
    border-radius: 3px;
    margin-bottom: 20px;
}

.article-title {
    color: #444444;
}

a.article-title:hover {
    color: #428bca;
    text-decoration: none;
}

.article-content {
    white-space: pre-line;
}

.article-img {
    height: 65px;
    width: 65px;
    margin-right: 16px;
}

.article-metadata {
    padding-bottom: 1px;
    margin-bottom: 4px;
    border-bottom: 1px solid #e3e3e3
}

.article-metadata a:hover {
    color: #333;
    text-decoration: none;
}

.article-svg {
    width: 25px;
    height: 25px;
    vertical-align: middle;
}

.account-img {
    height: 125px;
    width: 125px;
    margin-right: 20px;
    margin-bottom: 16px;
}

.account-heading {
    font-size: 2.5rem;
}
```

/templates/layout.html

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <!-- Bootstrap CSS -->
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.8/dist/css/bootstrap.min.css" rel="stylesheet" integrity="sha384-sRIl4kxILFvY47J16cr9ZwB07vP4J8+LH7qKQnuqkuIAvNWLzeN8tE5YBujZqJLB" crossorigin="anonymous">
    <link rel="stylesheet" href="{{ url_for('static', filename='main.css') }}">

    {% if title %}
        <title>Flask Blog - {{ title }}</title>
    {% else %}
        <title>Flask Blog</title>
    {% endif %}
</head>
<body>
    <header class="site-header">
      <nav class="navbar navbar-expand-md navbar-dark bg-steel fixed-top">
        <div class="container">
          <a class="navbar-brand mr-4" href="/">Flask Blog</a>
          <button class="navbar-toggler" type="button" data-toggle="collapse" data-target="#navbarToggle" aria-controls="navbarToggle" aria-expanded="false" aria-label="Toggle navigation">
            <span class="navbar-toggler-icon"></span>
          </button>
          <div class="collapse navbar-collapse" id="navbarToggle">
            <div class="navbar-nav mr-auto">
              <a class="nav-item nav-link" href="{{ url_for('home') }}">Home</a>
              <a class="nav-item nav-link" href="{{ url_for('about') }}">About</a>
            </div>
            <!-- Navbar Right Side -->
            <div class="navbar-nav">
              <a class="nav-item nav-link" href="{{ url_for('login') }}">Login</a>
              <a class="nav-item nav-link" href="{{ url_for('register') }}">Register</a>
            </div>
          </div>
        </div>
      </nav>
    </header>
    <main role="main" class="container">
      <div class="row">
        <div class="col-md-8">
          <!-- 参考文档：https://flask.palletsprojects.com/en/stable/api/#flask.get_flashed_messages -->
          {% with messages = get_flashed_messages(with_categories=true) %}
            {% if messages %}
              {% for category, message in messages %}
                <div class="alert alert-{{ category }} alert-dismissible fade show" role="alert">
                  {{ message }}
                </div>
              {% endfor %}
            {% endif %}
          {% endwith %}
          {% block content %}{% endblock content %}
        </div>
        <div class="col-md-4">
          <div class="content-section">
            <h3>Our Sidebar</h3>
            <p class='text-muted'>You can put any information here you'd like.
              <ul class="list-group">
                <li class="list-group-item list-group-item-light">Latest Posts</li>
                <li class="list-group-item list-group-item-light">Announcements</li>
                <li class="list-group-item list-group-item-light">Calendars</li>
                <li class="list-group-item list-group-item-light">etc</li>
              </ul>
            </p>
          </div>
        </div>
      </div>
    </main>

    <!-- Bootstrap JS -->
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.8/dist/js/bootstrap.bundle.min.js" integrity="sha384-FKyoEForCGlyvwx9Hj09JcYn3nv7wiPVlz7YYwJrWVcXK/BmnVDxM+D2scQbITxI" crossorigin="anonymous"></script>
    <script src="https://cdn.jsdelivr.net/npm/@popperjs/core@2.11.8/dist/umd/popper.min.js" integrity="sha384-I7E8VVD/ismYTF4hNIPjVp/Zjvgyol6VFvRkX/vR+Vc4jQkC+hVqc2pM8ODewa9r" crossorigin="anonymous"></script>
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.8/dist/js/bootstrap.min.js" integrity="sha384-G/EV+4j2dNv+tEPo3++6LCgdCROaejBqfUeNjuKAiuXbjrxilcCdDz6ZAVfHWe1Y" crossorigin="anonymous"></script>
</body>
</html>
```

/templates/home.html

```html
{% extends "layout.html" %}
{% block content %}
    {% for post in posts %}
        <article class="media content-section">
          <div class="media-body">
            <div class="article-metadata">
              <a class="mr-2" href="#">{{ post.author }}</a>
              <small class="text-muted">{{ post.date_posted }}</small>
            </div>
            <h2><a class="article-title" href="#">{{ post.title }}</a></h2>
            <p class="article-content">{{ post.content }}</p>
          </div>
        </article>
    {% endfor %}
{% endblock content %}
```

/templates/about.html

```html
{% extends "layout.html" %}
{% block content %}
    <h1>About Page</h1>
{% endblock content %}
```

/templates/register.html

```html
{% extends "layout.html" %}
{% block content %}
    <div class="content-section">
        <form method="POST" action="">
            {{ form.hidden_tag() }}
            <fieldset class="form-group">
                <legend class="border-bottom mb4">立即加入</legend>
                <div class="form-group pt-2">
                    {{ form.username.label(class="form-control-label") }}

                    <!-- 表单字段错误检查 -->
                    {% if form.username.errors %}
                        {{ form.username(class="form-control form-control-lg is-invalid") }}
                        <div class="invalid-feedback">
                            {% for error in form.username.errors %}
                                <span>{{ error }}</span>
                            {% endfor %}
                        </div>
                    {% else %}
                        {{ form.username(class="form-control form-control-lg") }}
                    {% endif %}
                </div>
                <div class="form-group pt-2">
                    {{ form.email.label(class="form-control-label") }}

                    <!-- 表单字段错误检查 -->
                    {% if form.email.errors %}
                        {{ form.email(class="form-control form-control-lg is-invalid") }}
                        <div class="invalid-feedback">
                            {% for error in form.email.errors %}
                                <span>{{ error }}</span>
                            {% endfor %}
                        </div>
                    {% else %}
                        {{ form.email(class="form-control form-control-lg") }}
                    {% endif %}
                </div>
                <div class="form-group pt-2">
                    {{ form.password.label(class="form-control-label") }}

                    <!-- 表单字段错误检查 -->
                    {% if form.password.errors %}
                        {{ form.password(class="form-control form-control-lg is-invalid") }}
                        <div class="invalid-feedback">
                            {% for error in form.password.errors %}
                                <span>{{ error }}</span>
                            {% endfor %}
                        </div>
                    {% else %}
                        {{ form.password(class="form-control form-control-lg") }}
                    {% endif %}
                </div>
                <div class="form-group pt-2">
                    {{ form.confirm_password.label(class="form-control-label") }}

                    <!-- 表单字段错误检查 -->
                    {% if form.confirm_password.errors %}
                        {{ form.confirm_password(class="form-control form-control-lg is-invalid") }}
                        <div class="invalid-feedback">
                            {% for error in form.confirm_password.errors %}
                                <span>{{ error }}</span>
                            {% endfor %}
                        </div>
                    {% else %}
                        {{ form.confirm_password(class="form-control form-control-lg") }}
                    {% endif %}
                </div>
            </fieldset>
            <div class="form-group pt-3">
                {{ form.submit(class="btn btn-outline-info") }}
            </div>
        </form>
    </div>
    <div class="border-top pt-3">
        <small class="text-muted">
            已有帐户？<a href="{{ url_for('login') }}" class="ml-2">登录</a>
        </small>
    </div>
{% endblock content %}
```

/templates/login.html

```html
{% extends "layout.html" %}
{% block content %}
    <div class="content-section">
        <form method="POST" action="">
            {{ form.hidden_tag() }}
            <fieldset class="form-group">
                <legend class="border-bottom mb4">登录</legend>
                <div class="form-group pt-2">
                    {{ form.email.label(class="form-control-label") }}

                    <!-- 表单字段错误检查 -->
                    {% if form.email.errors %}
                        {{ form.email(class="form-control form-control-lg is-invalid") }}
                        <div class="invalid-feedback">
                            {% for error in form.email.errors %}
                                <span>{{ error }}</span>
                            {% endfor %}
                        </div>
                    {% else %}
                        {{ form.email(class="form-control form-control-lg") }}
                    {% endif %}
                </div>
                <div class="form-group pt-2">
                    {{ form.password.label(class="form-control-label") }}

                    <!-- 表单字段错误检查 -->
                    {% if form.password.errors %}
                        {{ form.password(class="form-control form-control-lg is-invalid") }}
                        <div class="invalid-feedback">
                            {% for error in form.password.errors %}
                                <span>{{ error }}</span>
                            {% endfor %}
                        </div>
                    {% else %}
                        {{ form.password(class="form-control form-control-lg") }}
                    {% endif %}
                </div>

                <!-- 记住我 -->
                <div class="form-check pt-2">
                    {{ form.remember(class="form-check-input") }}
                    {{ form.remember.label(class="form-check-label") }}
                </div>
            </fieldset>
            <div class="form-group pt-3">
                {{ form.submit(class="btn btn-outline-info") }}
            </div>
            <small class="text-muted ml-2">
                <!-- TODO：忘记密码链接 -->
                <a href="#">忘记密码</a>
            </small>
        </form>
    </div>
    <div class="border-top pt-3">
        <small class="text-muted">
            需要一个账户？<a href="{{ url_for('register') }}" class="ml-2">现在注册</a>
        </small>
    </div>
{% endblock content %}
```


# Part 5 - Package Structure

> 这部分我们将把应用程序重构为一个包（Package）

在根目录新建一个 models.py 将我们的数据库模型相关代码移过去：

```python
from flaskblog import db
from datetime import datetime

# 参考文档：
# https://flask-sqlalchemy.readthedocs.io/en/stable/models/#initializing-the-base-class
# https://docs.sqlalchemy.org/en/20/orm/declarative_tables.html
class User(db.Model):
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
```

现在 flaskblog.py 的代码是这样

```python
from flask import Flask, render_template, flash, redirect, url_for
from forms import RegistrationForm, LoginForm
from flask_sqlalchemy import SQLAlchemy
from models import User, Post

app = Flask(__name__)
# 用于表单安全性的密钥
app.config['SECRET_KEY'] = 'c0dc915af1077b7ad84ed7f7f0c1edfe'
# 配置 SQLite 数据库，使其与应用程序实例文件夹相对应
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///site.db"

db = SQLAlchemy(app)


# 模拟一些博客文章数据
posts = [
    {
        'author': 'Corey Schafer',
        'title': 'Blog Post 1',
        'content': 'First post content',
        'date_posted': 'April 20, 2025'
    },
    {
        'author': 'Jane Doe',
        'title': 'Blog Post 2',
        'content': 'Second post content',
        'date_posted': 'April 21, 2025'
    }
]


@app.route("/")
@app.route("/home")
def home():
    # 这里用作参数名称的任何变量名，我们都可以在模板中使用
    return render_template('home.html', posts=posts)


@app.route("/about")
def about():
    return render_template('about.html', title='About')


@app.route("/register", methods=['GET', 'POST'])
def register():
    form = RegistrationForm()

    # //////////
    # 表单验证
    if form.validate_on_submit():
        # 这里使用 flash message，第二个参数是类别 （bootstrap 会用到，跟 class 作用一样）
        flash(f'用户 {form.username.data} 创建成功!', 'success')
        # 重定向到首页，这里 url_for 的参数是指定路由的函数名
        return redirect(url_for('home'))

    return render_template('register.html', title='Register', form=form)


@app.route("/login", methods=['GET', 'POST'])
def login():
    form = LoginForm()

    # //////////
    # 表单验证
    if form.validate_on_submit():
        # TODO: 这里我们应该验证用户的邮箱和密码
        # 目前用一些硬编码的值来模拟
        if form.email.data == 'admin@blog.com' and form.password.data == 'password':
            flash('你已成功登录!', 'success')
            return redirect(url_for('home'))
        else:
            flash('登录失败，请检查邮箱和密码是否正确', 'danger')

    return render_template('login.html', title='Login', form=form)


if __name__ == "__main__":
    app.run(host='localhost', port=5000, debug=True)
```

这时运行项目会报循环导入的错误：

```shell
(venv) D:\Dev\Web\Flask\LearningFlask>python flaskblog.py
Traceback (most recent call last):
  File "D:\Dev\Web\Flask\LearningFlask\flaskblog.py", line 4, in <module>
    from models import User, Post
  File "D:\Dev\Web\Flask\LearningFlask\models.py", line 1, in <module>
    from flaskblog import db
  File "D:\Dev\Web\Flask\LearningFlask\flaskblog.py", line 4, in <module>
    from models import User, Post
ImportError: cannot import name 'User' from partially initialized module 'models' (most likely due to a circular import) (D:\Dev\Web\Flask\LearningFlask\models.py)
```

我们重构这个项目为一个包也是为了修复类似这样的各种错误。使用包将使所有这些导入更简单，并允许我们比现在更好地分离事物。

为了告诉 python 一个目录是一个包，只需要创建一个 `__init__.py` 文件在目录根路径下。

## 目前所有代码

删除 Instance 目录（数据库文件），目前的一个目录结构：

![](./2025-10-01-Learning-Flask/18.png)

下面展示修改后的所有 py 文件内容：

run.py

```python
from flaskblog import app

if __name__ == "__main__":
    app.run(host='localhost', port=5000, debug=True)

```

`__init__.py`

```python
from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
# 用于表单安全性的密钥
app.config['SECRET_KEY'] = 'c0dc915af1077b7ad84ed7f7f0c1edfe'
# 配置 SQLite 数据库，使其与应用程序实例文件夹相对应
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///site.db"
db = SQLAlchemy(app)

# 我们在这里导入 routes，因为 routes 也需要导入 app，如果在顶部导入，会造成循环导入问题
from flaskblog import routes

```

routes.py

```python
from flask import render_template, flash, redirect, url_for
from flaskblog import app
from flaskblog.forms import RegistrationForm, LoginForm
from flaskblog.models import User, Post

# 模拟一些博客文章数据
posts = [
    {
        'author': 'Corey Schafer',
        'title': 'Blog Post 1',
        'content': 'First post content',
        'date_posted': 'April 20, 2025'
    },
    {
        'author': 'Jane Doe',
        'title': 'Blog Post 2',
        'content': 'Second post content',
        'date_posted': 'April 21, 2025'
    }
]


@app.route("/")
@app.route("/home")
def home():
    # 这里用作参数名称的任何变量名，我们都可以在模板中使用
    return render_template('home.html', posts=posts)


@app.route("/about")
def about():
    return render_template('about.html', title='About')


@app.route("/register", methods=['GET', 'POST'])
def register():
    form = RegistrationForm()

    # //////////
    # 表单验证
    if form.validate_on_submit():
        # 这里使用 flash message，第二个参数是类别 （bootstrap 会用到，跟 class 作用一样）
        flash(f'用户 {form.username.data} 创建成功!', 'success')
        # 重定向到首页，这里 url_for 的参数是指定路由的函数名
        return redirect(url_for('home'))

    return render_template('register.html', title='Register', form=form)


@app.route("/login", methods=['GET', 'POST'])
def login():
    form = LoginForm()

    # //////////
    # 表单验证
    if form.validate_on_submit():
        # TODO: 这里我们应该验证用户的邮箱和密码
        # 目前用一些硬编码的值来模拟
        if form.email.data == 'admin@blog.com' and form.password.data == 'password':
            flash('你已成功登录!', 'success')
            return redirect(url_for('home'))
        else:
            flash('登录失败，请检查邮箱和密码是否正确', 'danger')

    return render_template('login.html', title='Login', form=form)
```

forms.py

```python
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, BooleanField
from wtforms.validators import DataRequired, Length, Email, EqualTo


class RegistrationForm(FlaskForm):
    # 我们需要确保用户确实输入了用户名内容，并且希望限制用户名的长度在 2~20个字符以内
    username = StringField('用户名', validators=[DataRequired(message='用户名不能为空'), Length(min=2, max=20)])
    email = StringField('邮箱', validators=[DataRequired(message='邮箱不能为空'), Email(message='请输入有效的邮箱地址')])
    password = PasswordField('密码', validators=[DataRequired(message='密码不能为空')])
    # 这里我们需要确认密码的内容跟上面的密码内容是一致的
    confirm_password = PasswordField('确认密码', validators=[DataRequired(message='请再次输入密码'), EqualTo('password', message='两次输入的密码必须一致')])
    # 提交按钮
    submit = SubmitField('注册')


class LoginForm(FlaskForm):
    email = StringField('邮箱', validators=[DataRequired(message='邮箱不能为空'), Email()])
    password = PasswordField('密码', validators=[DataRequired(message='密码不能为空')])
    # 这里添加一个记住按钮选项，这将允许用户在浏览器关闭后使用 Cookies 保持登录状态一段时间
    remember = BooleanField('记住我')
    submit = SubmitField('登录')

```

models.py

```python
from flaskblog import db
from datetime import datetime

# 参考文档：
# https://flask-sqlalchemy.readthedocs.io/en/stable/models/#initializing-the-base-class
# https://docs.sqlalchemy.org/en/20/orm/declarative_tables.html
class User(db.Model):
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
```

运行项目 run.py

```shell
venv) D:\Dev\Web\Flask\LearningFlask>python run.py
 * Serving Flask app 'flaskblog'
 * Debug mode: on
WARNING: This is a development server. Do not use it in a production deployment. Use a production WSGI server instead.
 * Running on http://localhost:5000
Press CTRL+C to quit
 * Restarting with stat
 * Debugger is active!
 * Debugger PIN: 447-042-086
127.0.0.1 - - [02/Oct/2025 16:51:50] "GET / HTTP/1.1" 200 -
127.0.0.1 - - [02/Oct/2025 16:51:50] "GET /static/main.css HTTP/1.1" 200 -

```

## 重新创建数据库文件

现在尝试重新创建数据库

```shell
(venv) D:\Dev\Web\Flask\LearningFlask>python
Python 3.11.9 (tags/v3.11.9:de54cf5, Apr  2 2024, 10:12:12) [MSC v.1938 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license" for more information.
Ctrl click to launch VS Code Native REPL
>>> from flaskblog import db, app
>>> from flaskblog.models import User, Post
>>> with app.app_context():
...   db.create_all()
... 
>>> 
```

![](./2025-10-01-Learning-Flask/19.png)


# Part 6 - User Authentication

> 这部分，我们的应用程序将支持添加真正的用户到数据库，并对用户进行身份验证。

在创建用户之前，我们需要一种方法来哈希加密，在实际网站中，我们不会用纯文本的方式存储在数据库，因为如果有人可以访问你的数据库，那么他们就会拥有所有用户的登录信息，这绝对不是一件好事。下面是其中一种推荐做法：

安装 flask-bcrypt

```shell
pip3 install flask-bcrypt
```

参考文档： https://flask-bcrypt.readthedocs.io/en/1.0.1/index.html

```shell
(venv) D:\Dev\Web\Flask\LearningFlask>python
Python 3.11.9 (tags/v3.11.9:de54cf5, Apr  2 2024, 10:12:12) [MSC v.1938 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license" for more information.
Ctrl click to launch VS Code Native REPL
>>> from flask_bcrypt import Bcrypt
>>> bcrypt = Bcrypt()
>>> bcrypt.generate_password_hash('testing')
b'$2b$12$Diwe6nt0qB2hCP/SvONXveeSSU3CJPJtuLpQmB4BiPGGvF8vem.Yu'
>>> bcrypt.generate_password_hash('testing').decode('utf-8') 
'$2b$12$x2LL3wrj/HWY5004r9n93uOynxSLiP4Lq59ubJ0U.Km4uheDBsDcm'
>>> bcrypt.generate_password_hash('testing').decode('utf-8')
'$2b$12$cvbPXR5s9fZVpSMRGJY5jOm1ZKaDeCmFNj/FJvHMCXJWYBMscRjBi'
>>> 
```

可以看到我们使用 bcrypt.generate_password_hash() 去进行哈希加密，用 .decode('utf-8') 解密成 uef-8 编码，但是每次解密结果都不一样，这也意味着如果有人从你的数据库中窃取了它，那么他们甚至无法使用哈希表来破解这些密码，那么我们要如何验证用户是否输入了正确的密码，如果我们只是对用户输入的密码进行哈希处理，那么它们结果会不相同。

我们需要使用另一种称为检查密码哈希的方法来检查：check_password_hash()

```shell
(venv) D:\Dev\Web\Flask\LearningFlask>python
Python 3.11.9 (tags/v3.11.9:de54cf5, Apr  2 2024, 10:12:12) [MSC v.1938 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license" for more information.
Ctrl click to launch VS Code Native REPL
>>> from flask_bcrypt import Bcrypt
>>> bcrypt = Bcrypt()
>>> bcrypt.generate_password_hash('testing')
b'$2b$12$Diwe6nt0qB2hCP/SvONXveeSSU3CJPJtuLpQmB4BiPGGvF8vem.Yu'
>>> bcrypt.generate_password_hash('testing').decode('utf-8') 
'$2b$12$x2LL3wrj/HWY5004r9n93uOynxSLiP4Lq59ubJ0U.Km4uheDBsDcm'
>>> bcrypt.generate_password_hash('testing').decode('utf-8')
'$2b$12$cvbPXR5s9fZVpSMRGJY5jOm1ZKaDeCmFNj/FJvHMCXJWYBMscRjBi'
>>> bcrypt.generate_password_hash('testing')
b'$2b$12$O.9q2V4iemKXsTWaZSNZt.u.ezLnMv5zbivPlQf8nAZtBQZfczYfC'
>>> pw_hash = bcrypt.generate_password_hash('testing') 
>>> bcrypt.check_password_hash(pw_hash, 'testing') 
True
>>> pw_hash2 = bcrypt.generate_password_hash('testing') 
>>> bcrypt.check_password_hash(pw_hash, 'testing')      
True
>>> bcrypt.check_password_hash(pw_hash2, 'testing') 
True
>>>
```

那么这就是我们进行哈希加密和解密的处理。

修改 `__init__.py` 使用 Bcrypt

```python
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_bcrypt import Bcrypt

app = Flask(__name__)
# 用于表单安全性的密钥
app.config['SECRET_KEY'] = 'c0dc915af1077b7ad84ed7f7f0c1edfe'
# 配置 SQLite 数据库，使其与应用程序实例文件夹相对应
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///site.db"
db = SQLAlchemy(app)
bcrypt = Bcrypt(app)

# 我们在这里导入 routes，因为 routes 也需要导入 app，如果在顶部导入，会造成循环导入问题
from flaskblog import routes
```

我们先来修改下注册路由页面：

routes.py

```python
from flaskblog import app, db, bcrypt
from flaskblog.models import User, Post

@app.route("/register", methods=['GET', 'POST'])
def register():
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
        return redirect(url_for('login'))

    return render_template('register.html', title='Register', form=form)
```

运行项目去注册页面注册一个账号试试：

```shell
python run.py
```

![](./2025-10-01-Learning-Flask/20.png)

可以刷新一下数据库：

![](./2025-10-01-Learning-Flask/Pasted%20image%2020251002173950.png)

也可以用命令行：

```shell
(venv) D:\Dev\Web\Flask\LearningFlask>python
Python 3.11.9 (tags/v3.11.9:de54cf5, Apr  2 2024, 10:12:12) [MSC v.1938 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license" for more information.
Ctrl click to launch VS Code Native REPL
>>> from flaskblog.models import User
>>> from flaskblog import db, app
>>> with app.app_context():
...   db.session.get(User, 1)
... 
User('test', 'test@test.com', 'default.jpg')
>>> with app.app_context():   
...   User.query.first()
... 
User('test', 'test@test.com', 'default.jpg')
>>>
```

不过我们现在的做法实际上有个问题，目前我们的注册表单将针对错误的电子邮件和空白的字段等进行了验证。

但是没有限制用户尝试使用数据库中已经存在的用户名或电子邮件进行注册，现在我们在数据库模型上设置了一个限制，规定这些必须是唯一的，但在我们尝试将新用户添加到数据库之前，这些限制不会被捕获或抛出错误。

让我们看看如果我们尝试 添加了一个当前已经存在的用户或电子邮件会是什么样子。

![](./2025-10-01-Learning-Flask/22.png)

现在你可能认为最好是进入我们的注册路由（routes.py），并在表单验证后添加一些数据库检查，查看用户名或电子邮件是否已经存在于我们的数据库中，这将是一种方法。

但我认为最好的方法是为注册表单添加我们自己的自定义验证，这样当我们实际尝试验证表单时就会进行检查，我们将返回错误消息的视觉反馈，就像之前看到的那样。

让我们修改 forms.py

```python
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, BooleanField, ValidationError
from wtforms.validators import DataRequired, Length, Email, EqualTo
from flaskblog.models import User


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

```

![](./2025-10-01-Learning-Flask/23.png)

## 登录系统

接下来我们将创建一个登录系统，以便已创建账户的用户可以登录和注销。我们将使用另一个扩展 flask-login，它使管理用户会话变得非常容易。

安装

```shell
pip3 install flask-login
```

参考文档： https://flask-login.readthedocs.io/en/latest/

然后我们在 `/flaskblog/__init__.py` 中导入并使用 LoginManager

```python
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_bcrypt import Bcrypt
from flask_login import LoginManager

app = Flask(__name__)
# 用于表单安全性的密钥
app.config['SECRET_KEY'] = 'c0dc915af1077b7ad84ed7f7f0c1edfe'
# 配置 SQLite 数据库，使其与应用程序实例文件夹相对应
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///site.db"
db = SQLAlchemy(app)
bcrypt = Bcrypt(app)
login_manager = LoginManager(app)

# 我们在这里导入 routes，因为 routes 也需要导入 app，如果在顶部导入，会造成循环导入问题
from flaskblog import routes
```

它的工作方式是我们向数据库模型添加一些功能，然后它将在后台为我们处理所有会话。

![](./2025-10-01-Learning-Flask/24.png)

现在我们需要创建一个名为 `user_loader` 的装饰器函数，该函数用于根据存储在此会话中的用户 ID 重新加载用户，我直接从扩展官方文档网站上获得了这个函数。

models.py

```python
from flaskblog import db, login_manager

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))
```

好的，我们已经设置好我们的扩展了，但是还有一件事我们必须做，扩展将期望你的用户模型具有某些属性和方法，它将期望确切的一个被称为已验证，如果它们提供了有效的凭据，它将返回 True，另一个被称为活动（active），另一个被称为匿名（anonymous），最后一个是称为获取 ID 的方法，现在我们可以自己添加所有这些，但这是如此常见，以至于扩展为我们提供了一个简单的类，我们可以从中继承，我们将为我们的模型添加这些必须的属性和方法。

我们将从 flask_login 导入 UserMixin 类，让我们的模型也继承此类（修改 models.py）。我们还需要对扩展进行一些操作，以便它额能够为我们管理会话。（修改 routes.py）

models.py

```python
class User(db.Model, UserMixin):
```

routes.py

```python
from  flask_login import login_user

@app.route("/login", methods=['GET', 'POST'])
def login():
    form = LoginForm()

    # //////////
    # 表单验证
    if form.validate_on_submit():
        # 检查数据库，看看用户名和密码是否正确
        user = User.query.filter_by(email=form.email.data).first()
        if user and bcrypt.check_password_hash(user.password, form.password.data):
            login_user(user, remember=form.remember.data)
            # flash('您已成功登录！', 'success')
            return redirect(url_for('home'))
        else:
            flash('登录失败，请检查邮箱和密码是否正确', 'danger')

    return render_template('login.html', title='Login', form=form)
```

![](./2025-10-01-Learning-Flask/25.png)

运行网站

```shell
python run.py
```

我们先尝试输入错误的密码：

![](./2025-10-01-Learning-Flask/26.png)

使用跟数据库中匹配的密码，成功登录：

![](./2025-10-01-Learning-Flask/27.png)

现在我们就可以登录数据库中存在的用户了。现在我们只需要在这里设置一些其他的东西，我们将完成这一部分，这里有一点奇怪的是，我们已经登录了，但是仍然可以在导航栏中看到我们的登录和注册路由。而且如果用户已经登录，它们试图进入登录或注册页面，我们应该将他们重定向回主页，因为如果它们已经登录，它们不需要在这些页面上。

我们可以使用 flask_login 扩展中的 current_user 变量

参考文档： https://flask-login.readthedocs.io/en/latest/#your-user-class

> `is_authenticated`
> 
> This property should return [`True`](https://docs.python.org/3/library/constants.html#True "(in Python v3.13)") if the user is authenticated, i.e. they have provided valid credentials. (Only authenticated users will fulfill the criteria of [`login_required`](https://flask-login.readthedocs.io/en/latest/#flask_login.login_required "flask_login.login_required").)
> 如果用户已通过身份验证，即已提供有效的凭证，此属性应返回 `True` 。（只有已通过身份验证的用户才能满足 `login_required` 的条件。）

routes.py

```python
from flask_login import login_user, current_user, logout_user, login_required

...


@app.route("/about")
def about():
    return render_template('about.html', title='About')


@app.route("/register", methods=['GET', 'POST'])
def register():
    # 如果用户已经登录，就不允许再访问注册页面，直接重定向到主页
    if current_user.is_authenticated:
        return redirect(url_for('home'))

    form = RegistrationForm()

    ...


@app.route("/login", methods=['GET', 'POST'])
def login():
    # 如果用户已经登录，就不允许再访问注册页面，直接重定向到主页
    if current_user.is_authenticated:
        return redirect(url_for('home'))
    
    form = LoginForm()

    ...
```

现在运行网站，登陆后点击登录或注册路由回重定向到主页。

> 不过，登录后出现注册和登录路由是很奇怪的，大多数网站会在你登录后用注销链接替换这些链接。

所以让我们创建一个注销路由来注销我们的 用户，然后当用户登录时，我们将在导航栏中显示注销路由。

我们需要从 flask_login 中导入 logout_user

routes.py

```python
from flask_login import login_user, current_user, logout_user

@app.route("/logout")
def logout():
    # 这里不需要任何参数，因为用户都能自然的进到这了，就说明用户已经登录了
    logout_user()
    return redirect(url_for('home'))
```

我们还需要修改模板中的 layout.html

修改导航栏 `<!-- Navbar Right Side -->` 部分：

```html
<header class="site-header">
  <nav class="navbar navbar-expand-md navbar-dark bg-steel fixed-top">
	<div class="container">
	  <a class="navbar-brand mr-4" href="/">Flask Blog</a>
	  <button class="navbar-toggler" type="button" data-toggle="collapse" data-target="#navbarToggle" aria-controls="navbarToggle" aria-expanded="false" aria-label="Toggle navigation">
		<span class="navbar-toggler-icon"></span>
	  </button>
	  <div class="collapse navbar-collapse" id="navbarToggle">
		<div class="navbar-nav mr-auto">
		  <a class="nav-item nav-link" href="{{ url_for('home') }}">Home</a>
		  <a class="nav-item nav-link" href="{{ url_for('about') }}">About</a>
		</div>
		<!-- Navbar Right Side -->
		<div class="navbar-nav">
		  {% if current_user.is_authenticated %}
			<a class="nav-item nav-link" href="{{ url_for('logout') }}">Logout</a>
		  {% else %}
			<a class="nav-item nav-link" href="{{ url_for('login') }}">Login</a>
			<a class="nav-item nav-link" href="{{ url_for('register') }}">Register</a>
		  {% endif %}
		</div>
	  </div>
	</div>
  </nav>
</header>
```

## 效果演示

![](./2025-10-01-Learning-Flask/28.gif)

## 通过登录限制部分路由页面的访问

让我们创建一个用户可以在登陆后访问的路由。这里以个人账户为例。

routes.py

```python
@app.route("/account")
def account():
    return render_template('account.html', title='Account')
```

添加一个路由页面 /templates/account.html

```html
{% extends "layout.html" %}
{% block content %}
    <!-- 这里的 current_user.username 是 models.py 中 User 类的属性 -->
    <!-- class User(db.Model, UserMixin):
            id = db.Column(db.Integer, primary_key=True)
            username = db.Column(db.String(20), unique=True, nullable=False)
            email = db.Column(db.String(120), unique=True, nullable=False) -->
    <h1>{{ current_user.username }}</h1>
{% endblock content %}
```

layout.html 修改：

```html
<!-- Navbar Right Side -->
<div class="navbar-nav">
  {% if current_user.is_authenticated %}
	<a class="nav-item nav-link" href="{{ url_for('account') }}">Account</a>
	<a class="nav-item nav-link" href="{{ url_for('logout') }}">Logout</a>
  {% else %}
	<a class="nav-item nav-link" href="{{ url_for('login') }}">Login</a>
	<a class="nav-item nav-link" href="{{ url_for('register') }}">Register</a>
  {% endif %}
</div>
```

![](./2025-10-01-Learning-Flask/29.png)

但是未登录的用户直接访问这个路由，什么也看不见

![](./2025-10-01-Learning-Flask/30.png)

所以我们想要限制用户，这非常容易做到。我们也可以使用 flask_login 扩展中的 login_required

routes.py

```python
from flask_login import login_user, current_user, logout_user, login_required

@app.route("/account")
@login_required
def account():
    return render_template('account.html', title='Account')
```

只需要这样，现在我们的扩展知道我们需要登录才能访问该路由，但是我们还需要告诉扩展我们的登录路由位于什么地方。

> 新增 `login_manager.login_view = 'login'`

`/flaskblog/__init__.py`

```python
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_bcrypt import Bcrypt
from flask_login import LoginManager

app = Flask(__name__)
# 用于表单安全性的密钥
app.config['SECRET_KEY'] = 'c0dc915af1077b7ad84ed7f7f0c1edfe'
# 配置 SQLite 数据库，使其与应用程序实例文件夹相对应
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///site.db"
db = SQLAlchemy(app)
bcrypt = Bcrypt(app)
login_manager = LoginManager(app)
# 设置登录视图函数的端点（函数名），这跟 url_for() 函数的参数是一样的
# 当未登录用户尝试访问需要登录的页面时，会被重定向到这个端点
login_manager.login_view = 'login'

# 我们在这里导入 routes，因为 routes 也需要导入 app，如果在顶部导入，会造成循环导入问题
from flaskblog import routes
```

现在运行网站，当我们用未登录状态访问 account 页面时回有下面的提示，这里我们也要做下处理：

![](./2025-10-01-Learning-Flask/31.png)

`__init__.py`

```python
login_manager = LoginManager(app)
# 设置登录视图函数的端点（函数名），这跟 url_for() 函数的参数是一样的
# 当未登录用户尝试访问需要登录的页面时，会被重定向到这个端点
login_manager.login_view = 'login'
login_manager.login_message_category = 'info'
```

![](./2025-10-01-Learning-Flask/32.png)

> 但是这里注意到，我们的 url 带有参数，它等于我们在重定向之前尝试登录的路由，所以在我们的登录路由中，让我们访问该查询参数，如果它存在，那么我们将在用户登录后将用户定向到那里

修改 routes.py

```python
from flask import render_template, flash, redirect, url_for, request

@app.route("/login", methods=['GET', 'POST'])
def login():
    # 如果用户已经登录，就不允许再访问注册页面，直接重定向到主页
    if current_user.is_authenticated:
        return redirect(url_for('home'))
    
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
            return redirect(next_page) if next_page else redirect(url_for('home'))
        else:
            flash('登录失败，请检查邮箱和密码是否正确', 'danger')

    return render_template('login.html', title='Login', form=form)
```

这样做的效果就是，我们首先未登录，访问  account 路由，回重定向到 login 页面，当我们登录后，如果 next_page 存在，会将我们重定向到 next_page 页面，而这里 next_page 就是 account 页面

最终效果：

![](./2025-10-01-Learning-Flask/33.gif)

什么时候触发这里的 else 呢

> `return redirect(next_page) if next_page else redirect(url_for('home'))`

很容易想到的情况就是在 login 页面登录成功的时候。


# Part 7 - User Account and Profile Picture

这部分我们将完成用户账户页面，用户可以在该页面更新它们的信息，我们还将添加上传个人资料图片的功能。

首先我们先上传一张默认的头像，存放路径是 `/static/profile_pics/default.jpg`

![](./2025-10-01-Learning-Flask/34.jpg)

更新我们的路由 routes.py

```python
@app.route("/account")
@login_required
def account():
    image_file = url_for('static', filename='profile_pics/' + current_user.image_file)
    return render_template('account.html', title='Account', image_file=image_file)
```

然后我们更新账户页面模板（account）

/templates/account.html

```html
{% extends "layout.html" %}
{% block content %}
    <!-- 这里的 current_user.username 是 models.py 中 User 类的属性 -->
    <!-- class User(db.Model, UserMixin):
            id = db.Column(db.Integer, primary_key=True)
            username = db.Column(db.String(20), unique=True, nullable=False)
            email = db.Column(db.String(120), unique=True, nullable=False) -->

    <div class="content-section">
        <div class="media">
            <img class="rounded-circle account-img" src="{{ image_file }}" alt="">
            <div class="media-body">
                <h2 class="account-heading">{{ current_user.username }}</h2>
                <p class="text-secondary">{{ current_user.email }}</p>
            </div>
        </div>
        <!-- FORM HERE -->
    </div>
{% endblock content %}
```

效果如下：

```shell
python run.py
```

![](./2025-10-01-Learning-Flask/35.png)

## 支持更新用户名和电子邮箱地址等个人信息

我们需要添加一个表单来更新用户的信息，这类似于注册表单。

forms.py

```python
from flask_login import current_user

class UpdateAccountForm(FlaskForm):
    # 我们需要确保用户确实输入了用户名内容，并且希望限制用户名的长度在 2~20个字符以内
    username = StringField('用户名', validators=[DataRequired(message='用户名不能为空'), Length(min=2, max=20)])
    email = StringField('邮箱', validators=[DataRequired(message='邮箱不能为空'), Email(message='请输入有效的邮箱地址')])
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
```

routes.py 修改部分：

```python
from flaskblog.forms import RegistrationForm, LoginForm, UpdateAccountForm

@app.route("/account", methods=['GET', 'POST'])
@login_required
def account():
    form = UpdateAccountForm()

    # //////////
    # 表单验证
    if form.validate_on_submit():
        # 我们可以直接通过 current_user 来更新用户信息，因为 current_user 本身就是一个 User 模型实例
        current_user.username = form.username.data
        current_user.email = form.email.data
        db.session.commit()
        flash('账户信息已更新！', 'success')
        return redirect(url_for('account'))
    elif request.method == 'GET':
        # 如果是 GET 请求，我们就把当前用户的信息填充到表单中
        form.username.data = current_user.username
        form.email.data = current_user.email

    image_file = url_for('static', filename='profile_pics/' + current_user.image_file)
    return render_template('account.html', title='Account', image_file=image_file, form=form)
```

> 当你提交表单（比如修改账户信息）时，浏览器会向服务器发送一个 POST 请求。如果你在提交后直接刷新页面，浏览器会警告你 “您确定要重新加载吗？数据将被重新提交”，因为刷新会再次发送同样的 POST 请求，可能导致数据被重复提交。
> 
> 为了解决这个问题，通常会在处理完 POST 请求后，使用 `redirect(url_for(...))` 让浏览器跳转到另一个页面（通常是同一个页面的 GET 请求）。这样用户刷新页面时，只会重新发送 GET 请求，而不会重复提交表单数据。这种做法叫做 “POST-重定向-GET”模式（PRG）。


account.html

```html
{% extends "layout.html" %}
{% block content %}
    <!-- 这里的 current_user.username 是 models.py 中 User 类的属性 -->
    <!-- class User(db.Model, UserMixin):
            id = db.Column(db.Integer, primary_key=True)
            username = db.Column(db.String(20), unique=True, nullable=False)
            email = db.Column(db.String(120), unique=True, nullable=False) -->

    <div class="content-section">
        <div class="media">
            <img class="rounded-circle account-img" src="{{ image_file }}" alt="">
            <div class="media-body">
                <h2 class="account-heading">{{ current_user.username }}</h2>
                <p class="text-secondary">{{ current_user.email }}</p>
            </div>
        </div>
        <form method="POST" action="">
            {{ form.hidden_tag() }}
            <fieldset class="form-group">
                <legend class="border-bottom mb4">账户信息</legend>
                <div class="form-group pt-2">
                    {{ form.username.label(class="form-control-label") }}

                    <!-- 表单字段错误检查 -->
                    {% if form.username.errors %}
                        {{ form.username(class="form-control form-control-lg is-invalid") }}
                        <div class="invalid-feedback">
                            {% for error in form.username.errors %}
                                <span>{{ error }}</span>
                            {% endfor %}
                        </div>
                    {% else %}
                        {{ form.username(class="form-control form-control-lg") }}
                    {% endif %}
                </div>
                <div class="form-group pt-2">
                    {{ form.email.label(class="form-control-label") }}

                    <!-- 表单字段错误检查 -->
                    {% if form.email.errors %}
                        {{ form.email(class="form-control form-control-lg is-invalid") }}
                        <div class="invalid-feedback">
                            {% for error in form.email.errors %}
                                <span>{{ error }}</span>
                            {% endfor %}
                        </div>
                    {% else %}
                        {{ form.email(class="form-control form-control-lg") }}
                    {% endif %}
                </div>
            </fieldset>
            <div class="form-group pt-3">
                {{ form.submit(class="btn btn-outline-info") }}
            </div>
        </form>
    </div>
{% endblock content %}
```

现在让我们运行网站，并且添加第二个用户做一个测试：

```shell
python run.py
```

![](./2025-10-01-Learning-Flask/36.png)

![](./2025-10-01-Learning-Flask/37.png)

OK，现在登上去修改我们的个人账户信息：

![](./2025-10-01-Learning-Flask/38.png)

先修改为数据库中已存在的看看：

![](./2025-10-01-Learning-Flask/39.png)

效果没问题，再修改为没有被占用的看是否能修改成功：

![](./2025-10-01-Learning-Flask/40.png)

![](./2025-10-01-Learning-Flask/41.png)

可以看到数据库也被修改成功！

![](./2025-10-01-Learning-Flask/42.png)

## 修改头像

为了做到这一点，我们需要在表单中添加一个新字段，它是一个 input type of file 类型的

表单修改是添加了如下字段：

`picture = FileField('更新头像', validators=[FileAllowed(['jpg', 'png'], message='只能上传 jpg 或 png 格式的图片')])`

forms.py

```python
from flask_wtf import FlaskForm
from flask_wtf.file import FileField, FileAllowed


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
```

这里要注意的点：

```html
<!-- 设置 enctype 保证上传文件时表单能被正确处理 -->
<form method="POST" action="" enctype="multipart/form-data">
```

account.html 修改部分：

```html
{% extends "layout.html" %}
{% block content %}
    <!-- 这里的 current_user.username 是 models.py 中 User 类的属性 -->
    <!-- class User(db.Model, UserMixin):
            id = db.Column(db.Integer, primary_key=True)
            username = db.Column(db.String(20), unique=True, nullable=False)
            email = db.Column(db.String(120), unique=True, nullable=False) -->

    <div class="content-section">
        <div class="media">
            <img class="rounded-circle account-img" src="{{ image_file }}" alt="">
            <div class="media-body">
                <h2 class="account-heading">{{ current_user.username }}</h2>
                <p class="text-secondary">{{ current_user.email }}</p>
            </div>
        </div>
        <!-- 设置 enctype 保证上传文件时表单能被正确处理 -->
        <form method="POST" action="" enctype="multipart/form-data">
            {{ form.hidden_tag() }}
            <fieldset class="form-group">
                <legend class="border-bottom mb4">账户信息</legend>
                <div class="form-group pt-2">
                    {{ form.username.label(class="form-control-label") }}

                    <!-- 表单字段错误检查 -->
                    {% if form.username.errors %}
                        {{ form.username(class="form-control form-control-lg is-invalid") }}
                        <div class="invalid-feedback">
                            {% for error in form.username.errors %}
                                <span>{{ error }}</span>
                            {% endfor %}
                        </div>
                    {% else %}
                        {{ form.username(class="form-control form-control-lg") }}
                    {% endif %}
                </div>
                <div class="form-group pt-2">
                    {{ form.email.label(class="form-control-label") }}

                    <!-- 表单字段错误检查 -->
                    {% if form.email.errors %}
                        {{ form.email(class="form-control form-control-lg is-invalid") }}
                        <div class="invalid-feedback">
                            {% for error in form.email.errors %}
                                <span>{{ error }}</span>
                            {% endfor %}
                        </div>
                    {% else %}
                        {{ form.email(class="form-control form-control-lg") }}
                    {% endif %}
                </div>
                <div class="form-group pt-2">
                    {{ form.picture.label() }}
                    {{ form.picture(class="form-control-file") }}

                    <!-- 表单字段错误检查 -->
                    {% if form.picture.errors %}
                        {% for error in form.picture.errors %}
                            <span class="text-danger">{{ error }}</span><br>
                        {% endfor %}
                    {% endif %}
                </div>
            </fieldset>
            <div class="form-group pt-3">
                {{ form.submit(class="btn btn-outline-info") }}
            </div>
        </form>
    </div>
{% endblock content %}
```

我们现在还没有保存头像的功能，不过现在可以运行网站测试下文件验证器，例如上传一个文本文件之类的东西

![](./2025-10-01-Learning-Flask/43.png)

![](./2025-10-01-Learning-Flask/44.png)

## 保存用户头像

routes.py 修改部分：

> 新增了 save_picture 函数

```python
import secrets
import os


def save_picture(form_picture):
    # 如果直接使用 form_picture.filename 作为文件名，可能会导致文件名冲突
    # 所以我们需要生成一个随机的文件名

    # 生成随机的十六进制字符串作为图片文件名
    random_hex = secrets.token_hex(8)
    # 获取上传图片的扩展名
    _, f_ext = os.path.splitext(form_picture.filename)
    picture_filename = random_hex + f_ext
    picture_path = os.path.join(app.root_path, 'static/profile_pics', picture_filename)
    # 保存图片
    form_picture.save(picture_path)
    return picture_filename


@app.route("/account", methods=['GET', 'POST'])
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
        return redirect(url_for('account'))
    elif request.method == 'GET':
        # 如果是 GET 请求，我们就把当前用户的信息填充到表单中
        form.username.data = current_user.username
        form.email.data = current_user.email

    image_file = url_for('static', filename='profile_pics/' + current_user.image_file)
    return render_template('account.html', title='Account', image_file=image_file, form=form)
```

测试效果：

![](./2025-10-01-Learning-Flask/45.png)

![](./2025-10-01-Learning-Flask/46.png)

![](./2025-10-01-Learning-Flask/47.png)

## 上传图像时自动调整大小

安装 Pillow

```shell
pip3 install pillow
```

routes.py

```python
from PIL import Image

def save_picture(form_picture):
    # 如果直接使用 form_picture.filename 作为文件名，可能会导致文件名冲突
    # 所以我们需要生成一个随机的文件名

    # 生成随机的十六进制字符串作为图片文件名
    random_hex = secrets.token_hex(8)
    # 获取上传图片的扩展名
    _, f_ext = os.path.splitext(form_picture.filename)
    picture_filename = random_hex + f_ext
    picture_path = os.path.join(app.root_path, 'static/profile_pics', picture_filename)

    # 调整图片大小
    output_size = (125, 125)
    i = Image.open(form_picture)
    i.thumbnail(output_size)
    
    # 保存图片
    i.save(picture_path)
    return picture_filename
```

这样做节省文件系统上的大量空间，并加快我们的网站访问速度。

![](./2025-10-01-Learning-Flask/48.png)


# Part 8 - Create, Update, and Delete Posts

这个部分我们会支持用户添加帖子的功能，这些帖子将显示在主页上。

> 在这之前我们一直在使用虚拟数据

首先，我们打算创建一个页面路由，用户可以在其中创建帖子

在 routes.py 下方添加一个新的路由：

```python
@app.route("/post/new")
@login_required
def new_post():
    return render_template('create_post.html', title='New Post')
```

然后我们还需要一个新的表单

在 forms.py 下面添加新表单类：

> 新增导入了一个新的字段类 TextAreaField

```python
from wtforms import StringField, PasswordField, SubmitField, BooleanField, ValidationError, TextAreaField

class PostForm(FlaskForm):
    title = StringField('标题', validators=[DataRequired(message='标题不能为空')])
    content = TextAreaField('内容', validators=[DataRequired(message='内容不能为空')])
    submit = SubmitField('发布')
```

再次修改 routes.py

> 导入 PostForm

```python
from flaskblog.forms import RegistrationForm, LoginForm, UpdateAccountForm, PostForm

@app.route("/post/new", methods=['GET', 'POST'])
@login_required
def new_post():
    form = PostForm()

    # //////////
    # 表单验证
    if form.validate_on_submit():
        flash('新文章已发布！', 'success')
        return redirect(url_for('home'))

    return render_template('create_post.html', title='New Post', form=form)
```

我们创建一个新的模板 /templates/create_post.html

```html
{% extends "layout.html" %}
{% block content %}
    <div class="content-section">
        <form method="POST" action="">
            {{ form.hidden_tag() }}
            <fieldset class="form-group">
                <legend class="border-bottom mb4">新帖子</legend>
                <div class="form-group pt-2">
                    {{ form.title.label(class="form-control-label") }}

                    <!-- 表单字段错误检查 -->
                    {% if form.title.errors %}
                        {{ form.title(class="form-control form-control-lg is-invalid") }}
                        <div class="invalid-feedback">
                            {% for error in form.title.errors %}
                                <span>{{ error }}</span>
                            {% endfor %}
                        </div>
                    {% else %}
                        {{ form.title(class="form-control form-control-lg") }}
                    {% endif %}
                </div>
                <div class="form-group pt-2">
                    {{ form.content.label(class="form-control-label") }}

                    <!-- 表单字段错误检查 -->
                    {% if form.content.errors %}
                        {{ form.content(class="form-control form-control-lg is-invalid") }}
                        <div class="invalid-feedback">
                            {% for error in form.content.errors %}
                                <span>{{ error }}</span>
                            {% endfor %}
                        </div>
                    {% else %}
                        {{ form.content(class="form-control form-control-lg") }}
                    {% endif %}
                </div>
            </fieldset>
            <div class="form-group pt-3">
                {{ form.submit(class="btn btn-outline-info") }}
            </div>
        </form>
    </div>
{% endblock content %}
```

接下来我们在我们的导航栏中添加指向这个创建帖子页面的链接，仅登录的用户可以看到

只需要修改 layout.html

```html
<!-- Navbar Right Side -->
<div class="navbar-nav">
  {% if current_user.is_authenticated %}
	<a class="nav-item nav-link" href="{{ url_for('new_post') }}">New Post</a>
	<a class="nav-item nav-link" href="{{ url_for('account') }}">Account</a>
	<a class="nav-item nav-link" href="{{ url_for('logout') }}">Logout</a>
  {% else %}
	<a class="nav-item nav-link" href="{{ url_for('login') }}">Login</a>
	<a class="nav-item nav-link" href="{{ url_for('register') }}">Register</a>
  {% endif %}
</div>
```

![](./2025-10-01-Learning-Flask/49.png)

尝试发布一篇帖子

![](./2025-10-01-Learning-Flask/50.png)

![](./2025-10-01-Learning-Flask/51.png)

## 将创建的帖子保存到数据库中并使用

这类似于我们将用户添加到数据库时的操作，但实际上比这还要容易，因为我们不需要对密码进行哈希处理或类似操作。

routes.py 修改：

```python
@app.route("/post/new", methods=['GET', 'POST'])
@login_required
def new_post():
    form = PostForm()

    # //////////
    # 表单验证
    if form.validate_on_submit():
        post = Post(title=form.title.data, content=form.content.data, author=current_user)
        db.session.add(post)
        db.session.commit()
        flash('新文章已发布！', 'success')
        return redirect(url_for('home'))

    return render_template('create_post.html', title='New Post', form=form)
```

![](./2025-10-01-Learning-Flask/52.png)

现在我们要删除我们之前用的虚拟数据，改用真实存储到数据库的数据：

routes.py 中我们的首页这块也需要做修改：

```python
@app.route("/")
@app.route("/home")
def home():
    posts = Post.query.all()

    # 这里用作参数名称的任何变量名，我们都可以在模板中使用
    return render_template('home.html', posts=posts)
```

进入网站，现在初始进入我们的首页就没有帖子了，我们尝试新建一个帖子，并且内容添加多行

![](./2025-10-01-Learning-Flask/53.png)

发布后会自动跳转到首页：

![](./2025-10-01-Learning-Flask/54.png)

可以看到有一些问题，看起来我们正在打印出整个 User 模型对象，而不仅仅是作者的名称，日期看起来像是打印了日期和时间，而不仅仅是日期，让我们来修正这些。并且将用户的个人资料图片与帖子一起显示也很好。

> 在数据库中拥有帖子的确切时间很好，但在首页上我们只会显示日期

原来 home.html 是这样，post.author 存储的是 User 模型对象

```html
<a class="mr-2" href="#">{{ post.author }}</a>
```

让我们修改 /templates/home.html

```html
{% extends "layout.html" %}
{% block content %}
    {% for post in posts %}
        <article class="media content-section">
          <img class="rounded-circle article-img" src="{{ url_for('static', filename='profile_pics/' + post.author.image_file) }}" alt="">
          <div class="media-body">
            <div class="article-metadata">
              <a class="mr-2" href="#">{{ post.author.username }}</a>
              <small class="text-muted">{{ post.date_posted.strftime('%Y-%m-%d') }}</small>
            </div>
            <h2><a class="article-title" href="#">{{ post.title }}</a></h2>
            <p class="article-content">{{ post.content }}</p>
          </div>
        </article>
    {% endfor %}
{% endblock content %}

```

![](./2025-10-01-Learning-Flask/55.png)

OK，现在我们的应用程序有一些很好的功能，对于具有多个用户的基本博客系统而言，我们已经达到了一个很好的程度，它具有所有基本功能，但是我们总是可以添加更多功能。因此让我们继续添加，这样我们就能知道它是如何实现的。

## 添加 Post 路由

让我们创建一个路由，将我们带到单个帖子的特定页面

Flask 让我们能够在实际的路由中添加变量，所以如果我们想要创建一个路由，其中帖子的 ID 实际上是路由的一部分，那么我们可以创建一个看起来像这样的路由：

routes.py

```python
@app.route("/post/<int:post_id>")
def post(post_id):
    post = Post.query.get_or_404(post_id)
    return render_template('post.html', title=post.title, post=post)
```

新增模板页面 /templates/post.html

```html
{% extends "layout.html" %}
{% block content %}
    <article class="media content-section">
        <img class="rounded-circle article-img" src="{{ url_for('static', filename='profile_pics/' + post.author.image_file) }}" alt="">
        <div class="media-body">
        <div class="article-metadata">
            <a class="mr-2" href="#">{{ post.author.username }}</a>
            <small class="text-muted">{{ post.date_posted.strftime('%Y-%m-%d') }}</small>
        </div>
        <h2 class="article-title">{{ post.title }}</h2>
        <p class="article-content">{{ post.content }}</p>
        </div>
    </article>
{% endblock content %}
```

修改 home.html

```html
<h2><a class="article-title" href="{{ url_for('post', post_id=post.id) }}">{{ post.title }}</a></h2>
```

home.html

```html
{% extends "layout.html" %}
{% block content %}
    {% for post in posts %}
        <article class="media content-section">
          <img class="rounded-circle article-img" src="{{ url_for('static', filename='profile_pics/' + post.author.image_file) }}" alt="">
          <div class="media-body">
            <div class="article-metadata">
              <a class="mr-2" href="#">{{ post.author.username }}</a>
              <small class="text-muted">{{ post.date_posted.strftime('%Y-%m-%d') }}</small>
            </div>
            <h2><a class="article-title" href="{{ url_for('post', post_id=post.id) }}">{{ post.title }}</a></h2>
            <p class="article-content">{{ post.content }}</p>
          </div>
        </article>
    {% endfor %}
{% endblock content %}

```

OK，现在我们可以添加帖子并在主页上查看它。

我用两个账户分别创建了不同的帖子，当我用鼠标悬停在标题上时，浏览器左下角显示了如果点击会跳转的链接

![](./2025-10-01-Learning-Flask/56.png)

![](./2025-10-01-Learning-Flask/57.png)

如果我访问一个不存在帖子的 post_id 那么会抛出 404 页面

![](./2025-10-01-Learning-Flask/58.png)

## 更新帖子

让我们创建一个新的路由，该路由显示一个用于更新帖子的表单。

> 导入 abort

```python
from flask import render_template, flash, redirect, url_for, request, abort
```

routes.py 最后添加一个路由：

```python
@app.route("/post/<int:post_id>/update", methods=['GET', 'POST'])
@login_required
def update_post(post_id):
    post = Post.query.get_or_404(post_id)
    if post.author != current_user:
        # 403 是禁止路由的 HTTP 响应，未来会自定义这些页面让他们看起来更美观
        abort(403)
    
    # 如果用户是文章的作者，我们就允许他更新文章
    form = PostForm()
    if form.validate_on_submit():
        post.title = form.title.data
        post.content = form.content.data
        db.session.commit()
        flash('文章已更新！', 'success')
        return redirect(url_for('post', post_id=post.id))
    elif request.method == 'GET':
        form.title.data = post.title
        form.content.data = post.content
    return render_template('create_post.html', title='Update Post', form=form, legend='更新帖子')
```

我们也要修改 new_post 函数，在 render_template 函数最后传入 legend 参数

```python
@app.route("/post/new", methods=['GET', 'POST'])
@login_required
def new_post():
    form = PostForm()

    # //////////
    # 表单验证
    if form.validate_on_submit():
        post = Post(title=form.title.data, content=form.content.data, author=current_user)
        db.session.add(post)
        db.session.commit()
        flash('新文章已发布！', 'success')
        return redirect(url_for('home'))

    return render_template('create_post.html', title='New Post', form=form, legend='新帖子')
```

create_post.html 修改

```html
<legend class="border-bottom mb4">{{ legend }}</legend>
```

如果用户未登录或者不是文章的作者会弹出 403

![](../../Pasted%20image%2020251003230603.png)

尝试更新帖子

![](./2025-10-01-Learning-Flask/60.png)

我们的首页也确实更新了帖子

![](./2025-10-01-Learning-Flask/61.png)

## 删除帖子

让我们将实际的更新（编辑）和删除路由链接添加到我们单个帖子的模板中，对于删除步骤，我想添加一个额外的确认步骤以确保用户确实想要删除他们的帖子。

当我们按下删除按钮时会弹出一个模态窗口：

参考文档： https://getbootstrap.com/docs/5.3/components/modal/#live-demo

修改 post.html

```html
{% extends "layout.html" %}
{% block content %}
    <article class="media content-section">
        <img class="rounded-circle article-img" src="{{ url_for('static', filename='profile_pics/' + post.author.image_file) }}" alt="">
        <div class="media-body">
        <div class="article-metadata">
            <a class="mr-2" href="#">{{ post.author.username }}</a>
            <small class="text-muted">{{ post.date_posted.strftime('%Y-%m-%d') }}</small>
            {% if post.author == current_user %}
                <div>
                    <a class="btn btn-secondary btn-sm mt-1 mb-1" href="{{ url_for('update_post', post_id=post.id) }}">编辑</a>
                    <button type="button" class="btn btn-danger btn-sm m-1" data-bs-toggle="modal" data-bs-target="#deleteModal">删除</button>
                </div>
            {% endif %}
        </div>
        <h2 class="article-title">{{ post.title }}</h2>
        <p class="article-content">{{ post.content }}</p>
        </div>
    </article>

    <!-- Modal -->
    <div class="modal fade" id="deleteModal" tabindex="-1" aria-labelledby="deleteModalLabel" aria-hidden="true">
    <div class="modal-dialog">
        <div class="modal-content">
        <div class="modal-header">
            <h1 class="modal-title fs-5" id="deleteModalLabel">确认要删除帖子？</h1>
            <button type="button" class="btn-close" data-bs-dismiss="modal" aria-label="Close"></button>
        </div>
        <div class="modal-footer">
            <button type="button" class="btn btn-secondary" data-bs-dismiss="modal">Close</button>
            <form action="{{ url_for('delete_post', post_id=post.id) }}" method="post">
                <input type="submit" class="btn btn-danger" value="删除">
            </form>
        </div>
        </div>
    </div>
    </div>
{% endblock content %}
```

> 现在我们可以在单个文章页面点击编辑跳转到更新页面，点击删除会弹出mo

添加一个删除路由

routes.py

```python
@app.route("/post/<int:post_id>/delete", methods=['POST'])
@login_required
def delete_post(post_id):
    post = Post.query.get_or_404(post_id)
    if post.author != current_user:
        # 403 是禁止路由的 HTTP 响应，未来会自定义这些页面让他们看起来更美观
        abort(403)
    
    # 删除帖子并重定向到主页
    db.session.delete(post)
    db.session.commit()
    flash('文章已删除！', 'success')
    return redirect(url_for('home'))
```

尝试删除帖子

![](./2025-10-01-Learning-Flask/62.png)

![](./2025-10-01-Learning-Flask/63.png)


# Part 9 - Pagination（分页）

这部分将添加分页功能（避免一次拉取太多帖子），我们还要支持按新到旧对帖子进行排序，并且支持只显示特定用户的所有帖子。

> 可以先创建 10个帖子用来测试

幸运的是，flask-sqlalchemy 中有一个 paginate 方法使我们的这个操作变得简单。

参考文档： https://sqlalchemy.flask.org.cn/en/3.1.x/pagination/

## 命令行测试

我们可以在命令行中看看我们所有的文章：

```shell
(venv) D:\Dev\Web\Flask\LearningFlask>python 
Python 3.11.9 (tags/v3.11.9:de54cf5, Apr  2 2024, 10:12:12) [MSC v.1938 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license" for more information.
Ctrl click to launch VS Code Native REPL
>>> from flaskblog.models import Post
>>> from flaskblog import app
>>> with app.app_context():
...   posts = Post.query.all()
...   for post in posts:
...     print(post)
... 
Pose('A Second  Post', '2025-10-03 14:48:49.159417')
Pose('第三篇帖子（更新）', '2025-10-03 14:50:28.942744')
Pose('test 1', '2025-10-04 00:26:24.268188')
Pose('test 2', '2025-10-04 00:27:25.578371')
Pose('初见', '2025-10-04 00:28:26.811806')
Pose('test1', '2025-10-04 00:29:34.342310')
Pose('Done list', '2025-10-04 00:30:06.091545')
Pose('一些面经', '2025-10-04 00:30:24.630363')
Pose('TODO', '2025-10-04 00:31:07.275262')
Pose('A Test Post 10', '2025-10-04 00:31:43.709473')
>>>
```

可以看到 paginate 是一个对象，包含如下属性和接口：

```shell
>>> with app.app_context():
...   posts = Post.query.paginate()
...   posts
...   dir(posts) 
... 
<flask_sqlalchemy.pagination.QueryPagination object at 0x000002D8518F4690>
['__class__', '__delattr__', '__dict__', '__dir__', '__doc__', '__eq__', '__format__', '__ge__', '__getattribute__', '__getstate__', '__gt__', '__hash__', '__init__', '__init_subclass__', '__iter__', '__le__', '__lt__', '__module__', '__ne__', '__new__', '__reduce__', '__reduce_ex__', '__repr__', '__setattr__', '__sizeof__', '__str__', '__subclasshook__', '__weakref__', '_prepare_page_args', '_query_args', '_query_count', '_query_items', '_query_offset', 'first', 'has_next', 'has_prev', 'items', 'iter_pages', 'last', 'max_per_page', 'next', 'next_num', 'page', 'pages', 'per_page', 'prev', 'prev_num', 'total']
>>>
```

每页 20 是一个默认值，per_page 和 page 用来查看当前每页有多少实例，以及当前是第几页。

items 属性包含了当前页面所有实例，在这里就是帖子。

```shell
>>> with app.app_context():
...   posts = Post.query.paginate()
...   posts.per_page 
...   posts.page    
...   posts.items           
...   for post in posts.items:
...     print(post)  
... 
20
1
[Pose('A Second  Post', '2025-10-03 14:48:49.159417'), Pose('第三篇帖子（更新）', '2025-10-03 14:50:28.942744'), Pose('test 1', '2025-10-04 00:26:24.268188'), Pose('test 2', '2025-10-04 00:27:25.578371'), Pose('初见', '2025-10-04 00:28:26.811806'), Pose('test1', '2025-10-04 00:29:34.342310'), Pose('Done list', '2025-10-04 00:30:06.091545'), Pose('一些面经', '2025-10-04 00:30:24.630363'), Pose('TODO', '2025-10-04 00:31:07.275262'), Pose('A Test Post 10', '2025-10-04 
00:31:43.709473')]
Pose('A Second  Post', '2025-10-03 14:48:49.159417')
Pose('第三篇帖子（更新）', '2025-10-03 14:50:28.942744')
Pose('test 1', '2025-10-04 00:26:24.268188')
Pose('test 2', '2025-10-04 00:27:25.578371')
Pose('初见', '2025-10-04 00:28:26.811806')
Pose('test1', '2025-10-04 00:29:34.342310')
Pose('Done list', '2025-10-04 00:30:06.091545')
Pose('一些面经', '2025-10-04 00:30:24.630363')
Pose('TODO', '2025-10-04 00:31:07.275262')
Pose('A Test Post 10', '2025-10-04 00:31:43.709473')
>>>
```

要指定页数可以这样做，例如我想获取第二页的数据：

```shell
posts = Post.query.paginate(page=2)
```

我们也可以指定每页的数据实例数量：

```shell
posts = Post.query.paginate(per_page=6)
```

测试：

```shell
>>> with app.app_context():
...   posts = Post.query.paginate(per_page=6, page=1) 
...   posts.items
...   for post in posts.items:
...     print(post)  
... 
[Pose('A Second  Post', '2025-10-03 14:48:49.159417'), Pose('第三篇帖子（更新）', '2025-10-03 14:50:28.942744'), Pose('test 1', '2025-10-04 00:26:24.268188'), Pose('test 2', '2025-10-04 00:27:25.578371'), Pose('初见', '2025-10-04 00:28:26.811806'), Pose('test1', '2025-10-04 00:29:34.342310')]
Pose('A Second  Post', '2025-10-03 14:48:49.159417')
Pose('第三篇帖子（更新）', '2025-10-03 14:50:28.942744')
Pose('test 1', '2025-10-04 00:26:24.268188')
Pose('test 2', '2025-10-04 00:27:25.578371')
Pose('初见', '2025-10-04 00:28:26.811806')
Pose('test1', '2025-10-04 00:29:34.342310')
>>> with app.app_context():
...   posts = Post.query.paginate(per_page=6, page=2) 
...   posts.items
...   for post in posts.items:
...     print(post) 
... 
[Pose('Done list', '2025-10-04 00:30:06.091545'), Pose('一些面经', '2025-10-04 00:30:24.630363'), Pose('TODO', '2025-10-04 00:31:07.275262'), Pose('A Test Post 10', '2025-10-04 00:31:43.709473')]
Pose('Done list', '2025-10-04 00:30:06.091545')
Pose('一些面经', '2025-10-04 00:30:24.630363')
Pose('TODO', '2025-10-04 00:31:07.275262')
Pose('A Test Post 10', '2025-10-04 00:31:43.709473')
>>>
```

posts.total 返回帖子总数量：

```shell
>>> with app.app_context():
...   posts = Post.query.paginate(per_page=6, page=1)
...   posts.total
... 
10
>>>
```

## 在应用程序使用

修改 routes.py

```python
@app.route("/")
@app.route("/home")
def home():
    # 设置分页
    page = request.args.get('page', 1, type=int)
    posts = Post.query.paginate(per_page=5, page=page)

    # 这里用作参数名称的任何变量名，我们都可以在模板中使用
    return render_template('home.html', posts=posts)
```

home.html 修改部分：

```jinja2
{% for post in posts.items %}
```

home.html

```html
{% extends "layout.html" %}
{% block content %}
    {% for post in posts.items %}
        <article class="media content-section">
          <img class="rounded-circle article-img" src="{{ url_for('static', filename='profile_pics/' + post.author.image_file) }}" alt="">
          <div class="media-body">
            <div class="article-metadata">
              <a class="mr-2" href="#">{{ post.author.username }}</a>
              <small class="text-muted">{{ post.date_posted.strftime('%Y-%m-%d') }}</small>
            </div>
            <h2><a class="article-title" href="{{ url_for('post', post_id=post.id) }}">{{ post.title }}</a></h2>
            <p class="article-content">{{ post.content }}</p>
          </div>
        </article>
    {% endfor %}
{% endblock content %}

```

我们可以使用 ? 添加参数访问第二个页面 http://localhost:5000/?page=2

![](./2025-10-01-Learning-Flask/64.png)

但是如果访问不存在的页数，那么会弹出 404 页面

![](./2025-10-01-Learning-Flask/65.png)

## 在模板 HTML 中添加分页

我们可以指定在开始和结束处要查看的页数。

命令行中：

> 这里输出的 None 表示省略号

```shell
(venv) D:\Dev\Web\Flask\LearningFlask>python
Python 3.11.9 (tags/v3.11.9:de54cf5, Apr  2 2024, 10:12:12) [MSC v.1938 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license" for more information.
Ctrl click to launch VS Code Native REPL
>>> from flaskblog.models import Post
>>> from flaskblog import app
>>> with app.app_context():
...   posts = Post.query.paginate(per_page=1, page=1)
...   for page_num in posts.iter_pages():
...     print(page_num) 
... 
1
2
3
4
5
None
9
10
```

修改我们的 home.html

```html
{% extends "layout.html" %}
{% block content %}
    {% for post in posts.items %}
        <article class="media content-section">
          <img class="rounded-circle article-img" src="{{ url_for('static', filename='profile_pics/' + post.author.image_file) }}" alt="">
          <div class="media-body">
            <div class="article-metadata">
              <a class="mr-2" href="#">{{ post.author.username }}</a>
              <small class="text-muted">{{ post.date_posted.strftime('%Y-%m-%d') }}</small>
            </div>
            <h2><a class="article-title" href="{{ url_for('post', post_id=post.id) }}">{{ post.title }}</a></h2>
            <p class="article-content">{{ post.content }}</p>
          </div>
        </article>
    {% endfor %}
    <!-- 分页 -->
    {% for page_num in posts.iter_pages() %}
        {% if page_num %}
          <a class="btn btn-outline-info mb-4" href="{{ url_for('home', page=page_num) }}">{{ page_num }}</a>
        {% else %}
          ...
        {% endif %}
    {% endfor %}
{% endblock content %}
```

![](./2025-10-01-Learning-Flask/66.png)

我们尝试跳转到第十页

![](./2025-10-01-Learning-Flask/67.png)

让我们再添加当前选中页面的样式，以及设置页数显示：

iter_pages 接口文档： https://sqlalchemy.flask.org.cn/en/3.1.x/api/#flask_sqlalchemy.pagination.Pagination.iter_pages

home.html

```html
{% extends "layout.html" %}
{% block content %}
    {% for post in posts.items %}
        <article class="media content-section">
          <img class="rounded-circle article-img" src="{{ url_for('static', filename='profile_pics/' + post.author.image_file) }}" alt="">
          <div class="media-body">
            <div class="article-metadata">
              <a class="mr-2" href="#">{{ post.author.username }}</a>
              <small class="text-muted">{{ post.date_posted.strftime('%Y-%m-%d') }}</small>
            </div>
            <h2><a class="article-title" href="{{ url_for('post', post_id=post.id) }}">{{ post.title }}</a></h2>
            <p class="article-content">{{ post.content }}</p>
          </div>
        </article>
    {% endfor %}
    <!-- 分页 -->
    <!-- https://sqlalchemy.flask.org.cn/en/3.1.x/api/#flask_sqlalchemy.pagination.Pagination.iter_pages -->
    {% for page_num in posts.iter_pages(left_edge=1, left_current=1, right_current=1, right_edge=1) %}
        {% if page_num %}
          {% if posts.page == page_num %}
            <a class="btn btn-info mb-4" href="{{ url_for('home', page=page_num) }}">{{ page_num }}</a>
          {% else %}
            <a class="btn btn-outline-info mb-4" href="{{ url_for('home', page=page_num) }}">{{ page_num }}</a>
          {% endif %}
        {% else %}
          ...
        {% endif %}
    {% endfor %}
{% endblock content %}

```

![](./2025-10-01-Learning-Flask/68.png)

## 帖子排序

可以注意到，顶部的帖子是最早发布的帖子，而较新的帖子显示在最后面

![](./2025-10-01-Learning-Flask/69.png)

一般来说，我们希望较新的帖子在顶部，较旧的帖子在后面。这也很简单，我们只需要在查询中重新排序。

routes.py 修改：

```python
@app.route("/")
@app.route("/home")
def home():
    # 设置分页
    page = request.args.get('page', 1, type=int)
    posts = Post.query.order_by(Post.date_posted.desc()).paginate(per_page=2, page=page)

    # 这里用作参数名称的任何变量名，我们都可以在模板中使用
    return render_template('home.html', posts=posts)
```

![](./2025-10-01-Learning-Flask/70.png)

## 属于用户的帖子页面

我们可以看见，发布帖子的用户的用户名是一个链接，但它实际上并没有指向任何地方。

所以让我们构建一个路由，当点击这些链接时，将路由仅显示来自这些特定用户的帖子。

创建 /templates/user_posts.html

```html
{% extends "layout.html" %}
{% block content %}
    <h1 class="mb-3">{{ user.username }} ( {{ posts.total }} )</h1>
    {% for post in posts.items %}
        <article class="media content-section">
          <img class="rounded-circle article-img" src="{{ url_for('static', filename='profile_pics/' + post.author.image_file) }}" alt="">
          <div class="media-body">
            <div class="article-metadata">
              <a class="mr-2" href="{{ url_for('user_posts', username=post.author.username) }}">{{ post.author.username }}</a>
              <small class="text-muted">{{ post.date_posted.strftime('%Y-%m-%d') }}</small>
            </div>
            <h2><a class="article-title" href="{{ url_for('post', post_id=post.id) }}">{{ post.title }}</a></h2>
            <p class="article-content">{{ post.content }}</p>
          </div>
        </article>
    {% endfor %}
    <!-- 分页 -->
    <!-- https://sqlalchemy.flask.org.cn/en/3.1.x/api/#flask_sqlalchemy.pagination.Pagination.iter_pages -->
    {% for page_num in posts.iter_pages(left_edge=1, left_current=1, right_current=1, right_edge=1) %}
        {% if page_num %}
          {% if posts.page == page_num %}
            <a class="btn btn-info mb-4" href="{{ url_for('user_posts', username=user.username, page=page_num) }}">{{ page_num }}</a>
          {% else %}
            <a class="btn btn-outline-info mb-4" href="{{ url_for('user_posts', username=user.username, page=page_num) }}">{{ page_num }}</a>
          {% endif %}
        {% else %}
          ...
        {% endif %}
    {% endfor %}
{% endblock content %}
```

我们的 home.html 也需要修改：

```html
{% extends "layout.html" %}
{% block content %}
    {% for post in posts.items %}
        <article class="media content-section">
          <img class="rounded-circle article-img" src="{{ url_for('static', filename='profile_pics/' + post.author.image_file) }}" alt="">
          <div class="media-body">
            <div class="article-metadata">
              <a class="mr-2" href="{{ url_for('user_posts', username=post.author.username) }}">{{ post.author.username }}</a>
              <small class="text-muted">{{ post.date_posted.strftime('%Y-%m-%d') }}</small>
            </div>
            <h2><a class="article-title" href="{{ url_for('post', post_id=post.id) }}">{{ post.title }}</a></h2>
            <p class="article-content">{{ post.content }}</p>
          </div>
        </article>
    {% endfor %}
    <!-- 分页 -->
    <!-- https://sqlalchemy.flask.org.cn/en/3.1.x/api/#flask_sqlalchemy.pagination.Pagination.iter_pages -->
    {% for page_num in posts.iter_pages(left_edge=1, left_current=1, right_current=1, right_edge=1) %}
        {% if page_num %}
          {% if posts.page == page_num %}
            <a class="btn btn-info mb-4" href="{{ url_for('home', page=page_num) }}">{{ page_num }}</a>
          {% else %}
            <a class="btn btn-outline-info mb-4" href="{{ url_for('home', page=page_num) }}">{{ page_num }}</a>
          {% endif %}
        {% else %}
          ...
        {% endif %}
    {% endfor %}
{% endblock content %}
```

最终效果：

![](./2025-10-01-Learning-Flask/71.png)

# Part 10 - Email and Password Reset

这部分实现用电子邮件去允许用户重置密码。

首先我们将展示如何生成安全的时间敏感令牌，以确保只有特定用户可以重置密码，然后我们将看到如何发送包含重置密码信息的电子邮件。

## 生成安全的时间敏感令牌

我们可以使用这个令牌来确保只有有权访问用户电子邮件的人才能重置密码。我们会使用 itsdangerous 包。

参考文档： https://itsdangerous.palletsprojects.com/en/stable/

这个包在安装 flask 时就附带安装了。

```shell
(venv) D:\Dev\Web\Flask\LearningFlask>pip3 list
Package           Version
----------------- -------
bcrypt            5.0.0
blinker           1.9.0
click             8.3.0
colorama          0.4.6
dnspython         2.8.0
email-validator   2.3.0
Flask             3.1.2
Flask-Bcrypt      1.0.1
Flask-Login       0.6.3
Flask-SQLAlchemy  3.1.1
Flask-WTF         1.2.2
greenlet          3.2.4
idna              3.10
itsdangerous      2.2.0
Jinja2            3.1.6
MarkupSafe        3.0.3
pillow            11.3.0
pip               25.2
setuptools        80.9.0
SQLAlchemy        2.0.43
typing_extensions 4.15.0
Werkzeug          3.1.3
WTForms           3.2.1
```

Signing With Timestamps 参考文档： https://itsdangerous.palletsprojects.com/en/stable/timed/

```shell
(venv) D:\Dev\Web\Flask\LearningFlask>python
Python 3.11.9 (tags/v3.11.9:de54cf5, Apr  2 2024, 10:12:12) [MSC v.1938 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license" for more information.
Ctrl click to launch VS Code Native REPL
>>> from itsdangerous import TimestampSigner
>>> s = TimestampSigner('secret')
>>> token = s.sign('username').decode('utf-8') 
>>> token 
'username.aOCMeg.BsdqFpZ9c7RGoEdYEeg3DZNzcOA'
>>> s.unsign(token, max_age=5) 
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "D:\Dev\Web\Flask\venv\Lib\site-packages\itsdangerous\timed.py", line 142, in unsign
    raise SignatureExpired(
itsdangerous.exc.SignatureExpired: Signature age 30 > 5 seconds
```

这很好，允许我们处理过期和令牌，而无需将所有这些都放入数据库中并使事情变得必须要的更复杂。

现在让我们打开数据库模型 models.py，让我们向我们的用户模型添加一些方法来为我们创建和验证这些令牌。

```python
from flaskblog import db, login_manager, app
from datetime import datetime
from flask_login import UserMixin
from itsdangerous import TimestampSigner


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
        s = TimestampSigner(app.config['SECRET_KEY'])
        return s.sign(str(self.id)).decode('utf-8')
    
    # 验证令牌的有效性，过期时间为 30 分钟
    @staticmethod
    def verify_reset_token(token, expiration=1800):
        s = TimestampSigner(app.config['SECRET_KEY'])
        try:
            user_id = s.unsign(token, max_age=expiration).decode('utf-8')
        except Exception:
            return None
        return User.query.get(int(user_id))

    # 当我们打印一个 User 对象时，返回的信息
    def __repr__(self):
        return f"User('{self.username}', '{self.email}', '{self.image_file}')"
```

现在让我们实际创建用户重置密码的路由，并了解如何发送带有链接的电子邮件，以便用户使用该链接执行此操作。

首先我们为路由新建两个表单，在 forms.py 底部添加表单：

```python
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
```

## 重置密码

关于重置密码我们要使用一个 flask 扩展，这个扩展叫做 flask-mail

参考文档： https://flask-mail.readthedocs.io/en/latest/

安装

```shell
pip3 install flask-mail
```

在 `__init__.py` 中导入

```python
from flask_mail import Mail
```

现在我们还需要设置一些常量，我们需要一个邮件服务器，一个邮件端口，是否使用 TLS 以及该服务器的用户名和密码。

下面以 QQ 邮箱为例。

 `__init__.py`

```python
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_bcrypt import Bcrypt
from flask_login import LoginManager
from flask_mail import Mail
import os

app = Flask(__name__)
# 用于表单安全性的密钥
app.config['SECRET_KEY'] = 'c0dc915af1077b7ad84ed7f7f0c1edfe'
# 配置 SQLite 数据库，使其与应用程序实例文件夹相对应
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///site.db"
db = SQLAlchemy(app)
bcrypt = Bcrypt(app)
login_manager = LoginManager(app)
# 设置登录视图函数的端点（函数名），这跟 url_for() 函数的参数是一样的
# 当未登录用户尝试访问需要登录的页面时，会被重定向到这个端点
login_manager.login_view = 'login'
login_manager.login_message_category = 'info'

app.config['MAIL_SERVER'] = 'smtp.qq.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = os.environ.get('EMAIL_USER')  # 这里填入你的邮箱地址
app.config['MAIL_PASSWORD'] = os.environ.get('EMAIL_PASS')  # 这里填入你的邮箱授权码
mail = Mail(app)

# 我们在这里导入 routes，因为 routes 也需要导入 app，如果在顶部导入，会造成循环导入问题
from flaskblog import routes
```

> 这个配置的作用是：
> 让 Flask-Mail 在发送邮件时，使用 TLS（传输层安全协议）加密连接到邮件服务器。
> 这样可以保证你和邮件服务器之间的数据传输是加密的，提高安全性，防止邮件内容被窃听或篡改。
> 通常配合 `MAIL_PORT = 587` 一起使用，因为 587 端口是邮件服务器支持 TLS 加密的标准端口。

对于邮箱和密码，我打算放在环境变量中，来隐藏这些敏感信息

QQ 邮箱获取授权码： https://service.mail.qq.com/detail/128/75?expand=14

![](./2025-10-01-Learning-Flask/72.png)

控制台设置环境变量：

```shell
set EMAIL_USER=xxx
set EMAIL_PASS=xxx
```

routes.py

> 导入刚刚创建的两个表单，以及 mail

```python
from flaskblog import app, db, bcrypt, mail
from flaskblog.forms import RegistrationForm, LoginForm, UpdateAccountForm, PostForm, RequestResetForm, ResetPasswordForm
from flask_mail import Message

# 发送重置邮件
def send_reset_email(user: User):
    token = user.get_reset_token()
    # sender 这里的邮箱地址必须和 app.config['MAIL_USERNAME'] 一致
    # 因为大多数邮件服务提供商都要求发件人地址与认证的邮箱地址匹配
    msg = Message('密码重置请求', sender='743144825@qq.com', recipients=[user.email])
    msg.body = f'''要重置您的密码，请点击以下链接（如果您没有发起此请求，请忽略此邮件）:
        {url_for('reset_token', token=token, _external=True)}
        '''
    # _external=True 生成一个完整的 URL，而不是相对路径，即绝对路径

    mail.send(msg)


# 这里我们需要两个路由，一个用于请求重置密码，另一个用于实际重置密码
@app.route("/reset_password", methods=['GET', 'POST'])
def reset_request():
    # 如果用户已经登录，就不允许再访问注册页面，直接重定向到主页
    if current_user.is_authenticated:
        return redirect(url_for('home'))
    
    form = RequestResetForm()
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data).first()
        # 发送重置邮件
        send_reset_email(user)
        flash('已发送密码重置邮件，请检查您的邮箱。', 'info')
        return redirect(url_for('login'))
    
    return render_template('reset_request.html', title='重置密码', form=form)


# 这个路由包含一个动态部分 token，实际重置密码
@app.route("/reset_password/<token>", methods=['GET', 'POST'])
def reset_token(token):
    # 如果用户已经登录，就不允许再访问注册页面，直接重定向到主页
    if current_user.is_authenticated:
        return redirect(url_for('home'))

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
        return redirect(url_for('login'))

    return render_template('reset_token.html', title='重置密码', form=form)
```

新建 /templates/reset_request.html

```html
{% extends "layout.html" %}
{% block content %}
    <div class="content-section">
        <form method="POST" action="">
            {{ form.hidden_tag() }}
            <fieldset class="form-group">
                <legend class="border-bottom mb4">重置密码</legend>
                <div class="form-group pt-2">
                    {{ form.email.label(class="form-control-label") }}

                    <!-- 表单字段错误检查 -->
                    {% if form.email.errors %}
                        {{ form.email(class="form-control form-control-lg is-invalid") }}
                        <div class="invalid-feedback">
                            {% for error in form.email.errors %}
                                <span>{{ error }}</span>
                            {% endfor %}
                        </div>
                    {% else %}
                        {{ form.email(class="form-control form-control-lg") }}
                    {% endif %}
                </div>
            </fieldset>
            <div class="form-group pt-3">
                {{ form.submit(class="btn btn-outline-info") }}
            </div>
        </form>
    </div>
{% endblock content %}
```

新建 /templates/reset_token.html

```html
{% extends "layout.html" %}
{% block content %}
    <div class="content-section">
        <form method="POST" action="">
            {{ form.hidden_tag() }}
            <fieldset class="form-group">
                <legend class="border-bottom mb4">重置密码</legend>
                <div class="form-group pt-2">
                    {{ form.password.label(class="form-control-label") }}

                    <!-- 表单字段错误检查 -->
                    {% if form.password.errors %}
                        {{ form.password(class="form-control form-control-lg is-invalid") }}
                        <div class="invalid-feedback">
                            {% for error in form.password.errors %}
                                <span>{{ error }}</span>
                            {% endfor %}
                        </div>
                    {% else %}
                        {{ form.password(class="form-control form-control-lg") }}
                    {% endif %}
                </div>
                <div class="form-group pt-2">
                    {{ form.confirm_password.label(class="form-control-label") }}

                    <!-- 表单字段错误检查 -->
                    {% if form.confirm_password.errors %}
                        {{ form.confirm_password(class="form-control form-control-lg is-invalid") }}
                        <div class="invalid-feedback">
                            {% for error in form.confirm_password.errors %}
                                <span>{{ error }}</span>
                            {% endfor %}
                        </div>
                    {% else %}
                        {{ form.confirm_password(class="form-control form-control-lg") }}
                    {% endif %}
                </div>
            </fieldset>
            <div class="form-group pt-3">
                {{ form.submit(class="btn btn-outline-info") }}
            </div>
        </form>
    </div>
{% endblock content %}
```

我们的忘记密码也需要指向这个重置密码链接

login.html 修改：

```html
<div class="form-group pt-3">
	{{ form.submit(class="btn btn-outline-info") }}
	<small class="text-muted ml-2">
		<a href="{{ url_for('reset_request') }}">忘记密码</a>
	</small>
</div>
```

## 测试

```shell
python run.py
```

用有效的 QQ 邮箱创建一个账户用来测试：

![](./2025-10-01-Learning-Flask/73.png)

然后登出，在登录页面重置密码：

![](./2025-10-01-Learning-Flask/74.png)

![](./2025-10-01-Learning-Flask/75.png)

这时碰到一个报错 smtplib.SMTPServerDisconnected: Connection unexpectedly closed

![](./2025-10-01-Learning-Flask/76.png)

```python
app.config['MAIL_USERNAME'] = os.environ.get('EMAIL_USER')  # 使用 QQ 不是完整邮箱，例如 743144825
```

修改一下环境变量去掉 @qq.com

再次测试：

![](./2025-10-01-Learning-Flask/77.png)

![](./2025-10-01-Learning-Flask/78.png)

重置密码

![](./2025-10-01-Learning-Flask/79.png)

![](./2025-10-01-Learning-Flask/80.png)


# Part 11 - Blueprints and Configuration

这个部分稍微重构我们的应用程序，学习如何使用 flask 中的 Blueprints（蓝图）。

现在我们还将把配置变量移到它们自己的文件中，并将应用程序的创建移到它自己的函数中。这样做的好处是，我们可以将当前具有大量功能和少量文件的应用程序拆分成多个模块，现在将应用程序的创建移到函数中。可以让我们创建应用程序的不同实例，这在我们希望一个应用程序用于测试，一个应用程序用于生产时非常有用，这被称为应用程序工厂。

首先我们将应用程序分解为蓝图。这将使我们能够将应用程序的不同功能拆分成各自的部分。

新建 3个文件夹并在各自文件夹中创建 `__init__.py` 和 `routes.py` 以及 `forms.py`

/flaskblog/main，/flaskblog/user，/flaskblog/post

这样每个模块都分别处理每个模块的路由和表单。

我们还想创建一个 /flaskblog/users/utils.py 文件用来维护工具相关接口。

OK，现在让我们实际创建一个蓝图。

/users/routes.py

```python
from flask import Blueprint

users = Blueprint('users', __name__)
```

我们不再使用全局 app 创建我们的路由了，而是要专门为这个用户蓝图创建路由，然后稍后将它们注册到我们的应用程序中，要做到这一点我们只需要将 app.route 换成 蓝图实例.route（即 users.route）

/users/routes.py

```python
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
        return redirect(url_for('home'))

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
        return redirect(url_for('login'))

    return render_template('register.html', title='Register', form=form)


@users.route("/login", methods=['GET', 'POST'])
def login():
    # 如果用户已经登录，就不允许再访问注册页面，直接重定向到主页
    if current_user.is_authenticated:
        return redirect(url_for('home'))
    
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
            return redirect(next_page) if next_page else redirect(url_for('home'))
        else:
            flash('登录失败，请检查邮箱和密码是否正确', 'danger')

    return render_template('login.html', title='Login', form=form)


@users.route("/logout")
def logout():
    # 这里不需要任何参数，因为用户都能自然的进到这了，就说明用户已经登录了
    logout_user()
    return redirect(url_for('home'))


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
        return redirect(url_for('account'))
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
        return redirect(url_for('home'))
    
    form = RequestResetForm()
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data).first()
        # 发送重置邮件
        send_reset_email(user)
        flash('已发送密码重置邮件，请检查您的邮箱。', 'info')
        return redirect(url_for('login'))
    
    return render_template('reset_request.html', title='重置密码', form=form)


# 这个路由包含一个动态部分 token，实际重置密码
@users.route("/reset_password/<token>", methods=['GET', 'POST'])
def reset_token(token):
    # 如果用户已经登录，就不允许再访问注册页面，直接重定向到主页
    if current_user.is_authenticated:
        return redirect(url_for('home'))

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
        return redirect(url_for('login'))

    return render_template('reset_token.html', title='重置密码', form=form)
```

/users/forms.py

```python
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
```

/users/utils.py

```python
from flaskblog import mail, app
from flask_mail import Message
import os
import secrets
from PIL import Image
from flaskblog.models import User
from flask import url_for


def save_picture(form_picture):
    # 如果直接使用 form_picture.filename 作为文件名，可能会导致文件名冲突
    # 所以我们需要生成一个随机的文件名

    # 生成随机的十六进制字符串作为图片文件名
    random_hex = secrets.token_hex(8)
    # 获取上传图片的扩展名
    _, f_ext = os.path.splitext(form_picture.filename)
    picture_filename = random_hex + f_ext
    picture_path = os.path.join(app.root_path, 'static/profile_pics', picture_filename)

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
    # sender 这里的邮箱地址必须和 app.config['MAIL_USERNAME'] 一致
    # 因为大多数邮件服务提供商都要求发件人地址与认证的邮箱地址匹配
    msg = Message('密码重置请求', sender='743144825@qq.com', recipients=[user.email])
    msg.body = f'''要重置您的密码，请点击以下链接（如果您没有发起此请求，请忽略此邮件）:
        {url_for('reset_token', token=token, _external=True)}
        '''
    # _external=True 生成一个完整的 URL，而不是相对路径，即绝对路径

    mail.send(msg)
```

/posts/routes.py

```python
from flask import Blueprint, render_template, url_for, flash, redirect, request, abort
from flaskblog import db
from flaskblog.models import Post
from flaskblog.posts.forms import PostForm
from flask_login import current_user, login_required


posts = Blueprint('posts', __name__)


@posts.route("/post/new", methods=['GET', 'POST'])
@login_required
def new_post():
    form = PostForm()

    # //////////
    # 表单验证
    if form.validate_on_submit():
        post = Post(title=form.title.data, content=form.content.data, author=current_user)
        db.session.add(post)
        db.session.commit()
        flash('新文章已发布！', 'success')
        return redirect(url_for('home'))

    return render_template('create_post.html', title='New Post', form=form, legend='新帖子')


@posts.route("/post/<int:post_id>")
def post(post_id):
    post = Post.query.get_or_404(post_id)
    return render_template('post.html', title=post.title, post=post)


@posts.route("/post/<int:post_id>/update", methods=['GET', 'POST'])
@login_required
def update_post(post_id):
    post = Post.query.get_or_404(post_id)
    if post.author != current_user:
        # 403 是禁止路由的 HTTP 响应，未来会自定义这些页面让他们看起来更美观
        abort(403)
    
    # 如果用户是文章的作者，我们就允许他更新文章
    form = PostForm()
    if form.validate_on_submit():
        post.title = form.title.data
        post.content = form.content.data
        db.session.commit()
        flash('文章已更新！', 'success')
        return redirect(url_for('post', post_id=post.id))
    elif request.method == 'GET':
        form.title.data = post.title
        form.content.data = post.content
    return render_template('create_post.html', title='Update Post', form=form, legend='更新帖子')


@posts.route("/post/<int:post_id>/delete", methods=['POST'])
@login_required
def delete_post(post_id):
    post = Post.query.get_or_404(post_id)
    if post.author != current_user:
        # 403 是禁止路由的 HTTP 响应，未来会自定义这些页面让他们看起来更美观
        abort(403)
    
    # 删除帖子并重定向到主页
    db.session.delete(post)
    db.session.commit()
    flash('文章已删除！', 'success')
    return redirect(url_for('home'))
```

/posts/forms.py

```python
from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, TextAreaField
from wtforms.validators import DataRequired


class PostForm(FlaskForm):
    title = StringField('标题', validators=[DataRequired(message='标题不能为空')])
    content = TextAreaField('内容', validators=[DataRequired(message='内容不能为空')])
    submit = SubmitField('发布')
```

/main/routes.py

```python
from flask import render_template, request, Blueprint
from flaskblog.models import Post


main = Blueprint('main', __name__)


@main.route("/")
@main.route("/home")
def home():
    # 设置分页
    page = request.args.get('page', 1, type=int)
    posts = Post.query.order_by(Post.date_posted.desc()).paginate(per_page=2, page=page)

    # 这里用作参数名称的任何变量名，我们都可以在模板中使用
    return render_template('home.html', posts=posts)


@main.route("/about")
def about():
    return render_template('about.html', title='About')

```

## 注册蓝图

然后再来修改我们的 /flaskblog/`__init__.py` 注册我们的蓝图：

```python
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_bcrypt import Bcrypt
from flask_login import LoginManager
from flask_mail import Mail
import os

app = Flask(__name__)
# 用于表单安全性的密钥
app.config['SECRET_KEY'] = 'c0dc915af1077b7ad84ed7f7f0c1edfe'
# 配置 SQLite 数据库，使其与应用程序实例文件夹相对应
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///site.db"
db = SQLAlchemy(app)
bcrypt = Bcrypt(app)
login_manager = LoginManager(app)
# 设置登录视图函数的端点（函数名），这跟 url_for() 函数的参数是一样的
# 当未登录用户尝试访问需要登录的页面时，会被重定向到这个端点
login_manager.login_view = 'login'
login_manager.login_message_category = 'info'

app.config['MAIL_SERVER'] = 'smtp.qq.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = os.environ.get('EMAIL_USER')  # 使用 QQ 不是完整邮箱，例如 743144825
app.config['MAIL_PASSWORD'] = os.environ.get('EMAIL_PASS')  # 这里填入你的邮箱授权码
mail = Mail(app)

# 我们在这里导入 routes，因为 routes 也需要导入 app，如果在顶部导入，会造成循环导入问题
from flaskblog.users.routes import users
from flaskblog.posts.routes import posts
from flaskblog.main.routes import main
# 注册蓝图
app.register_blueprint(users)
app.register_blueprint(posts)
app.register_blueprint(main)
```

## 统一修改所有 url_for

![](./2025-10-01-Learning-Flask/81.png)

修改后：

![](./2025-10-01-Learning-Flask/82.png)

最后还有一处我们要修改，这里是很容易忽视掉的：

/flaskblog/`__init__.py` 

```python
login_manager.login_view = 'users.login'
```

## 运行测试

现在运行测试跟之前是一样的效果：

```shell
python run.py
```

> 其实这里用单元测试最好，这样就不需要打开应用程序，而且更高效

## 改变应用程序配置

新建一个  /flaskblog/config.py

```python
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
```

修改 /flaskblog/`__init__.py`

```python
# 从 Config 类中加载配置项
app.config.from_object(Config)
```

/flaskblog/`__init__.py`

```python
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_bcrypt import Bcrypt
from flask_login import LoginManager
from flask_mail import Mail
from flaskblog.config import Config

app = Flask(__name__)
# 从 Config 类中加载配置项
app.config.from_object(Config)
db = SQLAlchemy(app)
bcrypt = Bcrypt(app)
login_manager = LoginManager(app)
# 设置登录视图函数的端点（函数名），这跟 url_for() 函数的参数是一样的
# 当未登录用户尝试访问需要登录的页面时，会被重定向到这个端点
login_manager.login_view = 'users.login'
login_manager.login_message_category = 'info'

mail = Mail(app)

# 我们在这里导入 routes，因为 routes 也需要导入 app，如果在顶部导入，会造成循环导入问题
from flaskblog.users.routes import users
from flaskblog.posts.routes import posts
from flaskblog.main.routes import main
# 注册蓝图
app.register_blueprint(users)
app.register_blueprint(posts)
app.register_blueprint(main)
```

现在运行网站，效果也是一样的。

## 添加创建应用程序函数

我还想将应用程序的创建移动到一个函数中，我们之前提到过，它将允许我们创建具有不同配置的应用程序的不同实例。

这样做是为了使扩展对象最初不会使用这种设计模式绑定到应用程序，没有特定于应用程序的状态存储在扩展对象中，因此一个扩展对象可用于多个应用程序。

```python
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
    # 注册蓝图
    app.register_blueprint(users)
    app.register_blueprint(posts)
    app.register_blueprint(main)

    return app
```

但是注意到我们现在没有全局 app 了，flask 的替代方案是，用 current_app 替换我们使用全局变量 app 的地方

```python
from flask import current_app
```

涉及到的修改文件

/flaskblog/models.py

```python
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
```

/flaskblog/users/utils.py

```python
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
```

run.py

```python
from flaskblog import create_app

app = create_app()

if __name__ == "__main__":
    app.run(host='localhost', port=5000, debug=True)

```

最后允许网站可以得到一样的结果。

> 你会注意到，我们所有的模板仍然在同一个模板文件夹。我们没有将模板移动到它们特定的蓝图中，尽管我们可以这样做，但我还是更喜欢将模板放在一起。

```shell
D:\Dev\Web\Flask\LearningFlask\flaskblog>tree /f
卷 新加卷 的文件夹 PATH 列表
卷序列号为 766A-61B2
D:.
│  config.py
│  models.py
│  __init__.py
│
├─main
│      forms.py
│      routes.py
│      __init__.py
│
├─posts
│      forms.py
│      routes.py
│      __init__.py
│
├─static
│  │  main.css
│  │
│  └─profile_pics
│          4404d68ac66e42a7.jpg
│          5c13b5e15c76bc57.jpg
│          675d8455e9dc5ad3.png
│          6f42c935cd8acfc1.jpg
│          967136048094821e.jpg
│          default.jpg
│
├─templates
│      about.html
│      account.html
│      create_post.html
│      home.html
│      layout.html
│      login.html
│      post.html
│      register.html
│      reset_request.html
│      reset_token.html
│      user_posts.html
│
└─users
        forms.py
        routes.py
        utils.py
        __init__.py
```


# Part 12 - Custom Error Pages

新建一个 /flaskblog/errors 文件夹，并且添加 `__init__.py` 和 handlers.py

handlers.py

```python
from flask import Blueprint, render_template


errors = Blueprint('errors', __name__)


# 404 是指找不到页面
@errors.app_errorhandler(404)
def error_404(error):
    return render_template('errors/404.html'), 404


# 403 是指禁止访问
@errors.app_errorhandler(403)
def error_403(error):
    return render_template('errors/403.html'), 403


# 500 是指服务器内部错误
@errors.app_errorhandler(500)
def error_500(error):
    return render_template('errors/500.html'), 500
```

新建模板文件夹 /template/erros/，添加 404.html，403.html，500.html

404.html

```html
{% extends "layout.html" %}
{% block content %}
    <div class="content-section">
        <h1 class="display-1">404</h1>
        <p class="lead">页面未找到。</p>
        <p>您正在查找的页面并不存在。</p>
    </div>
{% endblock content %}
```

403.html

```html
{% extends "layout.html" %}
{% block content %}
    <div class="content-section">
        <h1 class="display-1">403</h1>
        <p class="lead">你没有这项操作的权限。</p>
        <p>请检查您的账户并再次尝试。</p>
    </div>
{% endblock content %}
```

500.html

```html
{% extends "layout.html" %}
{% block content %}
    <div class="content-section">
        <h1 class="display-1">500</h1>
        <p class="lead">出了点问题 。</p>
        <p>服务器遇到了一些问题。请稍后再次尝试。</p>
    </div>
{% endblock content %}
```

最后注册错误处理模块蓝图：

/flaskblog/`__init__.py`

```python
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
```

最终结果：

![](./2025-10-01-Learning-Flask/83.png)


# （网站部署）Deploying Your Application (Option #1) - Deploy to a Linux Server

> 这里使用的是 nginx 部署

## 连接 Linux 云服务器

假设已经有一个 Linux 服务器了。

可以用 git bash 或 VSCode 使用 ssh 连接服务器

```shell
ssh <你的用户名>@<主机IP>
```

> ssh username@hostname

例如

```shell
ssh root@192.168.0.2
```

如果碰到这个问题

ssh: connect to host 154.89.148.48 port 22: Connection refused

那么 linux 没有安装 ssh 服务，可以去购买云服务器的尝试那里登进去，查看下：

```shell
ssh localhost
```

![](./2025-10-01-Learning-Flask/84.png)

这说明没有安装，我们手动安装下（我这里是 ubuntu 系统）

```shell
sudo apt-get install openssh-server
```

```shell
ps -e | grep ssh
```

这种情况表示已经qi'yo

![](./2025-10-01-Learning-Flask/85.png)

如果还是报错，需要去检查一下云服务器端口有没有问题了：ssh: connect to host 154.89.148.48 port 22: Connection refused

```shell
sudo vim /etc/ssh/sshd_config
```

进去看看 Port 好家伙 38380

![](./2025-10-01-Learning-Flask/86.png)

我也懒得改了，直接指定端口连接：

```shell
ssh <username>@<ip> -p 38380
```

当我第一次连接到 Linux 我可能会对软件包做一个升级检查

```shell
sudo apt-get update && apt-get upgrade
```

现在我们要在这台机器上设置主机名：

查看主机名：

```shell
hostname
```

> 可以不修改，但是默认的主机名一般比较长和不规则

设置主机名：

```shell
hostnamectl set-hostname xxx
```

我们还需要设置这个主机名和我们的 hosts 文件

```shell
vim /etc/hosts
```

新增 ip地址加上空格，加上主机名，例如：

```txt
127.0.1.1 gxy2588ecs0258HupxatyK.local gxy2588ecs0258HupxatyK
127.0.0.1 localhost
198.00.000.00 gxy2588ecs0258HupxatyK
```

## 添加一个 Linux 用户

现在我们是 root 用户，无限权限，可以执行任何命令，这听起来不错，但最佳做法是添加一个具有有限权限的新用户，然后你将其用作主账户，仍然可以用 sudo 运行管理员命令。这比用 root 身份执行所有操作要安全得多。

添加用户：

```shell
adduser flask-server
```

```shell
root@gxy2588ecs0258HupxatyK:~# adduser flask-server
Adding user `flask-server' ...
Adding new group `flask-server' (1000) ...
Adding new user `flask-server' (1000) with group `flask-server' ...
Creating home directory `/home/flask-server' ...
Copying files from `/etc/skel' ...
New password:
Retype new password:
passwd: password updated successfully
Changing the user information for flask-server
Enter the new value, or press ENTER for the default
        Full Name []: flask-server
        Room Number []:
        Work Phone []:
        Home Phone []:
        Other []:
Is the information correct? [Y/n] y
root@gxy2588ecs0258HupxatyK:~#
```

添加用户到 sudo 组，以便他们可以执行那些管理员命令（admin command）

```shell
adduser flask-server sudo
```

```shell
adduser USER GROUP
   Add an existing user to an existing group
```

```shell
root@gxy2588ecs0258HupxatyK:~# adduser flask-server sudo
Adding user `flask-server' to group `sudo' ...
Adding user flask-server to group sudo
Done.
```

现在我们创建了这个新用户，我们注销我们的服务器，然后以该用户来登录进来。

退出终端：

```shell
exit
```

用 flask-server 身份登录进来：

```shell
ssh flask-server@<ip> -p 38380
```

查看当前用户：

```shell
whoami
```

查看所有用户：

正常登录的用户，在 /home 下都有家目录，所以可以直接看这个目录下的文件

```shell
ls /home
```

> 当然，可能会有不经意创建的 home 目录文件夹

查看用户组信息：

```shell
cat /etc/group
```

## 设置基于 SSH 密钥的身份验证

我们将要设置基于 SSH 密钥的身份验证，以便我们可以无需密码登录到我们的服务器，而且这样更安全，也更方便，因为使用密钥不能被暴力破解，它还允许我们每次登陆时都不需要输入密码，这对于运行连接到 Web 服务器的远程脚本非常有用。

示当前工作目录的路径：

```shell
flask-server@gxy2588ecs0258HupxatyK:~$ pwd
/home/flask-server
```

> 这里波浪号（~）只是我们主目录的别名

因此，我们在主目录中，我将创建一个 .ssh 目录

```shell
mkdir .ssh
ls -a
```

在你自己的本地机器上创建 ssh 密钥，并复制到你的服务器：

可以先查看下有没有 .ssh 目录的文件，之前可能生成过，我用的 git bash 脚本：

```shell
AnnihilateSword@DESKTOP-9TCG5A9 MINGW64 ~/Desktop
$ ls ~/.ssh/
config  id_ed25519  id_ed25519.pub  known_hosts  known_hosts.old
```

id_ed25519 和 id_ed25519.pub 就是如果没有的话，可以再生成一次。

```shell
$ ssh-keygen -t rsa -b 4096
Generating public/private rsa key pair.
Enter file in which to save the key (/c/Users/AnnihilateSword/.ssh/id_rsa):
Enter passphrase for "/c/Users/AnnihilateSword/.ssh/id_rsa" (empty for no passphrase):
Enter same passphrase again:
Your identification has been saved in /c/Users/AnnihilateSword/.ssh/id_rsa
Your public key has been saved in /c/Users/AnnihilateSword/.ssh/id_rsa.pub
The key fingerprint is:
SHA256:4Y8OZZy0EPi36wQnzhkRW9ILOmgHHmRcW2kYeFgFTFM AnnihilateSword@DESKTOP-9TCG5A9
The key's randomart image is:
+---[RSA 4096]----+
| ooBBBEo.        |
| .* =++*.        |
| . =.++.o.       |
|  + + .*o+       |
| . . .+.S.       |
|     o O.o       |
|      = o..      |
|       +.        |
|       .o        |
+----[SHA256]-----+
```

> 一路默认就行，使用 -b 4096 只是让它更安全一点。

我们要将公钥移动到我们的服务器上：

```shell
$ scp -P 38380 ~/.ssh/id_ed25519.pub flask-server@<服务器ip>:~/.ssh/authorized_keys
flask-server@<服务器ip>'s password:
id_ed25519.pub                                          100%   98     2.0KB/s   00:00
```

> SCP（Secure Copy）是基于 SSH 的安全文件传输工具，可以在本地与远程服务器之间复制文件或目录。通过 SCP 命令，可以在传输时指定目标文件的名称。

在服务器上查看文件是否存在：

```shell
ls .ssh/
cat .ssh/authorized_keys
```

现在我们需要设置 SSH 目录的权限，目录的所有者对目录具有读写和执行权限，该目录中的文件的所有者对文件具有读写权限：

```shell
sudo chmod 700 ~/.ssh/
sudo chmod 600 ~/.ssh/*
```

> 第一个是针对当前用户的权限，第二个是针对组的权限，第三个是针对其他所有人的权限。

查看权限：

```shell
ll
```

配置 SSH，打开密钥登录功能：

```shell
sudo vim /etc/ssh/sshd_config
```

在空白位置输入，有的配置默认有设置，可以先浏览下：

```shell
RSAAuthentication yes
PasswordAuthentication yes
PubkeyAuthentication yes
```

你也可以禁用 ssh root 登录（可能会有黑客用 ssh 登录 root）：

```shell
PermitRootLogin no
```

甚至配置好 ssh 后，你可以禁用密码登录：

```shell
PasswordAuthentication no
```

最后，重启 SSH 服务：

```shell
service sshd restart
```

更改这些后，我们现在应该能够在没有密码的情况下登录到服务器。（使用我们的 SSH 私钥和公钥）

```shell
ssh flask-server@<ip> -p 38380
```

可以参考的文档： https://zhuanlan.zhihu.com/p/615109427

## 设置防火墙

这被称之为简单防火墙：

```shell
sudo apt install ufw
```

默认情况下，UFW 默认策略设置为阻止所有传入流量并允许所有传出流量，你可以使用以下命令来设置自己的默认策略：

```shell
sudo ufw default allow outgoing
sudo ufw default deny incoming
```

要将防火墙配置为允许传入 SSH 连接

```shell
sudo ufw allow ssh
```

实际上也可以通过直接指定端口来创建等效规则，下面这条命令将产生相同的结果：

```shell
# ufw allow 22
```

让我们为 flask 打开 5000 端口

```shell
sudo ufw allow 5000
```

我这里 ssh 默认是 38380 我打算修改配置文件，改为默认 22

![](./2025-10-01-Learning-Flask/87.png)

然后记得重启 sshd

```shell
sudo service sshd restart
```

还可以使用以下命令随时拒绝指定端口任何传入和传出的流量：

```shell
# ufw deny 80
# ufw deny 21
```

最后我们启用 ufw

```shell
sudo ufw enable
```

查看 ufw 状态：

```shell
sudo ufw status
```

```shell
flask-server@gxy2588ecs0258HupxatyK:~$ sudo ufw status
Status: active

To                         Action      From
--                         ------      ----
22/tcp                     ALLOW       Anywhere
5000                       ALLOW       Anywhere
22/tcp (v6)                ALLOW       Anywhere (v6)
5000 (v6)                  ALLOW       Anywhere (v6)
```

## 将我们的 flask 应用程序放到 web 服务器上

> 可以用 github 或者 filezilla 这样的 FTP 客户端，也可以直接用 bash 终端的 scp 命令直接复制

不管怎样，我们打算在 Linux 也创建 python 虚拟环境，所以我们需要知道安装哪些包，在本地开发的 flask 项目的虚拟环境中，我们执行下面命令：

```shell
pip3 freeze > requirements.tx
```

> 这样我们可以确保服务器和我们开发需要的包版本一致。

使用 SCP 将我们的项目复制到服务器上：

```shell
scp -r /d/Dev/Web/Flask/LearningFlask flask-server@<服务器ip>:~/
```

> -r 是递归的意思

查看服务器上已经复制成功了：

```shell
flask-server@gxy2588ecs0258HupxatyK:~$ ls
LearningFlask
flask-server@gxy2588ecs0258HupxatyK:~$ cd LearningFlask/
flask-server@gxy2588ecs0258HupxatyK:~/LearningFlask$ ll
total 32
drwxr-xr-x 5 flask-server flask-server 4096 Oct  4 18:45 ./
drwxr-x--- 5 flask-server flask-server 4096 Oct  4 18:44 ../
drwxr-xr-x 2 flask-server flask-server 4096 Oct  4 18:44 2025-10-01-Learning-Flask/
-rw-r--r-- 1 flask-server flask-server 1088 Oct  4 18:45 LICENSE
drwxr-xr-x 8 flask-server flask-server 4096 Oct  4 18:45 flaskblog/
drwxr-xr-x 2 flask-server flask-server 4096 Oct  4 18:45 instance/
-rw-r--r-- 1 flask-server flask-server  402 Oct  4 18:45 requirements.txt
-rw-r--r-- 1 flask-server flask-server  140 Oct  4 18:45 run.py
```

## 创建虚拟环境

```shell
sudo apt-get install python3-pip
```

```shell
pip3 install virtualenv
```

```shell
flask-server@gxy2588ecs0258HupxatyK:~$ python3
python3            python3-config     python3.10         python3.10-config
flask-server@gxy2588ecs0258HupxatyK:~$ python3 -m virtualenv LearningFlask/venv -p python3.10
```

启动虚拟环境：

```shell
flask-server@gxy2588ecs0258HupxatyK:~/LearningFlask$ source venv/bin/activate
(venv) flask-server@gxy2588ecs0258HupxatyK:~/LearningFlask$
```

安装依赖包：

```shell
(venv) flask-server@gxy2588ecs0258HupxatyK:~/LearningFlask$ pip3 list
Package    Version
---------- -------
pip        25.2
setuptools 80.9.0
(venv) flask-server@gxy2588ecs0258HupxatyK:~/LearningFlask$ pip3 install -r requirements.txt
```

安装完成：

```shell
(venv) flask-server@gxy2588ecs0258HupxatyK:~/LearningFlask$ pip3 list
Package           Version
----------------- -------
bcrypt            5.0.0
blinker           1.9.0
click             8.3.0
colorama          0.4.6
dnspython         2.8.0
email-validator   2.3.0
Flask             3.1.2
Flask-Bcrypt      1.0.1
Flask-Login       0.6.3
Flask-Mail        0.10.0
Flask-SQLAlchemy  3.1.1
Flask-WTF         1.2.2
greenlet          3.2.4
idna              3.10
itsdangerous      2.2.0
Jinja2            3.1.6
MarkupSafe        3.0.3
pillow            11.3.0
pip               25.2
setuptools        80.9.0
SQLAlchemy        2.0.43
typing_extensions 4.15.0
Werkzeug          3.1.3
WTForms           3.2.1
```

## 使用开发服务器测试我们的网站

> 确保安装 nginx 和 Gunicorn 之前我们可以使用开发服务器运行

但在开始之前我们首先需要设置几个环境变量。

这里我打算创建一个包含所有敏感信息的配置文件，并将其加载到我们的应用程序中，而不是环境变量中。

```shell
sudo touch /etc/flask-blog-config.json
sudo vim /etc/flask-blog-config.json
```

```shell
{
        "EMAIL_USER": xxx,
        "EMAIL_PASS": "xxxx"
}
```

修改项目配置文件：

```shell
(venv) flask-server@gxy2588ecs0258HupxatyK:~/LearningFlask$ ls flaskblog/
__init__.py  config.py  errors  main  models.py  posts  static  templates  users
(venv) flask-server@gxy2588ecs0258HupxatyK:~/LearningFlask$ sudo vim flaskblog/config.py
```

![](./2025-10-01-Learning-Flask/88.png)

还有一件需要做的是，我们需要设置我们的应用程序的 host 为 0.0.0.0 这样它才能暴露给外界访问。

我们可以这样运行：

```shell
(venv) flask-server@gxy2588ecs0258HupxatyK:~/LearningFlask$ export FLASK_APP=run.py
(venv) flask-server@gxy2588ecs0258HupxatyK:~/LearningFlask$ echo $FLASK_APP
run.py
(venv) flask-server@gxy2588ecs0258HupxatyK:~/LearningFlask$ flask run --host=0.0.0.0
 * Serving Flask app 'run.py'
 * Debug mode: off
WARNING: This is a development server. Do not use it in a production deployment. Use a production WSGI server instead.
 * Running on all addresses (0.0.0.0)
 * Running on http://127.0.0.1:5000
 * Running on http://154.89.148.48:5000
Press CTRL+C to quit

```

![](./2025-10-01-Learning-Flask/89.png)

> 如果不想输入 :5000 我们需要打开 80 端口，但是现在我们的服务器 80 端口没有打开。

可以测试一下功能是否正常，编辑帖子也是没问题：

![](./2025-10-01-Learning-Flask/90.png)

更新头像：

![](./2025-10-01-Learning-Flask/91.png)

我们网站的所有功能似乎都在正常工作，这很好。

但是我们回到我们的服务器，我们在实时生产服务器上运行开发服务器（development），这不是我们想要的，这对于测试来说很棒，但是你不想上线并使用开发服务器发送此 URL，这样会损失很多性能，这也是为什么我们要使用 nginx 和 Gunicorn 之类的东西。这些应用程序确实允许高流量和良好的性能。

## 让应用程序与 nginx 和 Gunicorn 一起工作

安装 nginx

```shell
cd
sudo apt-get install nginx
```

在虚拟环境中安装 Gunicorn

```shell
pip3 install gunicorn
```

nginx 参考文档： https://nginx.org/en/docs/

Gunicorn 参考文档： https://docs.gunicorn.org/en/stable/

nginx 将成为我们的网络服务器，它将处理诸如静态文件之类的请求，它实际上不会处理 python 代码，它将使用 gunicorn 来做这件事。所以我们将允许 nginx 处理静态信息，例如  CSS，JS 和 图片之类的东西，但是当涉及到处理 python 代码，我们将把它传递给 gunicorn。

首先，让我们先删除默认的 nginx 配置文件：

```shell
(venv) flask-server@gxy2588ecs0258HupxatyK:~$ ls /etc/nginx/sites-enabled/
default
(venv) flask-server@gxy2588ecs0258HupxatyK:~$ sudo rm /etc/nginx/sites-enabled/default
```

然后让我们创建一个新文件 flaskblog

```shell

server {
        listen 80;
        server_name 154.89.148.48;

        # 我们要转发所有的静态文件所以要告诉 nginx 它们的位置
        location /static {
                alias /home/flask-server/LearningFlask/flaskblog/static;
        }

        # / 这意味着，如果我们转到我们的 IP 地址，我们要进行代理
        # 把他传递给 gunicorn，默认情况下，gunicorn 在端口 8000 上运行
        # 让它处理我们的 python 代码
        location / {
                proxy_pass http://localhost:8000;
                include /etc/nginx/proxy_params;
                proxy_redirect off;
        }
}

```

![](./2025-10-01-Learning-Flask/92.png)

让我们打开 80 端口

```shell
sudo ufw allow 80
sudo ufw enable
```

现在我们要重新启动我们的 nginx

```shell
sudo systemctl restart nginx
```

或者

```shell
sudo nginx -s reload
```

OK，现在我们的 nginx 服务器正在运行，但是 gunicorn 没有运行，所以我们的服务器不知道如何处理该  python 代码

我们用浏览器访问服务器

![](./2025-10-01-Learning-Flask/93.png)

因为它在端口 80 上监听，我们连接了 nginx，但它不知道如何处理 python 代码，所以我们必须运行 gunicorn

不过现在我们可以访问静态文件例如： http://154.89.148.48/static/main.css

如果出现这个错误：

![](./2025-10-01-Learning-Flask/94.png)

```shell
sudo vim /etc/nginx/nginx.conf
```

将顶部的 user www-data 改为你实际的用户名，这里 Linux 的用户名是 flask-server

所以：

![](./2025-10-01-Learning-Flask/95.png)

重启 nginx

```shell
sudo systemctl restart nginx
```

或者

```shell
sudo nginx -s reload
```

![](./2025-10-01-Learning-Flask/96.png)

## 运行 gunicorn

gunicorn 文档说，-w 指定的工作数量应该是你机器核心数量的两倍加一

核心数量查看方法：

```shell
(venv) flask-server@gxy2588ecs0258HupxatyK:~$ nproc --all
4
```

我这里是 4 所以

```shell
gunicorn -w 9 run:app
```

这里 run:app 是因为我们项目中 run.py 的应用程序变量名称是 app

```shell
(venv) flask-server@gxy2588ecs0258HupxatyK:~$ cd LearningFlask/
(venv) flask-server@gxy2588ecs0258HupxatyK:~/LearningFlask$ ls
2025-10-01-Learning-Flask  __pycache__  instance          run.py
LICENSE                    flaskblog    requirements.txt  venv
(venv) flask-server@gxy2588ecs0258HupxatyK:~/LearningFlask$ cat run.py
from flaskblog import create_app

app = create_app()

if __name__ == "__main__":
    app.run(host='localhost', port=5000, debug=True)
(venv) flask-server@gxy2588ecs0258HupxatyK:~/LearningFlask$ gunicorn -w 9 run:app
[2025-10-04 20:14:27 +0000] [27466] [INFO] Starting gunicorn 23.0.0
[2025-10-04 20:14:27 +0000] [27466] [INFO] Listening at: http://127.0.0.1:8000 (27466)
[2025-10-04 20:14:27 +0000] [27466] [INFO] Using worker: sync
[2025-10-04 20:14:27 +0000] [27467] [INFO] Booting worker with pid: 27467
[2025-10-04 20:14:28 +0000] [27468] [INFO] Booting worker with pid: 27468
[2025-10-04 20:14:28 +0000] [27469] [INFO] Booting worker with pid: 27469
[2025-10-04 20:14:28 +0000] [27470] [INFO] Booting worker with pid: 27470
[2025-10-04 20:14:28 +0000] [27471] [INFO] Booting worker with pid: 27471
[2025-10-04 20:14:28 +0000] [27472] [INFO] Booting worker with pid: 27472
[2025-10-04 20:14:28 +0000] [27473] [INFO] Booting worker with pid: 27473
[2025-10-04 20:14:28 +0000] [27474] [INFO] Booting worker with pid: 27474
[2025-10-04 20:14:28 +0000] [27475] [INFO] Booting worker with pid: 27475
```

可以看到 gunicorn 正在监听我们服务器的 8000 端口：Listening at: http://127.0.0.1:8000 (27458)

现在访问我们的网站：

![](./2025-10-01-Learning-Flask/97.png)

最后还有一件事我们想做，它还没有完全准备好投入生产。因为你看我们的服务器它在前台运行，我们无法在我们的服务器上做任何事情，它必须保持打开状态。如果我们用 ctrl+c 关闭 gunicorn 再次加载页面就不能正常工作了。

所以我们需要一些东西来持续监控 gunicorn，确保它在后台持续运行，并且如果它崩溃了，会自动重新启动它。

我们将使用 supervisor 来做到这一点。

## 使用 supervisor

安装

```shell
sudo apt-get install supervisor
```

新建配置文件

```shell
sudo vim /etc/supervisor/conf.d/flaskblog.conf
```

```txt

[program:flaskblog]
directory=/home/flask-server/LearningFlask
command=/home/flask-server/LearningFlask/venv/bin/gunicorn -w 9 run:app
user=flask-server
autostart=true
stopasgroup=true
killasgroup=true
stderr_logfile=/var/log/flaskblog/flaskblog.err.log
stdout_logfile=/var/log/flaskblog/flaskblog.out.log
```

接下来我要创建这些目录及日志：

```shell
sudo mkdir -p /var/log/flaskblog
sudo touch /var/log/flaskblog/flaskblog.err.log
sudo touch /var/log/flaskblog/flaskblog.out.log
```

然后我们只需要重新启动我们的 supervisor

```shell
(venv) flask-server@gxy2588ecs0258HupxatyK:~/LearningFlask$ sudo supervisorctl reload
Restarted supervisord
```

现在访问我们的网站，看到它已经在工作了：

![](./2025-10-01-Learning-Flask/98.png)

有一个问题，例如我在这里上传超过 2MB 的图片，会给我一个 nginx 的错误

![](./2025-10-01-Learning-Flask/99.png)

![](./2025-10-01-Learning-Flask/100.png)

图片太大，这个我们也可以通过配置改变

```shell
sudo vim /etc/nginx/nginx.conf
```

```txt
client_max_body_size 这里输入任何你想要的大小值;
```

![](./2025-10-01-Learning-Flask/101.png)

重启 nginx

```shell
sudo systemctl restart nginx
```

![](./2025-10-01-Learning-Flask/102.png)




# TODO：每个用户只保留当前的头像，多余的删除


# 参考

https://www.youtube.com/playlist?list=PL-osiE80TeTs4UjLw5MM6OjgkjFeUxCYH




The end.
