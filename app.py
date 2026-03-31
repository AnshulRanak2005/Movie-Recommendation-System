import streamlit as st
import pickle
import requests 
def fetch_poster(movie_id):
    url = "https://api.themoviedb.org/3/movie/" + str(movie_id) + "?api_key=fdce01bbb1843adba6a04ae0cc9349a4"
    data = requests.get(url).json()
    poster_path = data['poster_path']
    full_path = "https://image.tmdb.org/t/p/w500/" + poster_path
    return full_path
# load data
movies = pickle.load(open('movies.pkl','rb'))
similarity = pickle.load(open('similarity.pkl','rb'))

# title
st.title("🎬 Movie Recommendation System")

# movie list
movie_list = movies['title'].values

selected_movie = st.selectbox(
    "Select a movie",
    movie_list
)

# recommend function
def recommend(movie):
    movie_index = movies[movies['title'] == movie].index[0]
    distances = similarity[movie_index]

    movies_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x:x[1])[1:6]

    names = []
    posters = []

    for i in movies_list:
        movie_id = movies.iloc[i[0]].movie_id
        names.append(movies.iloc[i[0]].title)
        posters.append(fetch_poster(movie_id))

    return names, posters
if st.button("Recommend"):
    names, posters = recommend(selected_movie)

    col1, col2, col3, col4, col5 = st.columns(5)

    col1.image(posters[0])
    col1.write(names[0])

    col2.image(posters[1])
    col2.write(names[1])

    col3.image(posters[2])
    col3.write(names[2])

    col4.image(posters[3])
    col4.write(names[3])

    col5.image(posters[4])
    col5.write(names[4])