📘 **README.md**

# 🧠 Deep Learning Project – Neural Networks & CNNs

Bienvenue dans ce projet de Deep Learning dédié à l'exploration et à l'expérimentation des **réseaux de neurones** (NN) et **convolutifs** (CNN) avec Python.  
Ce dépôt contient des notebooks interactifs, des scripts d’environnement et des jeux de données pour tester différents modèles et architectures.

---

## 📂 Structure du projet

```

├── data/                      # Jeux de données bruts et transformés

├── MNIST/                     # Dataset MNIST pour la classification d'images

├── lightning_logs/             # Logs d'entraînement (PyTorch Lightning)

├── mglearn/                    # Ressources ML externes

├── check_env.py                # Script de vérification de l'environnement

├── preamble.py                 # Initialisation des librairies et styles

├── setup_env.bat               # Script Windows pour créer l'environnement

├── requirements.txt            # Dépendances Python

├── environement.yml            # Configuration Conda (alternative)

├── Neural_Networks.ipynb       # Notebook : Réseaux de neurones de base

├── Convolutional_Neural_Networks__.ipynb # Notebook : CNN avancés

└── ds.html / cl.html           # Sorties HTML exportées

```

---

## ⚙️ Installation et configuration

### 1️⃣ Cloner le dépôt
```bash
git clone https://github.com/<votre-utilisateur>/<votre-projet>.git
cd <votre-projet>
```

### 2️⃣ Créer un environnement Anaconda

#### Option A — via `requirements.txt`

```bash
conda create --name test_env python=3.10
conda activate test_env
pip install -r requirements.txt
```

#### Option B — via `environment.yml`

```bash
conda env create -f environement.yml
conda activate test_env
```

### 3️⃣ Vérifier l’environnement

```bash
python check_env.py
```

---

## 🚀 Exécution des notebooks

Lancez **Jupyter Lab** ou **VS Code** :

```bash
jupyter lab
```

Ouvrez ensuite les notebooks :

* 🧩 `Neural_Networks.ipynb`
* 🎯 `Convolutional_Neural_Networks__.ipynb`

---

## 📊 Résultats attendus

* Visualisation des performances des modèles sur **MNIST**
* Comparaison entre **réseaux denses** et **réseaux convolutifs**
* Logs d’apprentissage disponibles dans `lightning_logs/`

---

## 🧰 Outils et bibliothèques principales

| Catégorie     | Librairies                 |
| -------------- | -------------------------- |
| Deep Learning  | PyTorch, PyTorch Lightning |
| Data Science   | NumPy, Pandas, Matplotlib  |
| Visualisation  | Seaborn, Plotly            |
| Gestion d’env | Conda, pip                 |

---

## 🧑‍💻 Auteur

**Khemaies Abdallah**

Data Scientist & Instructeur


---

## 🪪 Licence

Ce projet est distribué sous la licence  **MIT** .

Vous pouvez l’utiliser, le modifier et le partager librement, à condition de citer l’auteur.

---

> ✨ *"Apprendre, expérimenter et partager — la clé de l’innovation en Data Science."*



---

