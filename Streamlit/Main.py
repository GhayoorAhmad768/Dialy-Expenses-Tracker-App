import streamlit as st
import datetime

st.title("💰 Daily Expense Tracker (Lightweight)")

# ---------- SESSION STATE ----------
if "expenses" not in st.session_state:
    st.session_state["expenses"] = []  # list of dicts
if "chat_history" not in st.session_state:
    st.session_state["chat_history"] = []  # list of Q&A

# ---------- FUNCTIONS ----------
def add_expense(date, amount, category, description):
    st.session_state["expenses"].append({
        "date": date,
        "amount": amount,
        "category": category,
        "description": description
    })

def summarize(period="today"):
    today = datetime.date.today()
    total = 0

    for exp in st.session_state["expenses"]:
        exp_date = datetime.datetime.strptime(exp["date"], "%Y-%m-%d").date()

        if period == "today" and exp_date == today:
            total += exp["amount"]
        elif period == "week":
            start_of_week = today - datetime.timedelta(days=today.weekday())
            if start_of_week <= exp_date <= today:
                total += exp["amount"]
        elif period == "month":
            if exp_date.month == today.month and exp_date.year == today.year:
                total += exp["amount"]

    return total

# ---------- MENU ----------
menu = ["Add Expense", "Dashboard", "Chat"]
choice = st.sidebar.selectbox("Menu", menu)

# ---------- ADD EXPENSE ----------
if choice == "Add Expense":
    st.header("➕ Add a New Expense")
    date = st.date_input("Date", datetime.date.today())
    amount = st.number_input("Amount", min_value=0.0, format="%.2f")
    category = st.selectbox("Category", ["Food", "Transport", "Shopping", "Bills", "Other"])
    description = st.text_area("Description")
    if st.button("Add Expense"):
        add_expense(str(date), amount, category, description)
        st.success("Expense added successfully ✅")

# ---------- DASHBOARD ----------
elif choice == "Dashboard":
    st.header("📊 Expense Dashboard")

    if not st.session_state["expenses"]:
        st.warning("No expenses recorded yet.")
    else:
        st.write(f"**Today's Spending:** ${summarize('today'):.2f}")
        st.write(f"**This Week's Spending:** ${summarize('week'):.2f}")
        st.write(f"**This Month's Spending:** ${summarize('month'):.2f}")

        total = sum(exp["amount"] for exp in st.session_state["expenses"])
        st.write(f"**Total Spending (All Time):** ${total:.2f}")

# ---------- CHAT ----------
elif choice == "Chat":
    st.header("💬 Ask About Your Expenses")

    user_input = st.text_input("Ask something like: 'How much did I spend this week?'")

    if st.button("Submit") and user_input:
        response = "Sorry, I don’t understand that question."

        q = user_input.lower()
        if "today" in q:
            response = f"Today you spent ${summarize('today'):.2f}"
        elif "week" in q:
            response = f"This week you spent ${summarize('week'):.2f}"
        elif "month" in q:
            response = f"This month you spent ${summarize('month'):.2f}"
        elif "total" in q or "all" in q:
            total = sum(exp["amount"] for exp in st.session_state["expenses"])
            response = f"Your total spending so far is ${total:.2f}"

        # Save chat
        st.session_state["chat_history"].append({"question": user_input, "answer": response})

    # Show chat history
    if st.session_state["chat_history"]:
        st.subheader("Chat History")
        for chat in st.session_state["chat_history"]:
            st.write(f"**You:** {chat['question']}")
            st.write(f"**App:** {chat['answer']}")
