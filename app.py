from flask import Flask
from models.user import db

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = 'thisisasecretkeydonotsharewithanyone'

db.init_app(app)

import routes.user
import routes.task

@app.route("/")
def hello_world():
    app.logger.info("Home route accessed")
    return "<p>Hello, World!</p>"

# Create tables
with app.app_context():
    db.create_all()

if __name__ == "__main__":
    app.run(debug=True)
