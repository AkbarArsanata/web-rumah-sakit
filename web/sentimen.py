import pandas as pd
import matplotlib.pyplot as plt
from wordcloud import WordCloud
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import classification_report

# 1. Baca data dari Excel
# Gunakan raw string (r"...") supaya backslash tidak error
df = pd.read_excel(r"D:\data magang\analisis sentimen.xlsx")

# 2. Buat kolom sentimen berdasarkan rating
def label_sentimen(rating):
    if rating >= 4:
        return "positif"
    elif rating <= 2:
        return "negatif"
    else:
        return "netral"

df['sentimen'] = df['rating'].apply(label_sentimen)

# 3. Preprocessing sederhana (huruf kecil semua)
df['komentar'] = df['komentar'].astype(str).str.lower()

# 4. Cek distribusi rating & sentimen
print("Distribusi rating:")
print(df['rating'].value_counts())
print("\nDistribusi sentimen:")
print(df['sentimen'].value_counts())

# 5. Wordcloud untuk komentar positif & negatif
positif_text = " ".join(df[df['sentimen'] == "positif"]['komentar'])
negatif_text = " ".join(df[df['sentimen'] == "negatif"]['komentar'])

plt.figure(figsize=(12,6))

# Wordcloud positif
plt.subplot(1,2,1)
plt.imshow(WordCloud(width=800, height=400, background_color="white").generate(positif_text))
plt.title("Kata Positif")
plt.axis("off")

# Wordcloud negatif
plt.subplot(1,2,2)
plt.imshow(WordCloud(width=800, height=400, background_color="black", colormap="Reds").generate(negatif_text))
plt.title("Kata Negatif")
plt.axis("off")

plt.show()

# 6. Model Klasifikasi (Naive Bayes)
vectorizer = CountVectorizer(stop_words="indonesian")
X = vectorizer.fit_transform(df['komentar'])
y = df['sentimen']

# Hapus data netral biar fokus positif vs negatif
mask = y != "netral"
X, y = X[mask], y[mask]

# Split train-test
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

# Latih model
model = MultinomialNB()
model.fit(X_train, y_train)

# Prediksi
y_pred = model.predict(X_test)

# Evaluasi model
print("\n=== Laporan Klasifikasi ===")
print(classification_report(y_test, y_pred))
