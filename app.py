# # This is a sample Python script.
#
# # Press Ctrl+F5 to execute it or replace it with your code.
# # Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.
#
#
# def print_hi(name):
#     # Use a breakpoint in the code line below to debug your script.
#     print(f'Hi, {name}')  # Press F9 to toggle the breakpoint.
#
#
# # Press the green button in the gutter to run the script.
# if __name__ == '__main__':
#     print_hi('PyCharm')
#
# # See PyCharm help at https://www.jetbrains.com/help/pycharm/

#
# import streamlit as st
# import pickle
# import pandas as pd
# import requests
#
# def fetch_poster(movie_id):
#     response = requests.get(
#         "https://api.themoviedb.org/3/movie/{}?api_key=8265bd1679663a7ea12ac168da84d2e8&language=en-US".format(movie_id)
#     )
#
#     # response=requests.get('https://api.themoviedb.org/3/movie/{}?api_key=8265bd1679663a7ea12ac168da84d2e8&language=en-us')
#     data=response.json()
#     # st.text(data)
#     # st.text("https://api.themoviedb.org/3/movie/{}?api_key=8265bd1679663a7ea12ac168da84d2e8&language=en-US".format(movie_id))
#     return "https://image.tmdb.org/t/p/w500/"+ data['poster_path']
#
#
#
#
# # fetch poster the poster is called by api the req is uster to  fetch the api data
#
#
# def recommend(movie):
#     movie_index=movies[movies['title']==movie].index[0]
#     distances=similarity[movie_index]
#     movies_list=sorted(list(enumerate(distances)),reverse=True,key=lambda x: x[1])[1:6]
#     recommended_movies=[]
#     recommended_movies_posters=[]
#     for i in movies_list:
#         movie_id=movies.iloc[i[0]].movie_id
#         # detch poster from api
#
#         recommended_movies.append(movies.iloc[i[0]].title)
#         # fetch poster from api
#         recommended_movies_posters.append(fetch_poster(movie_id))
#     return recommended_movies,recommended_movies_posters
#
#
# movies_dict=pickle.load(open('movies_dict.pkl','rb'))
#
# movies=pd.DataFrame(movies_dict)
# similarity=pickle.load(open('similarity.pkl','rb'))
# st.title('Movie Recommendation System')
#
# selected_movie_name = st.selectbox(
#     'How Would You Like To Be Connected?',
# movies['title'].values
# )
# if st.button('Recommend'):
#     names, posters = recommend(selected_movie_name)
#
#     col1, col2, col3, col4, col5 = st.columns(5)
#
#     with col1:
#         st.header(names[0])
#         st.image(posters[0])
#     with col2:
#         st.header(names[1])
#         st.image(posters[1])
#     with col3:
#         st.header(names[2])
#         st.image(posters[2])
#     with col4:
#         st.header(names[3])
#         st.image(posters[3])
#     with col5:
#         st.header(names[4])
#         st.image(posters[4])

# with col2:
#     st.header('Movie Recommendation System')
#     st.image(posters[0])
# with col3:
#     st.header('Movie Recommendation System')
#     st.image(posters[1])
#
# import streamlit as st
# import pickle
# import pandas as pd
# import requests
# import time
# from urllib.parse import quote
#
# # ================= CONFIG =================
# API_KEY = "8265bd1679663a7ea12ac168da84d2e8"
# IMAGE_BASE = "https://image.tmdb.org/t/p/w500"
#
# # ✅ VERY RELIABLE placeholder (always loads)
# PLACEHOLDER_POSTER = "https://picsum.photos/500/750"
#
#
# # ================= POSTER FETCH =================
# @st.cache_data(show_spinner=False)
# def fetch_poster(movie_id, movie_title):
#     # ---- Try by TMDB ID ----
#     try:
#         url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key={API_KEY}"
#         r = requests.get(url, timeout=5)
#         if r.status_code == 200:
#             data = r.json()
#             if data.get("poster_path"):
#                 return IMAGE_BASE + data["poster_path"]
#     except:
#         pass
#
#     # ---- Fallback: search by title ----
#     try:
#         query = quote(movie_title)
#         url = f"https://api.themoviedb.org/3/search/movie?api_key={API_KEY}&query={query}"
#         r = requests.get(url, timeout=5)
#         data = r.json()
#
#         for item in data.get("results", []):
#             if item.get("poster_path"):
#                 return IMAGE_BASE + item["poster_path"]
#     except:
#         pass
#
#     # ---- FINAL GUARANTEED FALLBACK ----
#     return PLACEHOLDER_POSTER
#
#
# # ================= RECOMMENDATION =================
# def recommend(movie):
#     idx = movies[movies["title"] == movie].index
#     if len(idx) == 0:
#         return [], []
#
#     movie_index = idx[0]
#     distances = similarity[movie_index]
#
#     movies_list = sorted(
#         list(enumerate(distances)),
#         reverse=True,
#         key=lambda x: x[1]
#     )[1:6]
#
#     names, posters = [], []
#
#     for i in movies_list:
#         time.sleep(0.2)  # avoid TMDB blocking
#         row = movies.iloc[i[0]]
#         names.append(row.title)
#         posters.append(fetch_poster(row.movie_id, row.title))
#
#     return names, posters
#
#
# # ================= LOAD DATA =================
# movies_dict = pickle.load(open("movies_dict.pkl", "rb"))
# movies = pd.DataFrame(movies_dict)
# similarity = pickle.load(open("similarity.pkl", "rb"))
#
# # ================= UI =================
# st.title("🎬 Movie Recommendation System")
#
# selected_movie = st.selectbox(
#     "Select a movie",
#     movies["title"].values
# )
#
# if st.button("Recommend"):
#     names, posters = recommend(selected_movie)
#
#     cols = st.columns(5)
#     for i in range(5):
#         with cols[i]:
#             st.subheader(names[i])
#             st.image(posters[i], use_container_width=True)


#
# import streamlit as st
# import pickle
# import pandas as pd
# import requests
#
# # ================= CONFIG =================
# API_KEY = "8265bd1679663a7ea12ac168da84d2e8"   # your TMDB API key
# IMAGE_BASE = "https://image.tmdb.org/t/p/w500"
# PLACEHOLDER_POSTER = "https://via.placeholder.com/500x750?text=No+Poster"
#
# # ================= POSTER FETCH (GUARANTEED) =================
# @st.cache_data(show_spinner=False)
# def fetch_poster(movie_id, movie_title):
#     try:
#         # ---- 1. Try fetching by TMDB movie_id ----
#         url = f"https://api.themoviedb.org/3/movie/{movie_id}"
#         r = requests.get(url, params={"api_key": API_KEY}, timeout=5)
#
#         if r.status_code == 200:
#             data = r.json()
#             if data.get("poster_path"):
#                 return IMAGE_BASE + data["poster_path"]
#
#         # ---- 2. Fallback: search by movie title ----
#         search_url = "https://api.themoviedb.org/3/search/movie"
#         r = requests.get(
#             search_url,
#             params={
#                 "api_key": API_KEY,
#                 "query": movie_title
#             },
#             timeout=5
#         )
#
#         if r.status_code == 200:
#             results = r.json().get("results")
#             if results and results[0].get("poster_path"):
#                 return IMAGE_BASE + results[0]["poster_path"]
#
#         # ---- 3. Final fallback ----
#         return PLACEHOLDER_POSTER
#
#     except Exception:
#         return PLACEHOLDER_POSTER
#
#
# # ================= RECOMMENDATION LOGIC =================
# def recommend(movie):
#     movie_index = movies[movies['title'] == movie].index[0]
#     distances = similarity[movie_index]
#
#     movies_list = sorted(
#         list(enumerate(distances)),
#         reverse=True,
#         key=lambda x: x[1]
#     )[1:6]
#
#     recommended_movies = []
#     recommended_movies_posters = []
#
#     for i in movies_list:
#         movie_id = movies.iloc[i[0]].movie_id
#         title = movies.iloc[i[0]].title
#
#         recommended_movies.append(title)
#         recommended_movies_posters.append(
#             fetch_poster(movie_id, title)
#         )
#
#     return recommended_movies, recommended_movies_posters
#
#
# # ================= LOAD DATA =================
# movies_dict = pickle.load(open("movies_dict.pkl", "rb"))
# movies = pd.DataFrame(movies_dict)
# similarity = pickle.load(open("similarity.pkl", "rb"))
#
# # ================= STREAMLIT UI =================
# st.set_page_config(page_title="Movie Recommender", layout="wide")
# st.title("🎬 Movie Recommendation System")
#
# selected_movie_name = st.selectbox(
#     "Select a movie",
#     movies["title"].values
# )
#
# if st.button("Recommend"):
#     names, posters = recommend(selected_movie_name)
#
#     cols = st.columns(5)
#     for i in range(5):
#         with cols[i]:
#             st.image(posters[i])
#             st.markdown(
#                 f"<p style='text-align:center;font-weight:600'>{names[i]}</p>",
#                 unsafe_allow_html=True
#             )


import streamlit as st
import pickle
import pandas as pd
import requests
import time

API_KEY = "8265bd1679663a7ea12ac168da84d2e8"
IMAGE_BASE = "https://image.tmdb.org/t/p/w500"
PLACEHOLDER_POSTER = "https://via.placeholder.com/300x450?text=No+Poster"

@st.cache_data(show_spinner=False)
def fetch_poster(movie_id, movie_title):
    for _ in range(3):  # 🔁 retry 3 times
        try:
            # Try by ID
            r = requests.get(
                f"https://api.themoviedb.org/3/movie/{movie_id}",
                params={"api_key": API_KEY},
                timeout=5
            )
            if r.status_code == 200:
                data = r.json()
                if data.get("poster_path"):
                    return IMAGE_BASE + data["poster_path"]

            # Fallback: search by title
            r = requests.get(
                "https://api.themoviedb.org/3/search/movie",
                params={"api_key": API_KEY, "query": movie_title},
                timeout=5
            )
            if r.status_code == 200:
                results = r.json().get("results")
                if results:
                    for movie in results:
                        if movie.get("poster_path"):
                            return IMAGE_BASE + movie["poster_path"]

        except:
            time.sleep(0.3)

    return PLACEHOLDER_POSTER


def recommend(movie):
    idx = movies[movies["title"] == movie].index[0]
    distances = similarity[idx]

    recs = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    names, posters = [], []
    for i in recs:
        title = movies.iloc[i[0]].title
        movie_id = movies.iloc[i[0]].movie_id
        names.append(title)
        posters.append(fetch_poster(movie_id, title))

    return names, posters


movies = pd.DataFrame(pickle.load(open("movies_dict.pkl", "rb")))
similarity = pickle.load(open("similarity.pkl", "rb"))

st.set_page_config(page_title="Movie Recommender", layout="wide")
st.markdown(
    "<h1 style='text-align: center;'>🎬 Movie Recommendation System</h1>",
    unsafe_allow_html=True
)

selected = st.selectbox("Select a movie", movies["title"].values)

if st.button("Recommend"):
    names, posters = recommend(selected)
    cols = st.columns(5)
    for i in range(5):
        with cols[i]:
            st.image(posters[i], width=400)
            st.caption(names[i])
