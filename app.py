
import streamlit as st
import random

st.set_page_config(
    page_title="Snake & Ladder Game",
    page_icon="🐍",
    layout="wide"
)

# Game settings
SNAKES = {
    99: 54,
    70: 55,
    52: 42,
    25: 2,
    95: 72,
    87: 36
}

LADDERS = {
    4: 25,
    13: 46,
    33: 49,
    50: 69,
    63: 81,
    77: 96
}

# Initialize game
if "positions" not in st.session_state:
    st.session_state.positions = {
        "Player 1": 0,
        "Player 2": 0
    }
    st.session_state.turn = "Player 1"
    st.session_state.winner = None
    st.session_state.dice = 0
    st.session_state.message = "Player 1 starts the game!"
    st.session_state.history = []


def reset_game():
    st.session_state.positions = {
        "Player 1": 0,
        "Player 2": 0
    }
    st.session_state.turn = "Player 1"
    st.session_state.winner = None
    st.session_state.dice = 0
    st.session_state.message = "New game started!"
    st.session_state.history = []


def roll_dice():

    if st.session_state.winner:
        return

    player = st.session_state.turn
    dice = random.randint(1, 6)

    st.session_state.dice = dice

    current = st.session_state.positions[player]
    new_position = current + dice

    message = f"{player} rolled {dice}."

    if new_position > 100:
        message += " Need an exact roll to reach 100."

    else:
        st.session_state.positions[player] = new_position

        if new_position in SNAKES:
            final_position = SNAKES[new_position]
            message += f" 🐍 Snake! Down to {final_position}."
            st.session_state.positions[player] = final_position

        elif new_position in LADDERS:
            final_position = LADDERS[new_position]
            message += f" 🪜 Ladder! Up to {final_position}."
            st.session_state.positions[player] = final_position

        else:
            message += f" Moved to {new_position}."

    if st.session_state.positions[player] == 100:
        st.session_state.winner = player
        message += f" 🏆 {player} wins!"

    st.session_state.history.append(message)
    st.session_state.message = message

    if not st.session_state.winner:
        st.session_state.turn = (
            "Player 2" if player == "Player 1" else "Player 1"
        )


# Heading
st.title("🐍 Snake & Ladder Game")
st.caption("Classic board game built using Python and Streamlit")

# Player information
col1, col2 = st.columns(2)

with col1:
    st.metric(
        "Player 1 Position",
        st.session_state.positions["Player 1"]
    )

with col2:
    st.metric(
        "Player 2 Position",
        st.session_state.positions["Player 2"]
    )

st.divider()

# Dice and controls
st.subheader("🎲 Game Controls")

col1, col2 = st.columns(2)

with col1:
    st.write(f"**Current Turn:** {st.session_state.turn}")
    st.write(f"**Last Dice:** {st.session_state.dice}")

    if st.button(
        "🎲 Roll Dice",
        use_container_width=True,
        disabled=st.session_state.winner is not None
    ):
        roll_dice()
        st.rerun()

with col2:
    if st.button("🔄 Restart Game", use_container_width=True):
        reset_game()
        st.rerun()

st.info(st.session_state.message)

if st.session_state.winner:
    st.success(f"🏆 Congratulations! {st.session_state.winner} won!")
    st.balloons()

st.divider()

# Board
st.subheader("🎮 Game Board")

st.write("🐍 Snake | 🪜 Ladder | 🔵 Player 1 | 🔴 Player 2")

for row in range(9, -1, -1):

    columns = st.columns(10)

    for col in range(10):

        if row % 2 == 0:
            position = row * 10 + col + 1
        else:
            position = row * 10 + (9 - col) + 1

        p1 = st.session_state.positions["Player 1"]
        p2 = st.session_state.positions["Player 2"]

        if position == p1 and position == p2:
            label = f"🔵🔴\n{position}"

        elif position == p1:
            label = f"🔵\n{position}"

        elif position == p2:
            label = f"🔴\n{position}"

        elif position in SNAKES:
            label = f"🐍\n{position}"

        elif position in LADDERS:
            label = f"🪜\n{position}"

        else:
            label = str(position)

        columns[col].markdown(
            f"""
            <div style="
                border: 1px solid #888;
                border-radius: 8px;
                text-align: center;
                padding: 9px 2px;
                margin-bottom: 5px;
                min-height: 48px;
                font-size: 14px;
                font-weight: bold;
            ">
            {label.replace(chr(10), '<br>')}
            </div>
            """,
            unsafe_allow_html=True
        )

# History
st.divider()
st.subheader("📜 Game History")

for item in reversed(st.session_state.history):
    st.write("•", item)
