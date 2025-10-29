from flask import Flask, render_template, request, redirect, url_for, session, flash
import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename
import os
from datetime import datetime

app = Flask(__name__)
app.secret_key = "your_secret_key"
DATABASE = 'database.db'

# --------- IMAGE UPLOAD SETTINGS ---------
UPLOAD_FOLDER = os.path.join('static', 'uploads')
ALLOWED_EXTENSIONS = {'jpg', 'jpeg', 'png', 'gif'}
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS
# -----------------------------------------

def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def create_tables():
    with get_db() as db:
        db.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT,
                email TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL,
                mobile TEXT,
                role TEXT DEFAULT 'user'
            )
        ''')
        db.execute('''
            CREATE TABLE IF NOT EXISTS items (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT,
                photo TEXT,
                item_type TEXT,
                status TEXT,
                report_by INTEGER,
                upload_date DATE,
                description TEXT,
                place TEXT,
                date_detail DATE
            )
        ''')
        db.execute('''
            CREATE TABLE IF NOT EXISTS claims (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                item_id INTEGER,
                claimer_name TEXT,
                claimer_email TEXT,
                claimer_mobile TEXT,
                claim_place TEXT,
                claim_date DATE,
                claim_status TEXT DEFAULT 'pending',
                claim_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (item_id) REFERENCES items(id)
            )
        ''')

# --- SEED ADMIN IF DB NOT EXISTS ---
if not os.path.exists(DATABASE):
    create_tables()
    with get_db() as db:
        exists = db.execute(
            "SELECT 1 FROM users WHERE email = ? AND role = 'admin'",
            ('indiavivo956@gmail.com',)
        ).fetchone()
        if not exists:
            db.execute(
                "INSERT INTO users (name, email, password, mobile, role) VALUES (?, ?, ?, ?, ?)",
                ("Shubhankar Maity", "indiavivo956@gmail.com", generate_password_hash("admin1234"), "9832513510", "admin")
            )

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        mobile = request.form['mobile']
        password = request.form['password']
        password_hash = generate_password_hash(password)
        try:
            with get_db() as db:
                db.execute(
                    "INSERT INTO users (name, email, password, mobile, role) VALUES (?, ?, ?, ?, ?)",
                    (name, email, password_hash, mobile, 'user')
                )
            flash('Account created! Please login.', 'success')
            return redirect(url_for('login'))
        except sqlite3.IntegrityError:
            flash('Email already registered!', 'danger')
            return render_template('signup.html')
        except Exception as e:
            flash(f'Error: {str(e)}', 'danger')
            return render_template('signup.html')
    return render_template('signup.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        try:
            with get_db() as db:
                user = db.execute("SELECT * FROM users WHERE email = ?", (email,)).fetchone()
            if user and check_password_hash(user['password'], password):
                session['user_id'] = user['id']
                session['user_name'] = user['name']
                flash('Login successful!', 'success')
                if user['role'] == 'admin':
                    return redirect(url_for('admindashboard'))
                else:
                    return redirect(url_for('userdashboard'))
            else:
                flash('Invalid email or password.', 'danger')
                return render_template('login.html')
        except Exception as e:
            flash(f'Error: {str(e)}', 'danger')
            return render_template('login.html')
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.clear()
    flash('Logged out!', 'info')
    return redirect(url_for('login'))

@app.route('/userdashboard')
def userdashboard():
    if 'user_id' not in session:
        flash("Please login first.", "warning")
        return redirect(url_for('login'))
    with get_db() as db:
        user = db.execute("SELECT * FROM users WHERE id = ?", (session['user_id'],)).fetchone()
    if not user or user['role'] != 'user':
        flash("Access denied!", "danger")
        return redirect(url_for('login'))
    return render_template('userdashboard.html', user=user)

@app.route('/admindashboard')
def admindashboard():
    if 'user_id' not in session:
        flash("Please login as admin.", "warning")
        return redirect(url_for('login'))
    with get_db() as db:
        admin = db.execute("SELECT * FROM users WHERE id = ?", (session['user_id'],)).fetchone()
        if not admin or admin['role'] != 'admin':
            flash("Access denied: Admins only.", "danger")
            return redirect(url_for('login'))
        claimed_items = db.execute("""
            SELECT i.*, c.claimer_name, c.claimer_email, c.claimer_mobile, c.claim_place, c.claim_date
            FROM items i
            LEFT JOIN claims c ON i.id = c.item_id
            WHERE i.status = 'claimed'
            ORDER BY i.upload_date DESC
        """).fetchall()
        unclaimed_items = db.execute("""
            SELECT * FROM items
            WHERE status = 'unclaimed'
            ORDER BY upload_date DESC
        """).fetchall()
        lost_reports = db.execute("""
            SELECT * FROM items
            WHERE item_type = 'lost'
            ORDER BY upload_date DESC
        """).fetchall()
    return render_template(
        'admindashboard.html',
        admin=admin,
        claimed_items=claimed_items,
        unclaimed_items=unclaimed_items,
        lost_reports=lost_reports
    )

@app.route('/report-item', methods=['GET', 'POST'])
def report_item():
    if 'user_id' not in session:
        flash("Please login to report!", "warning")
        return redirect(url_for('login'))
    if request.method == 'POST':
        name = request.form['item_name']
        item_type = request.form.get('item_type')
        description = request.form['item_desc']
        if item_type == "lost":
            place = request.form.get('loss_place')
            date_detail = request.form.get('loss_date')
        else:
            place = request.form.get('found_place')
            date_detail = request.form.get('found_date')
        upload_date = datetime.now().strftime('%Y-%m-%d')
        status = 'unclaimed'
        photo = "/static/default.jpg"
        file = request.files.get('item_img')
        if file and file.filename and allowed_file(file.filename):
            filename = secure_filename(f"{datetime.now().strftime('%Y%m%d%H%M%S')}_{file.filename}")
            file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(file_path)
            photo = f"/static/uploads/{filename}"
        with get_db() as db:
            db.execute(
                "INSERT INTO items (name, photo, item_type, status, report_by, upload_date, description, place, date_detail) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (name, photo, item_type, status, session['user_id'], upload_date, description, place, date_detail)
            )
        flash(f"{item_type.title()} item reported!", 'success')
        return redirect(url_for('userdashboard'))
    return render_template('report-item.html')

@app.route('/explore-items')
def explore_items():
    with get_db() as db:
        lost_items = db.execute("SELECT * FROM items WHERE item_type='lost' AND status='unclaimed' ORDER BY upload_date DESC").fetchall()
        found_items = db.execute("SELECT * FROM items WHERE item_type='found' ORDER BY upload_date DESC").fetchall()
    return render_template('explore-items.html', lost_items=lost_items, found_items=found_items)

@app.route('/claim/<int:item_id>', methods=['POST'])
def claim_item(item_id):
    name = request.form['claimer_name']
    email = request.form['claimer_email']
    mobile = request.form['claimer_mobile']
    claim_place = request.form['claim_place']
    claim_date = request.form['claim_date']
    with get_db() as db:
        db.execute(
            'INSERT INTO claims (item_id, claimer_name, claimer_email, claimer_mobile, claim_place, claim_date) VALUES (?, ?, ?, ?, ?, ?)',
            (item_id, name, email, mobile, claim_place, claim_date)
        )
        db.execute('UPDATE items SET status = ? WHERE id = ?', ('claimed', item_id))
    flash('Claim submitted! Admin will verify.', 'success')
    return redirect(url_for('explore_items'))

@app.route('/delete-item/<int:item_id>', methods=['POST'])
def delete_item(item_id):
    conn = get_db()
    # Get the image path FIRST:
    cur = conn.execute('SELECT photo FROM items WHERE id=?', (item_id,))
    row = cur.fetchone()
    photo_path = row['photo'] if row and row['photo'] else None

    # Delete from DB
    conn.execute('DELETE FROM items WHERE id = ?', (item_id,))
    conn.execute('DELETE FROM claims WHERE item_id = ?', (item_id,))
    conn.commit()
    conn.close()

    # Remove file from uploads if not default.jpg
    if photo_path and '/static/uploads/' in photo_path and 'default.jpg' not in photo_path:
        # Full filesystem path for safety!
        file_abs_path = os.path.join(os.path.dirname(__file__), photo_path.lstrip("/"))
        if os.path.exists(file_abs_path):
            os.remove(file_abs_path)

    flash('Item and its image deleted successfully!', 'success')
    return redirect(url_for('admindashboard'))


@app.errorhandler(404)
def not_found(e):
    return render_template("404.html", error=str(e)), 404

@app.errorhandler(500)
def internal_error(e):
    return render_template("500.html", error=str(e)), 500

TEMPLATE_DIR = os.path.join(os.path.dirname(__file__), "templates")
if not os.path.exists(os.path.join(TEMPLATE_DIR, "404.html")):
    with open(os.path.join(TEMPLATE_DIR, "404.html"), "w") as f:
        f.write("""
<!DOCTYPE html>
<html><head><title>404 Not Found</title></head>
<body>
  <h2>404 - Page Not Found</h2>
  <p>{{ error }}</p>
  <p><a href="{{ url_for('index') }}">Go Home</a></p>
</body></html>
""")
if not os.path.exists(os.path.join(TEMPLATE_DIR, "500.html")):
    with open(os.path.join(TEMPLATE_DIR, "500.html"), "w") as f:
        f.write("""
<!DOCTYPE html>
<html><head><title>500 Internal Error</title></head>
<body>
  <h2>500 - Internal Server Error</h2>
  <p>{{ error }}</p>
  <p><a href="{{ url_for('index') }}">Go Home</a></p>
</body></html>
""")

if __name__ == '__main__':
    app.run(debug=True)
