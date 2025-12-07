from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

@app.route('/')
def login():
    return render_template('login.html')

@app.route('/login', methods=['POST'])
def do_login():
    username = request.form['username']
    password = request.form['password']
    if username == '111' and password == '222':
        return redirect(url_for('dashboard'))
    if username == '222' and password == '222':
        return redirect(url_for('dashboard2'))
    if username == '333' and password == '222':
        return redirect(url_for('dashboard3'))
    else:
        return "<h2>Невірний логін або пароль</h2>"

@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')

@app.route('/profile')
def profile():
    return render_template('profile.html')

@app.route('/notification')
def notification():
    return render_template('notification.html')

@app.route('/requests')
def requests():
    return render_template('requests.html')

@app.route('/status')
def status():
    return render_template('status.html')

@app.route('/maintenance')
def maintenance():
    return render_template('maintenance.html')

@app.route('/history')
def history():
    return render_template('history.html')

@app.route('/dashboard2')
def dashboard2():
    return render_template('dashboard2.html')

@app.route('/profile2')
def profile2():
    return render_template('profile2.html')

@app.route('/notification2')
def notification2():
    return render_template('notification2.html')

@app.route('/assigned')
def assigned():
    return render_template('assigned.html')

@app.route('/status2')
def status2():
    return render_template('status2.html')

@app.route('/reporting')
def reporting():
    return render_template('reporting.html')

@app.route('/sms')
def sms():
    return render_template('sms.html')

@app.route('/plan')
def plan():
    return render_template('plan.html')

@app.route('/dashboard3')
def dashboard3():
    return render_template('dashboard3.html')

@app.route('/profile3')
def profile3():
    return render_template('profile3.html')

@app.route('/notification3')
def notification3():
    return render_template('notification3.html')

@app.route('/checking')
def checking():
    return render_template('checking.html')

@app.route('/sms2')
def sms2():
    return render_template('sms2.html')

@app.route('/maintenance2')
def maintenance2():
    return render_template('maintenance2.html')

@app.route('/requests2')
def requests2():
    return render_template('requests2.html')

@app.route('/status3')
def status3():
    return render_template('status3.html')

@app.route('/history2')
def history2():
    return render_template('history2.html')

if __name__ == '__main__':
    app.run(debug=True)