import pickle
import pandas as pd
import streamlit as st

# model.pkl comes from the notebook, it holds the tree, column order, threshold and job levels
with open("model.pkl", "rb") as f:
    bundle = pickle.load(f)
model = bundle["model"]
feature_columns = bundle["feature_columns"]

st.title("Term deposit call list")
st.write("Enter a customer to get the chance they subscribe and whether to put them on the call list.")

# inputs are bounded to the ranges in the training data
age = st.slider("Age", 17, 98, 40)
job = st.selectbox("Job", bundle["job_levels"])
cellular = st.checkbox("Cellular number on file")
campaign = st.number_input("Times this customer has been called this campaign, counting this call (1 means this is the first call)", min_value=1, max_value=56, value=1)
previous = st.number_input("Times this customer was contacted in earlier campaigns (0 means never contacted before)", min_value=0, max_value=7, value=0)
prev_success = st.checkbox("Subscribed in the last campaign", disabled=previous == 0)
euribor3m = st.slider("3-month Euribor rate", 0.6, 5.1, 1.5, step=0.001, format="%.3f")
st.caption("Our data only has rates near 0.6 to 2 and 4 to 5.1, so results for rates in between are guesses.")
# threshold is shown in percent, the saved one is a probability so it gets multiplied by 100
threshold = st.slider("Decision threshold", 5.0, 95.0, round(float(bundle["threshold"]) * 100, 1), step=0.1, format="%.1f%%")

# same columns, same order as the notebook, job is one-hot with admin. as all zeros
row = pd.DataFrame(0, index=[0], columns=feature_columns)
row["age"] = age
row["cellular"] = int(cellular)
row["campaign"] = campaign
row["previous"] = previous
row["prev_success"] = int(prev_success and previous >= 1)  # only counts with a previous contact
row["euribor3m"] = euribor3m
if job in feature_columns:
    row[job] = 1

prob = model.predict_proba(row)[0, 1]
st.metric("Chance of subscribing", f"{prob:.1%}")

if prob * 100 >= threshold:
    st.markdown("## :green[Call]")
    st.write("Put this customer on today's list, and work down from the highest chance until the agents run out of time.")
else:
    st.markdown("## :red[Don't call]")
    st.write("Leave this customer off today's list unless there's time left after everyone marked Call.")
