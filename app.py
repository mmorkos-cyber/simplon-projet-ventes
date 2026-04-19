import plotly.express as px
import pandas as pd

données = pd.read_csv('https://docs.google.com/spreadsheets/d/e/2PACX-1vSC4KusfFzvOsr8WJRgozzsCxrELW4G4PopUkiDbvrrV2lg0S19-zeryp02MC9WYSVBuzGCUtn8ucZW/pub?output=csv')

figure = px.pie(données, values='qte', names='region', title='quantité vendue par région')

figure.write_html('ventes-par-region.html')

# Ventes par Produits
ventes_produit = données.groupby("produit")["qte"].sum().reset_index()

fig1 = px.bar(ventes_produit, x="produit", y="qte", title="Ventes par Produits")
fig1.write_html("ventes-par-produits.html")


# Chiffres d'Affaires
données["chiffres_affaires"] = données["qte"] * données["prix"]
ca_produit = données.groupby("produit")["chiffres_affaires"].sum().reset_index()

fig2 = px.bar(ca_produit, x="produit", y="chiffres_affaires", title="Chiffres D'affaires par Produits")
fig2.write_html("chiffres-affaires-par-produits.html")

print('ventes-par-région.html généré avec succès !')
