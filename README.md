# ai-job-market-analyzer
Python AI project for scraping and classifying remote job postings using neural networks.


# AI Job Market Analyzer

AI Job Market Analyzer is a Python-based machine learning project that collects remote job postings, processes job descriptions, and trains a neural network model to classify jobs into different categories.

The project combines:

* API data collection
* NLP preprocessing
* Data cleaning
* Neural networks
* Job classification
* Data analysis

---

# Features

* Collects remote job postings from RemoteOK API
* Cleans and preprocesses job descriptions
* Uses NLP techniques for text preparation
* Trains a neural network using TensorFlow/Keras
* Classifies jobs into categories such as:

  * Backend
  * Frontend
  * Data
  * AI/ML
  * DevOps
  * Full Stack

---

# Technologies Used

## Python Libraries

* requests
* pandas
* numpy
* BeautifulSoup4
* scikit-learn
* TensorFlow / Keras

## Concepts

* NLP preprocessing
* Neural networks
* Text classification
* Machine learning pipelines
* Data analysis

---

# Project Structure

```bash
AI Job Market Analyzer/
│
├── scraper.py
├── prepare_data.py
├── train_model.py
├── remoteok_jobs.csv
├── cleaned_jobs.csv
├── requirements.txt
├── README.md
└── .gitignore
```

---

# Pipeline

## 1. Data Collection

Job postings are collected from the RemoteOK API.

Collected data includes:

* job title
* company
* location
* technologies/tags
* salary range
* job description
* job URL

---

## 2. Data Cleaning

The preprocessing pipeline:

* removes HTML tags
* converts text to lowercase
* removes special characters
* removes extra spaces

---

## 3. Job Classification

Jobs are automatically categorized into:

* AI/ML
* Backend
* Frontend
* Data
* DevOps
* Full Stack

---

## 4. Neural Network

The model uses:

* Embedding layer
* GlobalAveragePooling1D
* Dense layers
* Softmax output layer

Input:

* cleaned job descriptions

Output:

* predicted job category

---

# Model Performance

Current model accuracy:

```text
~77% test accuracy
```

---

# Installation

```bash
pip install -r requirements.txt
```

---

# Run Project

## Scrape jobs

```bash
python scraper.py
```

## Prepare dataset

```bash
python prepare_data.py
```

## Train neural network

```bash
python train_model.py
```

---

# Future Improvements

* Add more job sources
* Salary prediction
* Junior/Mid/Senior classification
* Skill extraction
* Dashboard visualization
* Vue.js frontend
* Recommendation system

---

# Author

Marko Aleksić
