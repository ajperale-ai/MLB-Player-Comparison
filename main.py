from dataclasses import dataclass
from drafter import *
from bakery import assert_equal


# -------------------------
# Dataclasses
# -------------------------

@dataclass
class Player:
    name: str
    season: int
    batting_average: float
    home_runs: int
    rbi: int
    obp: float
    slg: float
    ops: float


@dataclass
class State:
    players: list[Player]
    selected_player1: str
    selected_player2: str
    selected_season: str
    message: str


# -------------------------
# Player Data
# -------------------------
# This tuple is a global constant. The State.players list is changed by routes
# to contain the players for the season the user selected.

PLAYER_DATA = (
    Player("Aaron Judge", 2024, 0.322, 58, 144, 0.458, 0.701, 1.159),
    Player("Shohei Ohtani", 2024, 0.310, 54, 130, 0.390, 0.646, 1.036),
    Player("Juan Soto", 2024, 0.288, 41, 109, 0.419, 0.569, 0.989),
    Player("Mookie Betts", 2024, 0.289, 19, 75, 0.372, 0.491, 0.863),
    Player("Bobby Witt Jr.", 2024, 0.332, 32, 109, 0.389, 0.588, 0.977),
    Player("Gunnar Henderson", 2024, 0.281, 37, 92, 0.364, 0.529, 0.893),
    Player("Vladimir Guerrero Jr.", 2024, 0.323, 30, 103, 0.396, 0.544, 0.940),
    Player("Yordan Alvarez", 2024, 0.308, 35, 86, 0.392, 0.567, 0.959),
    Player("Marcell Ozuna", 2024, 0.302, 39, 104, 0.378, 0.546, 0.925),
    Player("Jose Ramirez", 2024, 0.279, 39, 118, 0.335, 0.537, 0.872),
    Player("Brent Rooker", 2024, 0.293, 39, 112, 0.365, 0.562, 0.927),
    Player("Kyle Schwarber", 2024, 0.248, 38, 104, 0.366, 0.485, 0.851),
    Player("Anthony Santander", 2024, 0.235, 44, 102, 0.308, 0.506, 0.814),
    Player("Ketel Marte", 2024, 0.292, 36, 95, 0.372, 0.560, 0.932),
    Player("Francisco Lindor", 2024, 0.273, 33, 91, 0.345, 0.500, 0.845),
    Player("Pete Alonso", 2024, 0.240, 34, 88, 0.329, 0.459, 0.788),
    Player("Aaron Judge", 2025, 0.331, 53, 114, 0.457, 0.688, 1.144),
    Player("Shohei Ohtani", 2025, 0.282, 55, 102, 0.392, 0.622, 1.014),
    Player("Juan Soto", 2025, 0.263, 43, 105, 0.396, 0.525, 0.921),
    Player("Mookie Betts", 2025, 0.258, 20, 82, 0.326, 0.406, 0.732),
    Player("Bobby Witt Jr.", 2025, 0.295, 23, 88, 0.351, 0.501, 0.852),
    Player("Gunnar Henderson", 2025, 0.274, 17, 68, 0.349, 0.438, 0.787),
    Player("Vladimir Guerrero Jr.", 2025, 0.292, 23, 84, 0.381, 0.467, 0.848),
    Player("Yordan Alvarez", 2025, 0.273, 6, 27, 0.367, 0.430, 0.797),
    Player("Marcell Ozuna", 2025, 0.232, 21, 68, 0.355, 0.400, 0.755),
    Player("Jose Ramirez", 2025, 0.283, 30, 85, 0.360, 0.503, 0.863),
    Player("Brent Rooker", 2025, 0.262, 30, 89, 0.335, 0.479, 0.814),
    Player("Kyle Schwarber", 2025, 0.240, 56, 132, 0.365, 0.563, 0.928),
    Player("Anthony Santander", 2025, 0.175, 6, 18, 0.271, 0.294, 0.565),
    Player("Ketel Marte", 2025, 0.283, 28, 72, 0.376, 0.517, 0.893),
    Player("Francisco Lindor", 2025, 0.267, 31, 86, 0.346, 0.466, 0.812),
    Player("Pete Alonso", 2025, 0.272, 38, 126, 0.347, 0.524, 0.871),
    Player("Aaron Judge", 2023, 0.267, 37, 75, 0.406, 0.613, 1.019),
    Player("Shohei Ohtani", 2023, 0.304, 44, 95, 0.412, 0.654, 1.066),
    Player("Juan Soto", 2023, 0.275, 35, 109, 0.410, 0.519, 0.930),
    Player("Mookie Betts", 2023, 0.307, 39, 107, 0.408, 0.579, 0.987),
    Player("Bobby Witt Jr.", 2023, 0.276, 30, 96, 0.319, 0.495, 0.813),
    Player("Gunnar Henderson", 2023, 0.255, 28, 82, 0.325, 0.489, 0.814),
    Player("Vladimir Guerrero Jr.", 2023, 0.264, 26, 94, 0.345, 0.444, 0.788),
    Player("Yordan Alvarez", 2023, 0.293, 31, 97, 0.407, 0.583, 0.990),
    Player("Marcell Ozuna", 2023, 0.274, 40, 100, 0.346, 0.558, 0.905),
    Player("Jose Ramirez", 2023, 0.282, 24, 80, 0.356, 0.475, 0.831),
    Player("Brent Rooker", 2023, 0.246, 30, 69, 0.329, 0.488, 0.817),
    Player("Kyle Schwarber", 2023, 0.197, 47, 104, 0.343, 0.474, 0.817),
    Player("Anthony Santander", 2023, 0.257, 28, 95, 0.325, 0.472, 0.797),
    Player("Ketel Marte", 2023, 0.276, 25, 82, 0.358, 0.485, 0.844),
    Player("Francisco Lindor", 2023, 0.254, 31, 98, 0.336, 0.470, 0.806),
    Player("Pete Alonso", 2023, 0.217, 46, 118, 0.318, 0.504, 0.821)
)


set_website_title("MLB Player Comparison")

set_site_information(
    author="Anthony Perales",
    description="Compare statistics from different MLB players and seasons.",
    sources="MLB statistics from Baseball Reference and MLB.com.",
    planning=["CS1 Final Project Design.docx"],
    links=["https://github.com/ajperale-ai/your-repository"]
)

hide_debug_information()
set_website_framed(False)


# -------------------------
# Helper Functions
# -------------------------

def find_player(state: State, player_name: str) -> Player:
    """Finds a selected player in the State list for the selected season."""
    for player in state.players:
        if player.name == player_name:
            return player
    return state.players[0]


# Unit test
assert_equal(
    find_player(
        State(
            [Player("Test One", 2024, 0.300, 30, 90, 0.400, 0.500, 0.900)],
            "Test One", "", "2024", ""
        ),
        "Test One"
    ),
    Player("Test One", 2024, 0.300, 30, 90, 0.400, 0.500, 0.900)
)


def compare_stat(stat1: float, stat2: float) -> str:
    """Returns which player has the higher value, or whether the values tie."""
    if stat1 > stat2:
        return "Player 1"
    elif stat2 > stat1:
        return "Player 2"
    else:
        return "Tie"


# Unit tests
assert_equal(compare_stat(5, 3), "Player 1")
assert_equal(compare_stat(3, 5), "Player 2")
assert_equal(compare_stat(5, 5), "Tie")


# -------------------------
# Route 1: Home Page
# -------------------------

@route
def index(state: State) -> Page:
    """Shows the home page and the main website navigation."""
    # Routes return Drafter Page objects, so their visual output is checked
    # by manually testing the website in the browser.
    return Page(state, [
        Header("MLB Player Comparison"),
        Text("Compare your favorite MLB hitters!"),
        Text("Choose a season and compare two players using their stats."),
        Button("Start Comparing", "player_select"),
        Button("View All Players", "player_list"),
        Button("Stat Leaders", "stat_leaders")
    ])


# Unit test
assert_equal(type(index(State([], "", "", "2024", ""))), Page)


# -------------------------
# Route 2: Player Selection
# -------------------------

@route
def player_select(state: State) -> Page:
    """Lets users choose two players and a season to compare."""
    player_names = []
    for player in state.players:
        if player.name not in player_names:
            player_names.append(player.name)

    return Page(state, [
        Header("Choose Your Players"),
        Text("Select a season, then choose two different players."),
        Text("Season:"),
        SelectBox("selected_season", ["2023", "2024", "2025"]),
        Text("First player:"),
        SelectBox("selected_player1", player_names),
        Text("Second player:"),
        SelectBox("selected_player2", player_names),
        Text("Choose a different season if you want to compare another year."),
        Text(state.message),
        Button("Compare Players", "compare_players"),
        Button("Back Home", "index")
    ])


# Unit test
player_select_test_state = State([], "", "", "2024", "")
for player in PLAYER_DATA:
    if player.season == 2024:
        player_select_test_state.players.append(player)

assert_equal(type(player_select(player_select_test_state)), Page)


# -------------------------
# Route 3: Compare Players
# -------------------------

@route
def compare_players(state: State, selected_season: str,
                    selected_player1: str,
                    selected_player2: str) -> Page:
    """Updates the State selections and checks that the choices are valid."""
    # These assignments meaningfully update four State fields. The players
    # list is refreshed for the selected season, and the other fields store
    # the user's choices and the result of validation.
    state.selected_season = selected_season
    state.players = []
    for player in PLAYER_DATA:
        if str(player.season) == selected_season:
            state.players.append(player)
    state.selected_player1 = selected_player1
    state.selected_player2 = selected_player2

    if len(state.players) == 0:
        state.message = "There is no player data for that season."
        return Page(state, [
            Header("No Season Data"),
            Text(state.message),
            Button("Choose Again", "player_select"),
            Button("Home", "index")
        ])

    if state.selected_player1 == state.selected_player2:
        state.message = "Please select two different players."
        return Page(state, [
            Header("Invalid Selection"),
            Text(state.message),
            Button("Go Back", "player_select")
        ])

    state.message = "Comparison completed!"
    return Page(state, [
        Header("Comparison Ready"),
        Text("Season: " + state.selected_season),
        Text(state.selected_player1 + " vs " + state.selected_player2),
        Text(state.message),
        Button("View Results", "results"),
        Button("Choose Different Players", "player_select"),
        Button("Home", "index")
    ])


# Unit test
assert_equal(
    type(compare_players(
        State([], "", "", "2024", ""),
        "2024", "Aaron Judge", "Shohei Ohtani"
    )),
    Page
)


# -------------------------
# Route 4: Results Page
# -------------------------

@route
def results(state: State) -> Page:
    """Shows a clear, line-by-line comparison of the selected players."""
    player1 = find_player(state, state.selected_player1)
    player2 = find_player(state, state.selected_player2)

    return Page(state, [
        Header("Player Comparison Results"),
        Text("Season: " + state.selected_season),
        Header(player1.name + " vs " + player2.name),
        Text("Each statistic is shown as Player 1 vs Player 2."),
        Header("Hitting Statistics"),
        Text("Batting Average (AVG): " + str(player1.batting_average) +
             " vs " + str(player2.batting_average)),
        Text("Higher: " + compare_stat(
            player1.batting_average, player2.batting_average)),
        Text("Home Runs (HR): " + str(player1.home_runs) +
             " vs " + str(player2.home_runs)),
        Text("Higher: " + compare_stat(player1.home_runs, player2.home_runs)),
        Text("Runs Batted In (RBI): " + str(player1.rbi) +
             " vs " + str(player2.rbi)),
        Text("Higher: " + compare_stat(player1.rbi, player2.rbi)),
        Header("Rate Statistics"),
        Text("On-Base Percentage (OBP): " + str(player1.obp) +
             " vs " + str(player2.obp)),
        Text("Higher: " + compare_stat(player1.obp, player2.obp)),
        Text("Slugging Percentage (SLG): " + str(player1.slg) +
             " vs " + str(player2.slg)),
        Text("Higher: " + compare_stat(player1.slg, player2.slg)),
        Text("On-Base Plus Slugging (OPS): " + str(player1.ops) +
             " vs " + str(player2.ops)),
        Text("Higher: " + compare_stat(player1.ops, player2.ops)),
        Text("AVG = batting average, OBP = on-base percentage, SLG = slugging."),
        Text("OPS combines on-base percentage and slugging."),
        Button("View Player 1 Details", "player_details"),
        Button("Compare Again", "player_select"),
        Button("Home", "index")
    ])


# Unit test
results_test_state = State(
    [], "Aaron Judge", "Shohei Ohtani", "2024", ""
)
for player in PLAYER_DATA:
    if player.season == 2024:
        results_test_state.players.append(player)

assert_equal(type(results(results_test_state)), Page)


# -------------------------
# Route 5: Player Details
# -------------------------

@route
def player_details(state: State) -> Page:
    """Shows the selected first player's statistics for the chosen season."""
    player = find_player(state, state.selected_player1)

    return Page(state, [
        Header(player.name),
        Text("Season: " + str(player.season)),
        Header("Batting Statistics"),
        Text("Batting Average: " + str(player.batting_average)),
        Text("Home Runs: " + str(player.home_runs)),
        Text("Runs Batted In: " + str(player.rbi)),
        Header("Rate Statistics"),
        Text("On-Base Percentage: " + str(player.obp)),
        Text("Slugging Percentage: " + str(player.slg)),
        Text("OPS: " + str(player.ops)),
        Button("Back to Results", "results"),
        Button("Home", "index")
    ])


# Unit test
player_details_test_state = State(
    [], "Aaron Judge", "Shohei Ohtani", "2024", ""
)
for player in PLAYER_DATA:
    if player.season == 2024:
        player_details_test_state.players.append(player)

assert_equal(type(player_details(player_details_test_state)), Page)


# -------------------------
# Route 6: Player List
# -------------------------

@route
def player_list(state: State) -> Page:
    """Shows a readable list of players from the currently selected season."""
    content = [
        Header("Available MLB Players"),
        Text("Season: " + state.selected_season),
        Text("Player | AVG | Home Runs | RBI")
    ]

    for player in state.players:
        content.append(Text(
            player.name + " | " + str(player.batting_average) + " | " +
            str(player.home_runs) + " | " + str(player.rbi)
        ))

    content.append(Button("Compare Players", "player_select"))
    content.append(Button("Home", "index"))
    return Page(state, content)


# Unit test
player_list_test_state = State([], "", "", "2024", "")
for player in PLAYER_DATA:
    if player.season == 2024:
        player_list_test_state.players.append(player)

assert_equal(type(player_list(player_list_test_state)), Page)


# -------------------------
# Route 7: Stat Leaders
# -------------------------

@route
def stat_leaders(state: State) -> Page:
    """Finds the home run, batting average, and OPS leaders for the season."""
    if len(state.players) == 0:
        return Page(state, [
            Header("Stat Leaders"),
            Text("No player data is available for this season."),
            Button("Home", "index")
        ])

    highest_home_runs = state.players[0]
    highest_average = state.players[0]
    highest_ops = state.players[0]

    for player in state.players:
        if player.home_runs > highest_home_runs.home_runs:
            highest_home_runs = player
        if player.batting_average > highest_average.batting_average:
            highest_average = player
        if player.ops > highest_ops.ops:
            highest_ops = player

    return Page(state, [
        Header("Stat Leaders"),
        Text("Season: " + state.selected_season),
        Header("Home Run Leader"),
        Text(highest_home_runs.name + " | " +
             str(highest_home_runs.home_runs) + " home runs"),
        Header("Batting Average Leader"),
        Text(highest_average.name + " | AVG: " +
             str(highest_average.batting_average)),
        Header("OPS Leader"),
        Text(highest_ops.name + " | OPS: " + str(highest_ops.ops)),
        Button("View All Players", "player_list"),
        Button("Compare Players", "player_select"),
        Button("Home", "index")
    ])


# Unit test
stat_leaders_test_state = State([], "", "", "2024", "")
for player in PLAYER_DATA:
    if player.season == 2024:
        stat_leaders_test_state.players.append(player)

assert_equal(type(stat_leaders(stat_leaders_test_state)), Page)


# -------------------------
# Start Website
# -------------------------

initial_players = []
for player in PLAYER_DATA:
    if player.season == 2024:
        initial_players.append(player)

initial_state = State(
    initial_players,
    "Aaron Judge",
    "Shohei Ohtani",
    "2024",
    ""
)

start_server(initial_state)


