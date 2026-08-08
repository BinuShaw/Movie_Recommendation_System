import streamlit as st
import nltk
import pandas as pd
import sklearn

import pickle
import joblib

st.title("Movie Recommendation System")

with open("movies.pickle", "rb") as m:
    movies = pickle.load(m)
    
similarities = joblib.load("similarities.joblib", 'rb')
    
movie_name = movies['title'].values

def recommend(movie):
    recommend_movies = []
    movie_index = movies[movies['title'] == movie].index[0]
    
    recommendations = similarities[movie_index]
    
    movie_list = sorted(enumerate(recommendations), reverse=True, key=lambda x: x[1])[1:6]
    
    for i in movie_list:
        recommend_movies.append(movies.iloc[i[0]].title)
    return recommend_movies


movie = st.selectbox("Enter Movie Name", movie_name)

if st.button("Recommend"):
    r = recommend(movie)
    st.write("Recommended Movies are:")
    
    for i in r:
        st.write(i)

    