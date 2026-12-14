# 🎬 Movie Recommender System

A **Content-Based Movie Recommendation System** that recommends movies similar to a selected movie using movie metadata, **TF-IDF**, and **Cosine Similarity**.

The project also includes a **Streamlit web application** that allows users to select a movie and view recommended movies with their TMDB posters.

## 🚀 Features

- Content-based movie recommendation
- Uses movie metadata:
  - Overview
  - Genres
  - Keywords
  - Top 3 cast members
  - Director
- Text preprocessing and stemming
- TF-IDF feature extraction
- Cosine similarity for finding similar movies
- Streamlit interface
- TMDB API integration for movie posters
- Saved model artifacts using Joblib

## 🛠️ Tech Stack

- Python
- Pandas
- NumPy
- Scikit-learn
- NLTK
- Matplotlib
- Seaborn
- Joblib
- Streamlit
- TMDB API

## 📊 Dataset

The project uses the **TMDB 5000 Movies & Credits** dataset.

It contains movie information such as:

- Movie title
- Genres
- Keywords
- Overview
- Cast
- Crew
- Movie ID

## 🔄 Project Workflow

```text
TMDB Movies + Credits
          ↓
     Merge datasets
          ↓
     Data Cleaning
          ↓
    Feature Engineering
          ↓
   Create Movie Tags
          ↓
       TF-IDF
          ↓
 Cosine Similarity Matrix
          ↓
 Recommendation Function
          ↓
    Streamlit Application
```

## 🧹 Data Preprocessing

The following preprocessing steps are performed:

1. Merge the movies and credits datasets.
2. Select relevant movie metadata.
3. Remove missing values.
4. Extract genre and keyword names.
5. Extract the top 3 cast members.
6. Extract the director.
7. Combine the overview, genres, keywords, cast, and director into a single `tags` feature.
8. Convert text to lowercase.
9. Apply Porter stemming.

The resulting structure is:

```text
id | title | tags
```

## 🧠 Recommendation Approach

### 1. TF-IDF

The combined movie metadata is converted into numerical vectors using:

```python
TfidfVectorizer(
    max_features=5000,
    stop_words="english"
)
```

TF-IDF gives higher importance to words that are informative for a movie while reducing the importance of common words.

### 2. Cosine Similarity

Cosine similarity is calculated between all movie vectors.

Movies with higher similarity scores are considered more similar.

```python
similarity = cosine_similarity(vectors)
```

### 3. Recommendation

When a movie is selected:

```text
Selected Movie
      ↓
Find movie index
      ↓
Get similarity scores
      ↓
Sort by similarity
      ↓
Return top 5 movies
```

For example:

```python
recommend("Superman")
```

returns movies with similar metadata to the selected movie.

## 📈 Evaluation

Since this is a **content-based recommender** and the dataset does not contain user preference/rating interactions, evaluation is based on recommendation relevance rather than rating prediction.

A small manually curated evaluation set can be used with **Precision@K** to measure how many of the recommended movies are considered relevant.

Example:

```text
Precision@5 = Relevant Recommendations / 5
```

The project also demonstrates qualitative recommendations by checking whether movies returned for a given title are semantically similar.

## 💾 Saved Artifacts

The following files are generated for deployment:

```text
models/
├── similarity.pkl
└── movie_list.pkl
```

### `similarity.pkl`

Contains the precomputed movie-to-movie cosine similarity matrix.

### `movie_list.pkl`

Contains the movie IDs and titles required by the recommendation application.

## 🌐 Streamlit Application

The Streamlit application provides:

1. Movie selection from a dropdown.
2. Recommendation generation.
3. Display of recommended movie titles.
4. Movie posters fetched through the TMDB API.

Run the application with:

```bash
streamlit run app.py
```

## 🔑 TMDB API

The application uses the TMDB API to retrieve movie poster images.

Create a `.env` file:

```text
API_KEY=your_tmdb_api_key
```

The API key should **not** be committed to GitHub.

For deployment, store the API key using the deployment platform's secret-management system.

## 📁 Project Structure

```text
movie-recommender/
│
├── app.py
│
├── data/
│   ├── tmdb_5000_movies.csv
│   ├── tmdb_5000_credits.csv
│   └── data.csv
│
├── models/
│   ├── similarity.pkl
│   └── movie_list.pkl
│
├── notebook/
│   └── recommendation.ipynb
│
├── requirements.txt
├── .env
└── README.md
```

## ▶️ Installation

Clone the repository:

```bash
git clone <your-repository-url>
cd movie-recommender
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create your `.env` file:

```text
API_KEY=your_tmdb_api_key
```

Run the application:

```bash
streamlit run app.py
```

## 🔮 Future Improvements

Possible improvements include:

- Add user-based personalization
- Add collaborative filtering
- Build a hybrid recommendation system
- Improve recommendation evaluation using user interaction data
- Add movie search instead of only a dropdown
- Deploy the application online

## 👨‍💻 Project Summary

This project demonstrates an end-to-end **content-based recommendation system**, covering data preprocessing, feature engineering, NLP-based text representation, similarity-based recommendation, model serialization, API integration, and Streamlit deployment.
