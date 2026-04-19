-- Chiffre d'affaires
SELECT SUM(prix * qte) FROM ventes;

-- Ventes par produit
SELECT produit, SUM(qte)
FROM ventes
GROUP BY produit;

-- Ventes par region
SELECT region, SUM(qte)
FROM ventes
GROUP BY region;