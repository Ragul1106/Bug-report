from flask import Flask, render_template, redirect, url_for, flash
from forms import BugReportForm

app = Flask(__name__)
app.config["SECRET_KEY"] = "your_secret_key_here"  

@app.route("/", methods=["GET", "POST"])
def bug_report():
    form = BugReportForm()
    if form.validate_on_submit():
        if form.severity.data == "low":
            flash("Bug reported successfully. We’ll check it soon.", "info")
        elif form.severity.data == "medium":
            flash("Bug reported. This will be looked into shortly!", "warning")
        elif form.severity.data == "high":
            flash("High severity bug! Developers have been alerted immediately!", "danger")
        return redirect(url_for("bug_report"))
    return render_template("bug_report.html", form=form)

if __name__ == "__main__":
    app.run(debug=False)
