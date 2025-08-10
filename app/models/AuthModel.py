from app.extension import db

class User(db.Model):
    __tablename__ = 'users'

    id_user = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), nullable=False, unique=True)
    password = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), nullable=False)
    id_industri = db.Column(db.Integer, nullable=True)

    def __repr__(self):
        return f'<User {self.username}>'