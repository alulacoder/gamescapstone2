import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

data = pd.read_csv("games.csv")

print(data.head())

data = data[["Title", "Rating", "Plays", "Wishlist", "Playing"]]

data = data.dropna()

cols = ["Rating", "Plays", "Wishlist", "Playing"]
for col in cols:
    data[col] = pd.to_numeric(data[col], errors="coerce")

data = data.dropna()

top10_rating = data.nlargest(10, "Rating")
top10_plays = data.nlargest(10, "Plays")
top10_wishlist = data.nlargest(10, "Wishlist")
top10_playing = data.nlargest(10, "Playing")

fig1 = px.scatter(
    top10_rating,
    x="Title",
    y="Rating",
    size="Rating",
    color="Title",
    title="Top 10 Games by Rating"
)
fig1.write_html("rating.html", auto_open=True)

fig2 = px.bar(
    top10_plays,
    x="Title",
    y="Plays",
    color="Title",
    title="Top 10 Games by Plays"
)
fig2.write_html("plays.html", auto_open=True)

fig3 = px.pie(
    top10_wishlist,
    names="Title",
    values="Wishlist",
    title="Top 10 Games by Wishlist"
)
fig3.write_html("wishlist.html", auto_open=True)

fig4 = px.scatter(
    top10_playing,
    x="Title",
    y="Playing",
    size="Playing",
    color="Title",
    title="Top 10 Games Currently Being Played"
)
fig4.write_html("playing.html", auto_open=True)

fig5 = go.Figure(data=[
    go.Bar(name="Plays", x=top10_plays["Title"], y=top10_plays["Plays"]),
    go.Bar(name="Wishlist", x=top10_plays["Title"], y=top10_plays["Wishlist"]),
    go.Bar(name="Playing", x=top10_plays["Title"], y=top10_plays["Playing"])
])

fig5.update_layout(
    title="Comparison of Top Games Metrics",
    barmode="group"
)

fig5.write_html("comparison.html", auto_open=True)
