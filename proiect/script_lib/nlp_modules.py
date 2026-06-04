import os
import urllib.request
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.linear_model import LogisticRegression
from sklearn.svm import LinearSVC
from sklearn.metrics import accuracy_score, precision_recall_fscore_support, confusion_matrix

class NLPPipeline:
    def __init__(self, dataset_name="SMS Spam Collection"):
        self.dataset_name = dataset_name
        self.base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "datasets"))
        
        if not os.path.exists(self.base_dir):
            os.makedirs(self.base_dir)
            
        self.vectorizer = None
        self.df = None
        self.model = None
        
        self.urls = {
            "SMS Spam Collection": "https://raw.githubusercontent.com/justmarkham/pycon-2016-tutorial/master/data/sms.tsv",
            "IMDb Movie Reviews": "https://raw.githubusercontent.com/Ankit152/IMDB-sentiment-analysis/master/IMDB-Dataset.csv",
            "Amazon Product Reviews": "https://raw.githubusercontent.com/skandavivek/Amazon-Reviews-Sentiment-Analysis/main/amazon_co-ecommerce_sample.csv"
        }

    def descarca_si_incarca_date(self):
        """ Descarcă automat setul de date dacă nu există local și îl normalizează într-un DataFrame. """
        try:
            if self.dataset_name == "SMS Spam Collection":
                cale_fisier = os.path.join(self.base_dir, "sms_spam.tsv")
                if not os.path.exists(cale_fisier):
                    urllib.request.urlretrieve(self.urls["SMS Spam Collection"], cale_fisier)
                self.df = pd.read_csv(cale_fisier, sep='\t', header=None, names=['label', 'text'])
                self.df['label_num'] = self.df['label'].map({'ham': 0, 'spam': 1})
                
            elif self.dataset_name == "IMDb Movie Reviews":
                cale_fisier = os.path.join(self.base_dir, "imdb_reviews.csv")
                if not os.path.exists(cale_fisier):
                    urllib.request.urlretrieve(self.urls["IMDb Movie Reviews"], cale_fisier)
                self.df = pd.read_csv(cale_fisier).head(8000) # Limitare pentru viteză pe desktop
                self.df['label_num'] = self.df['sentiment'].map({'negative': 0, 'positive': 1})
                self.df = self.df.rename(columns={'review': 'text'})
                
            elif self.dataset_name == "Amazon Product Reviews":
                cale_fisier = os.path.join(self.base_dir, "amazon_reviews.csv")
                if not os.path.exists(cale_fisier):
                    urllib.request.urlretrieve(self.urls["Amazon Product Reviews"], cale_fisier)
                # Dataset-ul Amazon conține o coloană review_rating (1-5)
                temp_df = pd.read_csv(cale_fisier).head(8000)
                self.df = pd.DataFrame()
                self.df['text'] = temp_df['review_text'].fillna("") + " " + temp_df['review_title'].fillna("")
                # Convertim în clasificare binară: rating > 3 înseamnă pozitiv (1), restul negativ (0)
                self.df['label_num'] = temp_df['review_rating'].apply(lambda x: 1 if x > 3 else 0)
            
            self.df = self.df.dropna(subset=['text'])
            return f"[INFO] Dataset '{self.dataset_name}' încărcat. Total linii: {len(self.df)}.\n"
        except Exception as e:
            raise RuntimeError(f"Eroare la procesarea datelor: {str(e)}")

    def antreneaza_si_evalueaza(self, model_type, test_size, max_features):
        """ Execută split-ul, vectorizarea TF-IDF, antrenarea modelului selectat și returnează metricile + matricea. """
        if self.df is None:
            self.descarca_si_incarca_date()
            
        X_train_raw, X_test_raw, y_train, y_test = train_test_split(
            self.df['text'], self.df['label_num'], test_size=test_size, random_state=42
        )
        
        # Vectorizare
        self.vectorizer = TfidfVectorizer(max_features=max_features, stop_words='english')
        X_train_tfidf = self.vectorizer.fit_transform(X_train_raw)
        X_test_tfidf = self.vectorizer.transform(X_test_raw)
        
        # Selecție Model
        if model_type == "Naive Bayes":
            self.model = MultinomialNB()
        elif model_type == "Logistic Regression":
            self.model = LogisticRegression(max_iter=1000)
        elif model_type == "SVM (Linear)":
            self.model = LinearSVC(max_iter=1000)
        else:
            raise ValueError("Model necunoscut.")
            
        # Antrenare
        self.model.fit(X_train_tfidf, y_train)
        
        # Predicție și Evaluare
        y_pred = self.model.predict(X_test_tfidf)
        
        acc = accuracy_score(y_test, y_pred)
        prec, rec, f1, _ = precision_recall_fscore_support(y_test, y_pred, average='binary')
        cm = confusion_matrix(y_test, y_pred)
        
        metrici = {
            "Accuracy": acc,
            "Precision": prec,
            "Recall": rec,
            "F1-Score": f1,
            "Confusion_Matrix": cm
        }
        return metrici

    def prezice_text_singur(self, text):
        """ Clasifică un text individual primit în timp real din interfață. """
        if self.model is None or self.vectorizer is None:
            raise ValueError("Modelul nu este antrenat încă.")
        vector = self.vectorizer.transform([text])
        pred = self.model.predict(vector)[0]
        
        # Etichete prietenoase în funcție de context
        if self.dataset_name == "SMS Spam Collection":
            return "SPAM 🚨" if pred == 1 else "HAM (Legitim) ✅"
        else:
            return "POZITIV (Sentiment Bun) 😊" if pred == 1 else "NEGATIV (Sentiment Critic) 😡"