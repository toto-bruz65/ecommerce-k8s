import os
import stripe
from flask import Flask, redirect

app = Flask(__name__)

stripe.api_key = os.getenv("STRIPE_SECRET_KEY")

@app.route("/")
def home():
    return """
    <h1>Boutique ESTIAM</h1>
    <p>Produit Demo : 10 EUR</p>
    <a href="/checkout">Payer avec Stripe</a>
    """

@app.route("/checkout")
def checkout():

    session = stripe.checkout.Session.create(
        payment_method_types=["card"],
        line_items=[
            {
                "price_data": {
                    "currency": "eur",
                    "product_data": {
                        "name": "Produit Demo ESTIAM"
                    },
                    "unit_amount": 1000
                },
                "quantity": 1
            }
        ],
        mode="payment",
        success_url="http://shop.local/success",
        cancel_url="http://shop.local/cancel"
    )

    return redirect(session.url)

@app.route("/success")
def success():
    return "<h1>Paiement réussi ✅</h1>"

@app.route("/cancel")
def cancel():
    return "<h1>Paiement annulé ❌</h1>"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
