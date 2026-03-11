import requests

API_TOKEN = "eyJhbGciOiJIUzI1NiJ9.eyJhdWQiOiJhZGY1ZjU5ZGZjNzk1ZjgxNmUxYzM0NmFjYjZiNjVkNiIsIm5iZiI6MTc1MjU5Nzk4MS41LCJzdWIiOiI2ODc2ODVkZDdjYzI4MmQwODQ3MzMzODMiLCJzY29wZXMiOlsiYXBpX3JlYWQiXSwidmVyc2lvbiI6MX0.HMc5GqxsiBbX3uBX_IqCvEQoKPqgvrl3d5rEEXSEKlY"  # <-- wklej swój prawdziwy token
HEADERS = {
    "Authorization": f"Bearer {API_TOKEN}"
}


def get_popular_movies():
    endpoint = "https://api.themoviedb.org/3/movie/popular"
    response = requests.get(endpoint, headers=HEADERS)
    return response.json()


def get_movies(how_many):
    data = get_popular_movies()
    return data["results"][:how_many]


def get_poster_url(poster_api_path, size="w342"):
    base_url = "https://image.tmdb.org/t/p/"
    return f"{base_url}{size}/{poster_api_path}"


def get_single_movie(movie_id):
    endpoint = f"https://api.themoviedb.org/3/movie/{movie_id}"
    response = requests.get(endpoint, headers=HEADERS)
    return response.json()


def get_single_movie_cast(movie_id):
    endpoint = f"https://api.themoviedb.org/3/movie/{movie_id}/credits"
    response = requests.get(endpoint, headers=HEADERS)
    return response.json()["cast"][:8]
