# Term Deposit Call List (ANOP 330 final project)

A Streamlit app for a bank's call-center manager deciding who to call about a term deposit. You enter a customer and it gives the chance they subscribe plus a Call / Don't call recommendation, so the manager can put the likely yeses at the top of the day's call list and work down from there.

Team: Justin Verlin and Martin Lorinkov

Live app: https://anop330-verlin-lorinkov.streamlit.app/

## How to use the app

The app asks for 7 things about the customer, all bounded to the ranges in the training data:

- age
- job
- whether the number on file is a cell phone
- which call this is in the current campaign (1 for the first call)
- contacts in previous campaigns
- whether they subscribed in the last campaign (only counts if they had a previous contact)
- the current 3-month Euribor rate

It shows the chance of subscribing and says Call if that's at or above the decision threshold (35% by default, which works out to about the top 10% of customers). The threshold slider can be moved if the agents have more or less time that day.

## The model

Data is the UCI Bank Marketing dataset (bank-additional-full.csv, 41,188 calls from 2008 to 2010, about 11% said yes). We dropped call duration since it's only known after the call, dropped rows with job unknown and 12 exact duplicates, and split 80/20 before fitting anything.

We compared a naive baseline, a decision tree, logistic regression and logistic regression with polynomial features, each tuned with GridSearchCV on the same 5 folds. Models were picked on lift at the top 10% (how much more likely a yes is in the top 10% of the list than at random). The decision tree won with a CV lift of 4.4 and a test lift of 4.3, so about 1 in 2 calls from the top of its list is a yes vs about 1 in 9 at random.

The tree leans hard on the Euribor rate, and the data only has rates from about 0.6 to 2 and 4 to 5.1, so predictions for rates in between aren't reliable.

## What's in the repo

- `app.py`: the Streamlit app
- `model.pkl`: the trained tree, the column order, the threshold and the job levels, loaded with pickle
- `requirements.txt`: package versions the app needs
- `final_project/project.ipynb`: the notebook that cleans the data, compares the models and saves model.pkl and requirements.txt
- `class_demo_loan_default/`: our earlier loan default demo from the in-class Streamlit activity, kept for reference
- `.streamlit/config.toml`: app theme

The training data isn't in the repo. To re-run the notebook, download Bank Marketing from the UCI Machine Learning Repository, put bank-additional-full.csv next to project.ipynb, and run it top to bottom. It writes model.pkl and requirements.txt into final_project/, copy those to the top level to update the app.

## Run locally

```
pip install -r requirements.txt
streamlit run app.py
```

Python 3.11 or newer is needed for these package versions.
