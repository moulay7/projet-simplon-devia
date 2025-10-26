import plotly.express as px
import pandas as pd

données = pd.read_csv('https://docs.google.com/spreadsheets/d/e/2PACX-1vSC4KusfFzvOsr8WJRgozzsCxrELW4G4PopUkiDbvrrV2lg0S19-zeryp02MC9WYSVBuzGCUtn8ucZW/pub?output=csv')

figure = px.pie(données, values='qte', names='region', title='Quantité vendue par région')

figure.write_html('ventes-par-region.html')

print('ventes-par-région.html généré avec succès !')

figure1 = px.pie(données, values='qte', names='produit', title='Quantité vendue par produit')
figure1.write_html('vente-par-produit.html')

print('ventes-par-produit.html généré avec succès !')

données['chiffre_affaires'] = données['qte']*données['prix']
figure2 = px.pie (données, values='chiffre_affaires', names='produit', title="Chiffre d'affaire par produit" )
figure2.write_html('chiffre-d-affaire-par-produit.html')

print("chiffre-d-affaire-par-produit.html généré avec succès !")