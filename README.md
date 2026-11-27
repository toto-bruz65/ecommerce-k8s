# Projet E5 - E-commerce Kubernetes

Auteur : Thomas BRUZEAUD  
Date : 27/11/2026

## Objectif

Déployer une plateforme e-commerce résiliente sur Kubernetes avec paiement Stripe, haute disponibilité et accès via Ingress.

## Environnement

- Linux Ubuntu
- Docker
- Kubernetes
- Minikube
- Git / GitHub
- Flask
- Stripe

## Applications déployées

### TechMarket France

Application e-commerce développée en Python Flask.

Fonctionnalités :

- Catalogue produits
- Panier
- Paiement Stripe
- Validation de commande

### WordPress

CMS utilisé pour le contenu marketing et la présentation de l'entreprise.

### NGINX

Site vitrine institutionnel.

## Architecture Kubernetes

- Namespace : `ecommerce-tb`
- Deployments
- Services
- Ingress NGINX
- Secret Stripe
- 3 réplicas par application

## Organisation

- `apps/stripe-shop` : application e-commerce
- `k8s/` : manifests Kubernetes
- `logs/` : logs du projet
- `README.md` : documentation

## Tests réalisés

- Déploiement des 3 applications
- Validation des services Kubernetes
- Validation de l'Ingress
- Paiement Stripe en mode test
- Test de résilience avec suppression de pods
- Vérification du redémarrage automatique des pods

## Logs

Le dossier `logs` contient :

- history-Thomas-Bruzeaud.log
- k8s-state.log
- stripe-shop.log
- wordpress.log
- final-state.log

## Résultat

Le projet permet le déploiement d'une architecture e-commerce conteneurisée avec Kubernetes, accessible depuis l'extérieur et intégrant un système de paiement Stripe pour les tests.d


