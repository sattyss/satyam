from flask import Flask

# Create an instance of the Flask class
app = Flask(__name__)

# Use the route() decorator to tell Flask what URL should trigger the function
@app.route("/")
def hello_world():
    return "<p>Hello, World!</p>"

# Optional: Run the app directly if the script is executed
if __name__ == "__main__":
    app.run(debug=True)
