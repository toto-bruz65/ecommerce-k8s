import os
import stripe

from flask import (
    Flask,
    render_template_string,
    redirect,
    session
)

app = Flask(__name__)

app.secret_key = "techmarket-france-2026"

stripe.api_key = os.getenv("STRIPE_SECRET_KEY")

products = [

    {
        "id": 1,
        "name": "Serveur Dell PowerEdge",
        "price": 1899,
        "description": "Serveur professionnel pour virtualisation VMware et Kubernetes.",
        "image": "https://images.unsplash.com/photo-1558494949-ef010cbdcc31"
    },

    {
        "id": 2,
        "name": "Firewall Netgate pfSense",
        "price": 899,
        "description": "Appliance réseau haute disponibilité.",
        "image": "https://images.unsplash.com/photo-1516321318423-f06f85e504b3"
    },

    {
        "id": 3,
        "name": "Switch Ubiquiti Enterprise",
        "price": 699,
        "description": "Switch administrable pour infrastructures modernes.",
        "image": "https://images.unsplash.com/photo-1518770660439-4636190af475"
    },

    {
        "id": 4,
        "name": "Point d'accès Ubiquiti U7",
        "price": 249,
        "description": "WiFi 7 professionnel.",
        "image": "https://images.unsplash.com/photo-1526374965328-7f61d4dc18c5"
    },

    {
        "id": 5,
        "name": "NAS Synology DS923+",
        "price": 649,
        "description": "Stockage collaboratif sécurisé.",
        "image": "https://images.unsplash.com/photo-1550745165-9bc0b252726f"
    },

    {
        "id": 6,
        "name": "SSD Samsung 990 Pro",
        "price": 179,
        "description": "SSD NVMe haute performance.",
        "image": "https://images.unsplash.com/photo-1591799265444-d66432b91588"
    },

    {
        "id": 7,
        "name": "Lenovo ThinkPad X1",
        "price": 1499,
        "description": "Portable professionnel 32Go RAM.",
        "image": "https://images.unsplash.com/photo-1496181133206-80ce9b88a853"
    },

    {
        "id": 8,
        "name": "Dell UltraSharp 27",
        "price": 399,
        "description": "Écran QHD professionnel.",
        "image": "https://images.unsplash.com/photo-1527443154391-507e9dc6c5cc"
    }
]


@app.route("/")
def home():

    cart = session.get("cart", [])

    return render_template_string("""

<!DOCTYPE html>

<html>

<head>

<title>TechMarket France</title>

<style>

body{
    margin:0;
    background:#f5f7fb;
    font-family:Arial;
}

header{
    background:#0f172a;
    color:white;
    padding:20px;
}

.container{
    width:95%;
    margin:auto;
}

.products{
    display:flex;
    gap:20px;
    flex-wrap:wrap;
}

.card{
    width:320px;
    background:white;
    border-radius:10px;
    overflow:hidden;
    box-shadow:0px 3px 15px rgba(0,0,0,.15);
}

.card img{
    width:100%;
    height:220px;
    object-fit:cover;
}

.content{
    padding:15px;
}

.price{
    font-size:26px;
    color:green;
    font-weight:bold;
}

.btn{
    text-decoration:none;
    background:#2563eb;
    color:white;
    padding:10px 15px;
    border-radius:5px;
}

.cart{
    float:right;
}

</style>

</head>

<body>

<header>

<h1>🛒 TechMarket France</h1>

<p>
Plateforme e-commerce haute disponibilité
déployée sur Kubernetes
</p>

<div class="cart">

<a href="/cart"
style="color:white;">

Panier ({{ cart_count }})

</a>

</div>

</header>

<div class="container">

<h2>Catalogue Produits</h2>

<div class="products">

{% for p in products %}

<div class="card">

<img src="{{ p.image }}">

<div class="content">

<h3>{{ p.name }}</h3>

<p>{{ p.description }}</p>

<p class="price">
{{ p.price }} €
</p>

<a class="btn"
href="/cart/add/{{ p.id }}">
Ajouter au panier
</a>

</div>

</div>

{% endfor %}

</div>

</div>

</body>

</html>

    """,
    products=products,
    cart_count=len(cart)
    )


@app.route("/cart/add/<int:product_id>")
def add_cart(product_id):

    cart = session.get("cart", [])

    cart.append(product_id)

    session["cart"] = cart

    return redirect("/")


@app.route("/cart")
def cart():

    cart = session.get("cart", [])

    selected_products = [
        p for p in products
        if p["id"] in cart
    ]

    total = sum(
        p["price"]
        for p in selected_products
    )

    html = """

    <h1>🛒 Panier</h1>

    {% for p in products %}

        <p>
        {{ p.name }}
        - {{ p.price }} €
        </p>

    {% endfor %}

    <h2>Total : {{ total }} €</h2>

    <a href="/checkout">
    Procéder au paiement
    </a>

    <br><br>

    <a href="/">
    Retour boutique
    </a>

    """

    return render_template_string(
        html,
        products=selected_products,
        total=total
    )


@app.route("/checkout")
def checkout():

    cart = session.get("cart", [])

    selected_products = [
        p for p in products
        if p["id"] in cart
    ]

    total = sum(
        p["price"]
        for p in selected_products
    )

    if total == 0:
        return redirect("/")

    session_stripe = stripe.checkout.Session.create(

        mode="payment",

        line_items=[
            {
                "price_data": {
                    "currency": "eur",
                    "product_data": {
                        "name": "Commande TechMarket France"
                    },
                    "unit_amount": total * 100
                },
                "quantity": 1
            }
        ],

        success_url="http://192.168.1.14:5000/success",
        cancel_url="http://192.168.1.14:5000/cancel"

    )

    return redirect(
        session_stripe.url
    )


@app.route("/success")
def success():

    session["cart"] = []

    return """

    <h1>
    ✅ Paiement accepté
    </h1>

    <p>
    Merci pour votre commande.
    </p>

    <a href="/">
    Retour boutique
    </a>

    """


@app.route("/cancel")
def cancel():

    return """

    <h1>
    ❌ Paiement annulé
    </h1>

    <a href="/">
    Retour boutique
    </a>

    """


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000
    )
