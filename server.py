from flask import Flask, render_template, request, redirect, url_for
import csv

app = Flask(__name__)

@app.route('/')
def hello_world():
    return render_template('index.html')

@app.route('/<string:page_name>')
def html_page(page_name):
    return render_template(page_name)

def write_to_file(data):
    with open('database.txt', 'a') as database:
        name = data['name']
        email = data['email']
        subject = data['subject']
        message = data['message']
        file = database.write(f"\n{name},{email},{subject},{message}")

def write_to_csv(data):
    with open('databases.csv', 'a', newline='') as database2:
        name = data['name']
        email = data['email']
        subject = data['subject']
        message = data['message']
        csv_writer = csv.writer(database2, delimiter=',', quotechar='"', quoting=csv.QUOTE_MINIMAL)
        csv_writer.writerow([name, email, subject, message])


@app.route('/form_submit', methods=['POST', 'GET'])
def form_submitted():
    if request.method == 'POST':
        data = request.form.to_dict()
        # write_to_file(data)   # for database.txt file
        write_to_csv(data)   # for database.csv file
        return render_template('thankyou.html', username=data['name'])
    else:
        return "something went wrong. Try again!"



