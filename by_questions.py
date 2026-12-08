import math

import pandas as pd

from by_attributes import DATA_DIR, Movies, movies

movie_list = Movies(movies).list

TAGS = [
    "Thriller", "War", "Action", "Western", "Comedy", "Fantasy",
    "Foreign", "Family", "TV Movie", "Science Fiction", "Documentary",
    "Crime", "Animation", "Romance", "Horror", "Music", "Drama",
    "Adventure", "Mystery",
]



class Question:
    def __init__(self, question, answers, weights):
        self.question = question
        self.answers = answers
        self.weights = weights


QUESTION_WEIGHTS = [
    [
        {'Crime': 1, 'Mystery': 0.9, 'Thriller': 0.7},
        {'Fantasy': 1, 'Horror': 0.6, 'Mystery': 0.5},
        {'Drama': 0.8, 'Documentary': 0.5, 'Foreign': 0.4},
    ],
    [
        {'War': 1, 'Action': 0.7, 'Drama': 0.6},
        {'Thriller': 1, 'Horror': 0.7, 'Mystery': 0.6},
        {'Science Fiction': 1, 'Thriller': 0.7, 'Drama': 0.5},
    ],
    [
        {'Comedy': 1, 'Family': 0.3},
        {'Adventure': 1, 'Fantasy': 0.8, 'Action': 0.6},
        {'Romance': 1, 'Drama': 0.8},
    ],
    [
        {'Mystery': 1, 'Crime': 0.8, 'Drama': 0.5},
        {'War': 0.9, 'Action': 0.9, 'Drama': 0.7},
        {'Fantasy': 0.9, 'Adventure': 0.8, 'Family': 0.3},
    ],
    [
        {'Foreign': 1, 'Drama': 0.5, 'Documentary': 0.4},
        {'Science Fiction': 1, 'Adventure': 0.8, 'Fantasy': 0.5},
        {'Western': 1, 'Action': 0.7, 'Drama': 0.5},
    ],
    [
        {'Comedy': 1},
        {'Horror': 1, 'Thriller': 0.8, 'Mystery': 0.4},
        {'Drama': 1, 'Romance': 0.5, 'War': 0.3},
    ],
    [
        {'Horror': 0.9, 'Mystery': 0.9, 'Thriller': 0.7},
        {'Adventure': 1, 'Fantasy': 0.7, 'Action': 0.5},
        {'Drama': 0.8, 'Mystery': 0.7, 'Crime': 0.5},
    ],
    [
        {'Drama': 1, 'Romance': 0.6, 'Crime': 0.4},
        {'Action': 0.9, 'Thriller': 0.9, 'Crime': 0.7},
        {'Science Fiction': 1, 'Thriller': 0.7, 'Drama': 0.5},
    ],
    [
        {'Animation': 1, 'Comedy': 0.7, 'Family': 0.7, 'Fantasy': 0.4},
        {'Documentary': 1},
        {'Adventure': 0.8, 'Family': 0.8, 'Comedy': 0.5},
    ],
    [
        {'Romance': 1, 'Drama': 0.8},
        {'Horror': 0.7, 'Thriller': 0.7, 'Action': 0.6, 'Drama': 0.5},
        {'Drama': 0.9, 'Mystery': 0.8, 'Crime': 0.5},
    ],
    [
        {'Western': 0.9, 'Crime': 0.8, 'Action': 0.5},
        {'Science Fiction': 0.9, 'Mystery': 0.6, 'Drama': 0.4},
        {'Family': 1, 'Comedy': 0.8, 'Drama': 0.4},
    ],
    [
        {'Family': 1, 'Fantasy': 0.8, 'Adventure': 0.8},
        {'Comedy': 1, 'Family': 0.6},
        {'Animation': 1, 'Fantasy': 0.7, 'Adventure': 0.6},
    ],
    [
        {'Mystery': 1, 'Thriller': 0.8, 'Crime': 0.7},
        {'Horror': 1, 'Mystery': 0.8, 'Fantasy': 0.4},
        {'Science Fiction': 1, 'Mystery': 0.8, 'Adventure': 0.5},
    ],
    [
        {'Music': 1, 'Drama': 0.6, 'Romance': 0.5},
        {'War': 0.8, 'Action': 0.8, 'Music': 0.7},
        {'Music': 0.8, 'Comedy': 0.9},
    ],
    [
        {'Fantasy': 1, 'Adventure': 0.8, 'Animation': 0.3},
        {'Science Fiction': 1, 'Thriller': 0.8, 'Drama': 0.5},
        {'Drama': 0.9, 'Foreign': 0.4, 'Mystery': 0.4},
    ],
    [
        {'War': 1, 'Drama': 0.8, 'Action': 0.6},
        {'Western': 0.9, 'Adventure': 0.8, 'Drama': 0.5},
        {'Documentary': 1, 'Drama': 0.6, 'Foreign': 0.5},
    ],
    [
        {'Mystery': 0.9, 'Thriller': 1, 'Drama': 0.5},
        {'Horror': 1, 'Thriller': 0.8},
        {'Action': 1, 'War': 0.7, 'Western': 0.4},
    ],
    [
        {'Romance': 1, 'Drama': 0.8},
        {'Romance': 0.9, 'Fantasy': 0.8, 'Drama': 0.6},
        {'Romance': 0.8, 'Comedy': 0.9},
    ],
    [
        {'Documentary': 1, 'Drama': 0.5},
        {'War': 0.9, 'Drama': 1, 'Foreign': 0.5},
        {'Science Fiction': 1, 'Drama': 0.7, 'Mystery': 0.4},
    ],
    [
        {'Mystery': 1, 'Crime': 0.8, 'Thriller': 0.8},
        {'Comedy': 1, 'Family': 0.5, 'Romance': 0.3},
        {'Horror': 1, 'Thriller': 0.8, 'Mystery': 0.6},
    ],
]

questions_data = pd.read_csv(
    DATA_DIR / "questions.csv",
    dtype=str,
    keep_default_na=False,
).to_dict("records")

QUESTIONS = [
    Question(
        row["question"],
        [row["answer_1"], row["answer_2"], row["answer_3"]],
        QUESTION_WEIGHTS[index],
    )
    for index, row in enumerate(questions_data)
]

def ask_get():
    responses = []
    for i in range(len(QUESTIONS)):
        print()
        print(str(i+1) + ". " + QUESTIONS[i].question)
        for j in range(0,3):
            print("  " + str(j+1) + " - " + QUESTIONS[i].answers[j])
        response = input("Votre choix : ")
        while response not in ["1", "2", "3"]:
            print()
            print("Mauvaise saisie. Répondez par 1, 2 ou 3.")
            response = input("Votre choix : ")
        responses.append(int(response))
    return responses




def responses_to_weight_dict(responses):
    responses_weights_dict = {}
    for i in range(len(responses)):
        r_weights = QUESTIONS[i].weights[responses[i]-1]
        for key, value in r_weights.items():
            if key not in responses_weights_dict.keys():
                responses_weights_dict[key] = [value]
            else:
                responses_weights_dict[key].append(value)

    return responses_weights_dict


def user_vector(answers:dict, tau=2.0):
    """Construit un vecteur utilisateur normalisé entre 0 et 1.

    Le score combine :
      - la moyenne des valeurs du tag ;
      - le nombre d'observations du tag.

    tau contrôle l'influence du nombre d'observations.
    Plus tau est petit, plus quelques observations suffisent à obtenir
    une confiance élevée.
    """
    raw_scores = {}

    for tag in TAGS:
        values = answers.get(tag, [])

        if not values:
            raw_scores[tag] = 0.0
            continue # On passe à l'itération suivante de la boucle for sans terminer les calculs de l'itération actuelle.

        average = sum(values) / len(values)

        # La confiance augmente avec le nombre de réponses.
        confidence = 1.0 - math.exp(-len(values) / tau)
        score = average * confidence

        raw_scores[tag] = score

    # Normalisation : le meilleur tag vaut 1.0.
    maximum = max(raw_scores.values())

    profile = {tag: round(score / maximum, 4) for tag, score in raw_scores.items()}

    return profile
        

def ask_user():
    return user_vector(responses_to_weight_dict(ask_get()))



movies_list = Movies(movies)
def movies_vectors():
    movies_tags = {}
    for film in movies_list.list:
        movies_tags[film.title] = {}
        for tag in film.genres:
            movies_tags[film.title][tag] = 1
    
    return movies_tags





def knn_movies(movies_vectors, user_vector, k=10):
    distances = {}

    for movie_name, movie_vector in movies_vectors.items():
        distance = 0.0

        for tag, user_score in user_vector.items():
            movie_score = movie_vector.get(tag, 0.0)

            distance += (user_score - movie_score) ** 2

        distances[movie_name] = math.sqrt(distance)

    return pd.Series(distances, dtype=float).nsmallest(k).to_dict()




def display_best():
    mv = movies_vectors()
    au = ask_user()
    print()
    print("Les films qui vous correspondent le mieux :")
    for film in knn_movies(mv, au).keys():
        print(film)
    print()
    print("Si vous voulez avoir des informations sur un film, tapez son titre. Sinon, appuyez sur Enter pour quitter.")

    user_input = input("Votre réponse : ")
    
    while user_input != "":
        found = False
        for movie in movie_list:
            if movie.title.lower() == user_input.lower():
                found = True
                break
        if found:
            print()
            print(movie.title)
            print("Genres : " + ", ".join(movie.genres))
            print("Réalisateurs : " + ", ".join(movie.directors))
            print("Année de sortie : " + str(movie.release_year))
            print("Durée : " + str(movie.runtime) + " minutes")
            print("Vote moyen : " + str(movie.vote_average))
        else:
            print()
            print("Film non trouvé. Veuillez vérifier l'orthographe ou appuyez sur Enter pour quitter.")
        user_input = input("Votre réponse : ")
