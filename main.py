from flask import Flask,render_template,request, session,redirect
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import os
from math import floor
from flask_mail import Mail
import json
with open("config.json","r") as c:
    params= json.load(c)["params"]
app= Flask(__name__)
app.config['File_name']= params["upload_location"]
app.secret_key= "Hi-this-is-key"
app.config.update(
     MAIL_SERVER= 'smtp.gmail.com',
     MAIL_PORT ='465',
     MAIL_USE_SSL= True,
     MAIL_USERNAME = params['gmail_user'],
     MAIL_PASSWORD =params['gmail_password']
     )
mail = Mail(app)
condition= True
if condition:
     app.config['SQLALCHEMY_DATABASE_URI'] =params['local_url']
     app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
else:
     app.config['SQLALCHEMY_DATABASE_URI'] =params['prod_url']
     app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)
class Contact(db.Model):
    no=db.Column(db.Integer,primary_key=True)
    name=db.Column(db.String(20),nullable=False,)
    email=db.Column(db.String(20),nullable=False)
    phone=db.Column(db.String(12),nullable=False)
    message=db.Column(db.String(500),nullable=False)
    date=db.Column(db.DateTime,nullable=False,default=datetime.utcnow)
class Posts(db.Model):
    no=db.Column(db.Integer,primary_key=True)
    title=db.Column(db.String(20),nullable=False)
    sub= db.Column(db.String(50),nullable = False)
    content=db.Column(db.Text,nullable=False)
    img= db.Column(db.String(50), nullable=False)
    writer= db.Column(db.String(20),nullable=False)
    slug=db.Column(db.String(20),nullable=False)
    date=db.Column(db.DateTime,nullable=False,default= datetime.utcnow)
with app.app_context():
    db.create_all()
@app.route("/")
def index():
    page = request.args.get('page')
    if not page or not page.isnumeric():
        page = 1
    else:
        page = int(page)

    posts = Posts.query.all()
    per_page = 5
    last = floor(len(posts) / per_page)
    if page==last:
         posts = posts[(page-1)*per_page :]
    else:
         posts = posts[(page-1)*per_page : (page-1)*per_page + per_page]

    if page == 1:
        prev = "#"
        nex = "/?page=" + str(page + 1)
    elif page == last:
        nex = "#"
        prev = "/?page=" + str(page - 1)
    else:
        prev = "/?page=" + str(page - 1)
        nex = "/?page=" + str(page + 1)

    return render_template("index.html", posts=posts, params=params, prev=prev, nex=nex)

@app.route("/post")
def post():
     return render_template("index.html",params=params)
@app.route("/posts/<string:post_slug>" ,methods=['GET','POST'])
def post_route(post_slug):
     post= Posts.query.filter_by(slug=post_slug).first()
     print(post)
     return render_template("post.html",params=params,post=post)
@app.route("/about")
def about():
    return render_template("about.html",params=params)
@app.route("/contact", methods=['GET','POST'])
def contact():
    if (request.method=='POST') :
        name= request.form.get('name')
        email= request.form.get('email')
        phone= request.form.get('phone')
        message= request.form.get('message')
        entry=Contact(name=name,phone=phone,message=message,email=email)
        db.session.add(entry)
        db.session.commit()
        mail.send_message(
              'New message from ' + name,
              sender=params['gmail_user'],
              recipients=[params['gmail_user']],
              body=message + "\nPhone: " + phone + "\nFrom: " + email 
)

        return render_template("contact.html",params=params)
    return render_template("contact.html",params=params)
@app.route("/edit/", methods=['GET','POST'])
def red():
     if ('user' in session and session['user']== params['admin_name'].strip()):
          if request.method == 'POST':
               title = request.form.get('title')
               tline = request.form.get('tline')
               content = request.form.get('content')
               slug = request.form.get('slug')
               img = request.form.get('img')
               writer= request.form.get('writer')
               post=Posts(title=title, sub=tline, content= content,img=img,writer=writer,slug=slug)
               db.session.add(post)
               db.session.commit()
               return redirect("/dashboard")
     return redirect("/")
@app.route("/uploader", methods=['GET','POST'])
def uploader():
     if ('user' in session and session['user']== params['admin_name'].strip()):
          if request.method == 'POST':
               f=request.files['file1']
               f.save(os.path.join(app.config['File_name'],f.filename))
               return "Uploaded Successfully"
          return redirect("/dashboard")
     return redirect("/")
@app.route("/edit/<string:no>", methods=['GET','POST'])
def edit(no):
     if ('user' in session and session['user']== params['admin_name'].strip()):
          if request.method == 'POST':
               title = request.form.get('title')
               tline = request.form.get('tline')
               content = request.form.get('content')
               slug = request.form.get('slug')
               img = request.form.get('img')
               writer= request.form.get('writer')
               if no == '0':
                    post=Posts(title=title, sub=tline, content= content,img=img,writer=writer,slug=slug)
                    db.session.add(post)
                    db.session.commit()
                    return redirect("/dashboard")
               else:
                    post= Posts.query.filter_by(no=no).first()
                    post.title=title
                    post.sub=tline
                    post.content= content
                    post.img=img
                    post.writer=writer
                    post.slug=slug
                    db.session.commit()
                    return redirect("/edit/" +no)
          post= Posts.query.filter_by(no=no).first()
          return render_template("edit.html", params=params,post=post)
     return render_template("login.html",params=params)
@app.route("/dashboard", methods=['GET','POST'])
def dashboard():
     posts= Posts.query.all()
     if ('user' in session and session['user']== params['admin_name'].strip()):
          return render_template("dashboard.html", params=params,posts=posts)
     if request.method == 'POST':
        name = request.form.get('name')
        password = request.form.get('password')
        if name.strip() == params['admin_name'].strip() and password.strip() == params['admin_password'].strip():
            session['user']= name 
            return render_template("dashboard.html", params=params,posts=posts)
        else:
            return render_template("login.html", params=params, error="Invalid Credentials ❌")

     return render_template("login.html", params=params)
@app.route("/logout")
def logout():
     session.pop('user')
     return redirect("/")
@app.route("/delete/<string:no>", methods=['GET','POST'])
def delete(no):
     if ('user' in session and session['user']== params['admin_name'].strip()):
               post= Posts.query.filter_by(no=no).first() 
               db.session.delete(post)
               db.session.commit()
               return redirect("/dashboard")
app.run()

