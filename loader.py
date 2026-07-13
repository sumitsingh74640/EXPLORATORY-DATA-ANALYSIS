{
 "cells": [
  {
   "cell_type": "markdown",
   "id": "a786ce7b",
   "metadata": {},
   "source": [
    "# Titanic — Exploratory Data Analysis\n",
    "\n",
    "**Author:** Sumit Kumar · **Intern ID:** CITS3958\n",
    "\n",
    "Interactive walkthrough of the pipeline in `src/`."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "8f36d620",
   "metadata": {},
   "outputs": [],
   "source": [
    "import sys; sys.path.append('..')\n",
    "import pandas as pd\n",
    "import seaborn as sns\n",
    "import matplotlib.pyplot as plt\n",
    "sns.set_theme(style='whitegrid')"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "3494e7dc",
   "metadata": {},
   "source": [
    "## 1. Load and inspect"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "1f93aa4b",
   "metadata": {},
   "outputs": [],
   "source": [
    "from src.loader import load_dataset\n",
    "from src.profiler import profile_dataframe\n",
    "\n",
    "df = load_dataset('../data/titanic.csv')\n",
    "df.head()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "2187f9bc",
   "metadata": {},
   "outputs": [],
   "source": [
    "profile = profile_dataframe(df)\n",
    "profile['shape']"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "e6c37d98",
   "metadata": {},
   "source": [
    "## 2. Clean + engineer features"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "25926794",
   "metadata": {},
   "outputs": [],
   "source": [
    "from src.cleaner import clean_dataframe\n",
    "clean = clean_dataframe(df)\n",
    "clean[['Age','FamilySize','IsAlone','Title','AgeBand','FareBand','HasCabin']].head()"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "47513933",
   "metadata": {},
   "source": [
    "## 3. Bivariate — survival by sex and class"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "a79ac98b",
   "metadata": {},
   "outputs": [],
   "source": [
    "fig, axes = plt.subplots(1, 2, figsize=(11,4))\n",
    "sns.barplot(data=clean, x='Sex', y='Survived', hue='Sex', ax=axes[0], legend=False, errorbar=None)\n",
    "sns.barplot(data=clean, x='Pclass', y='Survived', hue='Pclass', ax=axes[1], legend=False, errorbar=None)\n",
    "plt.show()"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "2c850c06",
   "metadata": {},
   "source": [
    "## 4. Statistical tests"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "e496f506",
   "metadata": {},
   "outputs": [],
   "source": [
    "from src.analyzer import run_statistical_tests\n",
    "run_statistical_tests(clean)"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "9ee526aa",
   "metadata": {},
   "source": [
    "## 5. Full report\n",
    "\n",
    "```bash\n",
    "python -m src.main --input data/titanic.csv --output outputs/\n",
    "```"
   ]
  }
 ],
 "metadata": {},
 "nbformat": 4,
 "nbformat_minor": 5
}
