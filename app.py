from flask import Flask, render_template, request, redirect
import mysql.connector

app = Flask(__name__)

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="admin@123",
    database="smartwatch"
)
cursor = db.cursor()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/form/<form_type>", methods=["GET","POST"])
def form(form_type):

    if request.method == "POST":

        if form_type == "user":
            cursor.execute(
                "INSERT INTO user(name,age,gender,email,height,weight) VALUES (%s,%s,%s,%s,%s,%s)",
                (
                    request.form["name"],
                    request.form["age"],
                    request.form["gender"],
                    request.form["email"],
                    request.form["height"],
                    request.form["weight"]
                )
            )
            db.commit()

        elif form_type == "device":
            cursor.execute(
                "INSERT INTO device(brand,device_model,purchase_date) VALUES (%s,%s,%s)",
                (
                    request.form["brand"],
                    request.form["model"],
                    request.form["purchase"]
                )
            )
            db.commit()

        elif form_type == "activity":
            cursor.execute("""
            INSERT INTO activity(device_id,workout_type_id,steps_count,distance,calories_burned,start_datetime,end_datetime)
            VALUES (%s,%s,%s,%s,%s,%s,%s)
            """,(
                request.form["device_id"],
                request.form["workout_id"],
                request.form["steps"],
                request.form["distance"],
                request.form["calories"],
                request.form["start"],
                request.form["end"]
            ))
            db.commit()

        elif form_type == "health":
            cursor.execute(
                "INSERT INTO health_data(device_id,heart_rate,blood_oxygen_level,calories_burned) VALUES (%s,%s,%s,%s)",
                (
                    request.form["device_id"],
                    request.form["hr"],
                    request.form["oxygen"],
                    request.form["calories"]
                )
            )
            db.commit()

        elif form_type == "sleep":
            cursor.execute("""
            INSERT INTO sleep_session(device_id,sleep_start_time,sleep_end_time,sleep_quality,rem_time,deep_sleep_time)
            VALUES (%s,%s,%s,%s,%s,%s)
            """,(
                request.form["device_id"],
                request.form["start"],
                request.form["end"],
                request.form["quality"],
                request.form["rem"],
                request.form["deep"]
            ))
            db.commit()

        return redirect("/")

    return render_template("form.html", form_type=form_type)

@app.route("/view")
def view():
    cursor.execute("SELECT * FROM user")
    users = cursor.fetchall()
    return render_template("view.html", users=users)

if __name__ == "__main__":
    app.run(debug=True)
