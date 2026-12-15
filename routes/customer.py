from flask import Blueprint, render_template, request, redirect, session
from decimal import Decimal, InvalidOperation

from models import db
from models.user import User
from models.transaction import Transaction

customer = Blueprint(
    "customer",
    __name__
)

# ==================================================
# LOGOUT
# ==================================================

@customer.route("/logout")
def logout():
    session.clear()
    return redirect("/")

# ==================================================
# DEPOSIT
# ==================================================

@customer.route(
    "/deposit",
    methods=["GET", "POST"]
)
def deposit():

    # Check login

    if "user_id" not in session:
        return redirect("/login")


    # Get logged-in user

    user = db.session.get(
        User,
        session["user_id"]
    )


    # User no longer exists

    if not user:

        session.clear()

        return redirect("/login")


    # Handle deposit

    if request.method == "POST":

        amount_text = request.form.get(
            "amount",
            ""
        ).strip()

        # Validate amount

        try:

            amount = Decimal(amount_text)

        except Exception:

            return render_template(
                "deposit.html",
                user=user,
                error="Enter a valid amount."
            )


        # Amount must be a real, positive number

        if not amount.is_finite() or amount <= 0:

            return render_template(
                "deposit.html",
                user=user,
                error="Amount must be greater than zero."
            )

        
        # Current balance

        current_balance = (
            user.balance or Decimal("0.00")
        )


        # New balance

        new_balance = (
            current_balance + amount
        )


        # Update balance

        user.balance = new_balance


        # Create transaction

        transaction = Transaction(

            user_id=user.id,

            transaction_type="DEPOSIT",

            amount=amount,

            balance_after=new_balance

        )


        # Save transaction

        db.session.add(transaction)

        db.session.commit()


        # Return to dashboard

        return redirect("/dashboard")


    return render_template(
        "deposit.html",
        user=user
    )


# ==================================================
# WITHDRAW
# ==================================================

@customer.route(
    "/withdraw",
    methods=["GET", "POST"]
)
def withdraw():

    # Check login

    if "user_id" not in session:

        return redirect("/login")


    # Get logged-in user

    user = db.session.get(
        User,
        session["user_id"]
    )


    # User no longer exists

    if not user:

        session.clear()

        return redirect("/login")


    # Handle withdrawal

    if request.method == "POST":

        amount_text = request.form.get(
            "amount",
            ""
        ).strip()


        # ==========================================
        # VALIDATE AMOUNT
        # ==========================================

        try:

            amount = Decimal(amount_text)

        except Exception:

            return render_template(
                "withdraw.html",
                user=user,
                error="Please enter a valid amount."
            )


        # Amount must be a real, positive number

        if not amount.is_finite() or amount <= 0:

            return render_template(
                "withdraw.html",
                user=user,
                error="Amount must be greater than zero."
            )


        # ==========================================
        # CURRENT BALANCE
        # ==========================================

        current_balance = (
            user.balance or Decimal("0.00")
        )


        # ==========================================
        # INSUFFICIENT BALANCE CHECK
        # ==========================================

        if amount > current_balance:

            return render_template(
                "withdraw.html",
                user=user,
                error="Insufficient balance."
            )


        # ==========================================
        # NEW BALANCE
        # ==========================================

        new_balance = (
            current_balance - amount
        )


        # Update user balance

        user.balance = new_balance


        # ==========================================
        # CREATE TRANSACTION
        # ==========================================

        transaction = Transaction(

            user_id=user.id,

            transaction_type="WITHDRAW",

            amount=amount,

            balance_after=new_balance

        )


        # Save transaction

        db.session.add(transaction)

        db.session.commit()


        # Return to dashboard

        return redirect("/dashboard")


    return render_template(
        "withdraw.html",
        user=user
    )


@customer.route("/transfer", methods=["GET", "POST"])
def transfer():

    if "user_id" not in session:
        return redirect("/login")

    user = db.session.get(User, session["user_id"])

    if not user:
        session.clear()
        return redirect("/login")

    if request.method == "POST":

        recipient_account = request.form.get(
            "recipient_account",
            ""
        ).strip()

        amount_text = request.form.get("amount")

        # Validate amount
        try:
            amount = Decimal(amount_text)
        except (InvalidOperation, TypeError):
            return render_template(
                "transfer.html",
                user=user,
                error="Please enter a valid amount."
            )

        # Amount must be a real, positive number
        if not amount.is_finite() or amount <= 0:
            return render_template(
                "transfer.html",
                user=user,
                error="Transfer amount must be greater than zero."
            )

        # Find recipient
        recipient = User.query.filter_by(
            account_number=recipient_account
        ).first()

        if not recipient:
            return render_template(
                "transfer.html",
                user=user,
                error="Recipient account not found."
            )

        # Prevent transferring to yourself
        if recipient.id == user.id:
            return render_template(
                "transfer.html",
                user=user,
                error="You cannot transfer money to your own account."
            )

        # Check balance
        if amount > (user.balance or Decimal("0.00")):
            return render_template(
                "transfer.html",
                user=user,
                error="Insufficient balance."
            )

        # Update balances
        user.balance = (user.balance or Decimal("0.00")) - amount
        recipient.balance = (recipient.balance or Decimal("0.00")) + amount

        # Sender transaction
        sender_transaction = Transaction(
            user_id=user.id,
            transaction_type="TRANSFER",
            amount=amount,
            balance_after=user.balance,
            related_account=recipient.account_number
        )

        # Recipient transaction
        recipient_transaction = Transaction(
            user_id=recipient.id,
            transaction_type="TRANSFER_IN",
            amount=amount,
            balance_after=recipient.balance,
            related_account=user.account_number
        )

        db.session.add(sender_transaction)
        db.session.add(recipient_transaction)

        db.session.commit()

        return redirect("/dashboard")

    return render_template(
        "transfer.html",
        user=user
    )


# ==================================================
# TRANSACTION HISTORY
# ==================================================

@customer.route("/transactions")
def transactions():

    # ==============================================
    # CHECK LOGIN
    # ==============================================

    if "user_id" not in session:

        return redirect("/login")


    # ==============================================
    # GET LOGGED-IN USER
    # ==============================================

    user = db.session.get(
        User,
        session["user_id"]
    )


    # User no longer exists

    if not user:

        session.clear()

        return redirect("/login")


    # ==============================================
    # GET USER TRANSACTIONS
    # ==============================================

    transactions = Transaction.query.filter_by(

        user_id=user.id

    ).order_by(

        Transaction.created_at.desc()

    ).all()


    # ==============================================
    # CALCULATE TOTAL DEPOSITS
    # ==============================================

    total_deposits = sum(

        (
            transaction.amount

            for transaction in transactions

            if transaction.transaction_type == "DEPOSIT"
        ),

        Decimal("0.00")

    )


    # ==============================================
    # CALCULATE TOTAL WITHDRAWALS
    # ==============================================

    total_withdrawals = sum(

        (
            transaction.amount

            for transaction in transactions

            if transaction.transaction_type == "WITHDRAW"
        ),

        Decimal("0.00")

    )

    net_activity = total_deposits - total_withdrawals

    # ==============================================
    # TOTAL TRANSACTION COUNT
    # ==============================================

    transaction_count = len(
        transactions
    )


    # ==============================================
    # SHOW TRANSACTION PAGE
    # ==============================================

    return render_template(

        "transactions.html",

        user=user,

        transactions=transactions,

        total_deposits=total_deposits,

        total_withdrawals=total_withdrawals,

        net_activity=net_activity,

        transaction_count=transaction_count

    )

@customer.route("/check-balance")
def check_balance():

    if "user_id" not in session:
        return redirect("/login")

    user = User.query.get(session["user_id"])

    return render_template("check_balance.html", balance=user.balance)

@customer.route("/faq")
def faq():

    if "user_id" not in session:
        return redirect("/login")

    return render_template("faq.html")
