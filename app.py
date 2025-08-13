from flask import Flask, render_template, flash, redirect, url_for
from forms import NewsletterForm

app = Flask(__name__)
app.secret_key = "supersecretkey"  # Required for CSRF protection & flash messages

@app.route("/subscribe", methods=["GET", "POST"])
def subscribe():
    form = NewsletterForm()
    if form.validate_on_submit():
        flash("Subscribed successfully!", "success")
        return redirect(url_for("subscribe"))
    return render_template("subscribe.html", form=form)

if __name__ == "__main__":
    app.run(debug=True)
