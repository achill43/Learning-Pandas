import pandas as pd
import sweetviz as sv
from datetime import datetime, timedelta

data = {
    "game_sessions": [
        {
            "user_id": 173,
            "start_balance": 350,
            "finish_balance": 170,
            "start_bonus_balance": 0,
            "finish_bonus_balance": 0,
            "game_id": 1,
            "game_name": "777",
            "bet": 200,
            "win": 20,
            "currence": "USD",
            "created_at": datetime.now() - timedelta(days=1)
        },
        {
            "user_id": 281,
            "start_balance": 650,
            "finish_balance": 450,
            "start_bonus_balance": 100,
            "finish_bonus_balance": 100,
            "game_id": 1,
            "game_name": "monkies",
            "bet": 250,
            "win": 50,
            "currence": "USD",
            "created_at": datetime.now() - timedelta(days=1)
        },
        {
            "user_id": 71,
            "start_balance": 50,
            "finish_balance": 0,
            "start_bonus_balance": 100,
            "finish_bonus_balance": 100,
            "game_id": 4,
            "game_name": "monkies",
            "bet": 50,
            "win": 0,
            "currence": "USD",
            "created_at": datetime.now() - timedelta(days=1)
        },
        {
            "user_id": 173,
            "start_balance": 170,
            "finish_balance": 250,
            "start_bonus_balance": 0,
            "finish_bonus_balance": 0,
            "game_id": 1,
            "game_name": "777",
            "bet": 200,
            "win": 280,
            "currence": "USD",
            "created_at": datetime.now()
        },
        {
            "user_id": 281,
            "start_balance": 450,
            "finish_balance": 400,
            "start_bonus_balance": 100,
            "finish_bonus_balance": 100,
            "game_id": 4,
            "game_name": "monkies",
            "bet": 100,
            "win": 50,
            "currence": "USD",
            "created_at": datetime.now()
        },
    ]
}

# read json to data frame
dataframe = pd.DataFrame(
    columns=[
        "User ID", "Game Name", "Start Balance", "Finish Balance", "Bet", "Win", "Currence"]
)
for i in range(0, len(data.get("game_sessions", []))):
    item = data["game_sessions"][i]
    dataframe.loc[i] = [
        item.get("user_id"), item.get("game_name"), item.get("start_balance"), item.get("finish_balance"), 
        item.get("bet"), item.get("win"), item.get("currence")
    ]


# Calculate win-bet
dataframe['Win-Bet'] = dataframe['Win'] - dataframe['Bet']

# Group by user_id and sum win-bet
grouped_df = dataframe.groupby('User ID').agg({
    'Game Name': 'first',
    'Start Balance': 'sum',
    'Finish Balance': 'sum',
    'Bet': 'sum',
    'Win': 'sum',
    'Win-Bet': 'sum',
    'Currence': 'first',
}).reset_index()

# Generate report
report = sv.analyze(grouped_df)

# Display report
report.show_html('report.html')
