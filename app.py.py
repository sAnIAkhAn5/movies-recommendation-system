import pickle
import streamlit as st
import requests
import numpy as np

# Load files
movies = pickle.load(open('movies.pkl', 'rb'))
similarity_int8 = pickle.load(open('similarity_int8.pkl', 'rb'))
similarity = similarity_int8.astype(np.float32) / 127

def fetch_poster(movie_id):
    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key=8265bd1679663a7ea12ac168da84d2e8&language=en-US"
    try:
        data = requests.get(url).json()
        return f"https://image.tmdb.org/t/p/w500/{data['poster_path']}"
    except:
        return "https://via.placeholder.com/500"

def recommend(movie):
    idx = movies[movies['title'] == movie].index[0]
    distances = sorted(list(enumerate(similarity[idx])), reverse=True, key=lambda x: x[1])
    names, posters = [], []
    for i in distances[1:6]:
        names.append(movies.iloc[i[0]].title)
        posters.append(fetch_poster(movies.iloc[i[0]].movie_id))
    return names, posters

st.title("Movie Recommender")
selected = st.selectbox("Select Movie", movies['title'].values)

if st.button("Recommend"):
    names, posters = recommend(selected)
    cols = st.columns(5)
    for i, col in enumerate(cols):
        with col:
            st.write(names[i])
            st.image(posters[i])
