import streamlit as st
import pickle

def recommend(movie):
    movie_idx = movies_list[movies_list['title'] == movie].index[0]
    distances = sim_mat[movie_idx]
    list_of_movies = sorted(list(enumerate(distances)), reverse=True, key=lambda x:x[1])[1:6]
    
    recommended_movies = []
    for i in list_of_movies:
        recommended_movies.append(movies_list.iloc[i[0]].title)
    return recommended_movies

# 'movies_list' contains the new_movies_df from the ipynb notebook.
movies_list = pickle.load(open('movies.pkl', 'rb'))
movies_titles = movies_list['title'].values

# 'sim_mat' contains the similarity_matrix from the ipynb notebook.
sim_mat = pickle.load(open('similarity_matrix.pkl', 'rb'))

st.title('Movie Recommender System')

selected_movie = st.selectbox(
    'Search your Movie',
    movies_titles
)

if st.button('Recommend Movies'):
    recommended_movies = recommend(selected_movie)
    for i in recommended_movies:
        st.write(i)