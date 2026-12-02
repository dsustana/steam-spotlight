# Steam Spotlight

[Open the live Steam Spotlight app](https://dsustana-steam-spotlight-app-hjswbc.streamlit.app/)

My app helps Steam’s store team decide which titles it should feature on the website landing page by analyzing the critic reviews, required age, and average playtime hours of each title.

> A course project for **MIST 4600: Computer Programming in Business** at the University of Georgia's Terry College of Business (Fall 2026).

## Problem

Steam’s store team needs to decide which games to feature on the website’s landing page. Comparing titles consistently is difficult when critic feedback, playtime within each genre, and age suitability must be evaluated separately. The team also needs to consider whether featured games are appropriate for users whose ages have not been verified.

## What it does

My app answers three questions:

1. **Critic reviews:** What do critics say about the game? An LLM is used to evaluate the review contents.
2. **Playtime:** How long do users typically spend on each game compared with other games in the same genre?
3. **Age suitability:** Is the game family-friendly enough to feature to users whose ages have not been verified? Games with a required-age value of 0 will be flagged for further review.

## Data

The [Steam Games Dataset](https://www.kaggle.com/datasets/artermiloff/steam-games-dataset) on Kaggle, collected in March 2025. The dataset is shared under the MIT License by its creator, artermiloff. This repo uses `steam_games.csv`, a smaller file made for the course: the 1,000 games with the most reviews.

## Built with

- Python and pandas, in Google Colab
- Google Gemini API

## How to run it

1. Download 'steam_games (1).csv' from the Steam Spotlight repository.
2. Rename the file to 'steam_games.csv'.
3. Upload the file to the 'My Drive' section of your personal Google Drive account.
4. Open 'steam_spotlight.ipyb' in Google Colab.
5. In the 'Secrets' menu, add a Google Gemini API key called 'GOOGLE_API_KEY' and enable Notebook access.
6. Select Runtime -> Run all and authorize access to your Google Drive account if requested.

## Example output

Critic quotes for Dota 2
“A modern multiplayer masterpiece.” 9.5/10 – Destructoid “Once you start to learn its secrets, there’s a wild and exciting variety of play here that’s unmatched, even by its peers.” 9.4/10 – IGN “Dota 2 is possibly the only competitive free-to-play game that is totally uncompromised by its business model.” 90/100 – PC Gamer
Review summary: Critics praise Dota 2 as a modern multiplayer masterpiece featuring an unmatched variety of play and a completely uncompromised free-to-play business model.

## AI Use Disclosure

* **I used AI tools while completing this work:** Yes
* If yes:
  * **Tools used (include all):** ChatGPT desktop app, OpenAI Codex, and the Google Gemini API.
  * **What I asked AI for (1-2 lines):** I asked AI to draft README sections from my proposal, write code for the age check, Gemini critic-review summary, and genre playtime comparison, and help check the results and correct a GitHub commit message. Codex also provided the Streamlit code and deployment instructions and wrote this disclosure.
  * **What I added, changed, or fixed in the AI's output (1-2 lines):** I corrected the first age-check draft by specifying that ages 1–16 count as family friendly and ages above 16 do not. I ran all three analyses in Colab, checked the Dota 2 results, and reused the notebook’s `GenreGroup` class in the Streamlit app so visitors can select a Strategy game and see its comparison.
  * **What I designed and wrote entirely myself (1-2 lines):** I wrote the proposal’s question about whether Steam should feature a game to users whose ages are unverified. I chose the age cutoff and the rule that a `required_age` of `0` requires further review. AI helped translate those rules into Python.
* **I understand every line of code I am submitting:** Yes

## Author

David Sustana
