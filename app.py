import pickle
import streamlit as st
import requests

def fetch_poster(movie_id):
    url = "https://api.themoviedb.org/3/movie/600?api_key=8265bd1679663a7ea12ac168da84d2e8&language=en-US"
    data = requests.get(url)
    data = data.json()
    poster_path = data['poster_path']
    full_path = "http://image.tmdb.org/t/p/w500" + poster_path

    return full_path

def recomend(movie):
    index = movies[movies['title']==movie].index[0]
    distances = sorted(list(enumerate(similarity[index])),reverse=True, key = lambda x: x[1])
    recomended_movies_name =[]
    recomended_movies_poster=[]
    for i in distances[1:6]:
        movie_id = movies.iloc[i[0]].movie_id
        recomended_movies_poster.append(fetch_poster(movie_id))
        recomended_movies_name.append(movies.iloc[i[0]].title)
    return recomended_movies_name, recomended_movies_poster

st.header("movies recomendetion system")
movies = pickle.load(open('movie_list.pkl','rb'))
similarity = pickle.load(open('sml.pkl','rb'))

movie_list = movies['title'].values
selected_movie = st.selectbox(
    'type or select a movies to get recomendation',
    movie_list
)

if st.button('show recomendation'):
    recomended_movies_name , recomended_movies_poster = recomend(selected_movie)