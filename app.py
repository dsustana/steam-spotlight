import pandas as pd
import streamlit as st

st.title("Steam Spotlight")
st.write("Compare a Strategy game's average playtime with its peers.")
games = pd.read_csv("steam_games (1).csv")

class GenreGroup:
    def __init__(self, games, genre):
        self.genre = genre
        self.games = games[games["genres"].apply(self.has_genre)]

    def has_genre(self, genres):
        return type(genres) == str and self.genre in genres.split(", ")

    def compare_playtime(self):
        results = self.games[["name", "avg_playtime_hours"]].copy()
        results["genre"] = self.genre
        peer_count = len(results) - 1
        results["peer_games"] = peer_count

        if peer_count > 0:
            hours = results["avg_playtime_hours"]
            peer_averages = (hours.sum() - hours) / peer_count
            results["peer_avg_hours"] = peer_averages.round(1)
            results["hours_vs_peers"] = (hours - peer_averages).round(1)
        else:
            results["peer_avg_hours"] = None
            results["hours_vs_peers"] = None

        return results


strategy_games = GenreGroup(games, "Strategy")
playtime_results = strategy_games.compare_playtime()

game = st.selectbox("Choose a Strategy game", playtime_results["name"].unique())
selected = playtime_results[playtime_results["name"] == game]

st.dataframe(selected, hide_index=True)
st.caption("Hours vs. peers shows how many hours above or below the other Strategy games' average this game falls.")
