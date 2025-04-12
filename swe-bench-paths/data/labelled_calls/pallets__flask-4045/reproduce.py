from flask import Flask, Blueprint

app = Flask(__name__)

# Create a blueprint with a dot in the name
bp = Blueprint("invalid.name", __name__)

# Register the blueprint with the app
app.register_blueprint(bp)

if __name__ == "__main__":
    print("Blueprint with dot in name was registered successfully, but this should raise an error.")
