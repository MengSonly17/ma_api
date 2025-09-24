from flask import Flask
from flask import Flask, jsonify
import mysql.connector

app = Flask(__name__)

# MySQL connection
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="madb"
)

@app.route('/product')
def product():  # put application's code here
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM tbl_product")  # change 'users' to your table
    result = cursor.fetchall()
    return jsonify(result)

@app.route('/category')
def category():
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM tbl_category")  # change 'users' to your table
    result = cursor.fetchall()
    return result


if __name__ == '__main__':
    app.run(debug=True)




