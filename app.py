from flask import Flask, render_template, request
import subprocess

app = Flask(__name__)

scan_result = ""  # global variable to store scan output

def nmap_scan(target):
    try:
        command = [
            "nmap",
            "-O",
            "--osscan-guess",
            "-Pn",
            target
        ]

        output = subprocess.check_output(
            command,
            stderr=subprocess.STDOUT,
            universal_newlines=True
        )
        return output

    except subprocess.CalledProcessError as e:
        return e.output


@app.route("/", methods=["GET", "POST"])
def index():
    global scan_result

    if request.method == "POST":
        target = request.form["target"]
        scan_result = nmap_scan(target)
        return render_template("index.html", result=scan_result)

    return render_template("index.html", result="")


@app.route("/report")
def report():
    return render_template("report.html", result=scan_result)


if __name__ == "__main__":
    app.run(debug=True)