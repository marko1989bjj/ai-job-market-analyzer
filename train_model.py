import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder

from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, Embedding, GlobalAveragePooling1D
from tensorflow.keras.preprocessing.text import Tokenizer
from tensorflow.keras.preprocessing.sequence import pad_sequences
from tensorflow.keras.utils import to_categorical


# 1. Učitavanje pripremljenih podataka
df = pd.read_csv("cleaned_jobs.csv")

texts = df["clean_description"].astype(str).values
labels = df["category"].values


# 2. Pretvaranje kategorija u brojeve
label_encoder = LabelEncoder()
encoded_labels = label_encoder.fit_transform(labels)

num_classes = len(label_encoder.classes_)
y = to_categorical(encoded_labels, num_classes=num_classes)


# 3. Tokenizacija teksta
max_words = 10000
max_len = 300

tokenizer = Tokenizer(num_words=max_words, oov_token="<OOV>")
tokenizer.fit_on_texts(texts)

sequences = tokenizer.texts_to_sequences(texts)
X = pad_sequences(
    sequences,
    maxlen=max_len,
    padding="post",
    truncating="post"
)


# 4. Podjela na train i test skup
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)


# 5. Izrada neuronske mreže
model = Sequential()

model.add(Embedding(input_dim=max_words, output_dim=64))
model.add(GlobalAveragePooling1D())

model.add(Dense(64, activation="relu"))
model.add(Dense(32, activation="relu"))

model.add(Dense(num_classes, activation="softmax"))


# 6. Compile modela
model.compile(
    optimizer="adam",
    loss="categorical_crossentropy",
    metrics=["accuracy"]
)


# 7. Treniranje modela
history = model.fit(
    X_train,
    y_train,
    epochs=10,
    batch_size=32,
    validation_split=0.2
)


# 8. Evaluacija modela
loss, accuracy = model.evaluate(X_test, y_test)

print("Test loss:", loss)
print("Test accuracy:", accuracy)


# 9. Ispis kategorija
print("\nKategorije modela:")
for index, category in enumerate(label_encoder.classes_):
    print(index, "->", category)


# 10. Spremanje modela
model.save("job_classifier_model.keras")

print("\nModel spremljen kao job_classifier_model.keras")