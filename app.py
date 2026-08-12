from flask import Flask, render_template, request
import oracledb

app = Flask(__name__)

conn = oracledb.connect(
    user="system",
    password="ritesh26",
    dsn="localhost/XE"
)

@app.route("/", methods=["GET", "POST"])
def index():

    message = ""

    if request.method == "POST":

        action = request.form["action"]
        account = int(request.form["account"])
        amount = request.form.get("amount")

        cur = conn.cursor()

        if action == "Deposit":
            cur.callproc("DEPOSIT_MONEY", [account, float(amount)])
            message = "Money Deposited Successfully"

        elif action == "Withdraw":
            cur.callproc("WITHDRAW_MONEY", [account, float(amount)])
            message = "Money Withdrawn Successfully"

        elif action == "Balance":

            cur.execute(
                "SELECT GET_BALANCE(:1) FROM DUAL",
                [account]
            )

            balance = cur.fetchone()[0]
            message = f"Current Balance : {balance}"

        conn.commit()
        cur.close()

    return render_template("index.html", message=message)

app.run(debug=True)

