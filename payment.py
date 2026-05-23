"""
payment.py - Payment Management
Insurance Policy Management System
"""

from datetime import datetime, timedelta
from enum import Enum


class PaymentStatus(Enum):
    """Enumeration for payment statuses."""
    PENDING = "Pending"
    COMPLETED = "Completed"
    FAILED = "Failed"
    OVERDUE = "Overdue"
    WAIVED = "Waived"


class Payment:
    """
    Represents a payment record for a policyholder's premium.

    Attributes:
        payment_id (str): Unique payment identifier.
        policyholder_id (str): ID of the policyholder making the payment.
        product_id (str): ID of the policy product being paid for.
        amount_due (float): The amount owed for this payment.
        amount_paid (float): The amount actually paid.
        due_date (datetime): The date by which payment is due.
        payment_date (datetime | None): The date payment was made.
        status (PaymentStatus): Current payment status.
        penalty_rate (float): Penalty rate applied to overdue payments (default 5%).
        penalty_amount (float): Calculated penalty for overdue payments.
        reminder_sent (bool): Whether a payment reminder has been sent.
        notes (str): Any additional notes about the payment.
    """

    PENALTY_RATE = 0.05  # 5% penalty on overdue payments

    def __init__(self, payment_id: str, policyholder_id: str,
                 product_id: str, amount_due: float, due_date: datetime):
        """
        Initialise a new Payment instance.

        Args:
            payment_id (str): Unique payment identifier.
            policyholder_id (str): Policyholder's ID.
            product_id (str): Product ID being paid for.
            amount_due (float): The premium amount due.
            due_date (datetime): Payment due date.
        """
        self.payment_id = payment_id
        self.policyholder_id = policyholder_id
        self.product_id = product_id
        self.amount_due = amount_due
        self.amount_paid = 0.0
        self.due_date = due_date
        self.payment_date = None
        self.status = PaymentStatus.PENDING
        self.penalty_rate = self.PENALTY_RATE
        self.penalty_amount = 0.0
        self.reminder_sent = False
        self.notes = ""

    def process_payment(self, amount: float) -> str:
        """
        Process a payment for this record.

        Args:
            amount (float): The amount being paid.

        Returns:
            str: Result message of the payment attempt.
        """
        if self.status == PaymentStatus.COMPLETED:
            return f"Payment {self.payment_id} has already been completed."

        if amount <= 0:
            raise ValueError("Payment amount must be greater than zero.")

        total_due = self.amount_due + self.penalty_amount

        if amount < total_due:
            return (f"Insufficient payment. Amount due (including penalty): "
                    f"GHS {total_due:.2f}. You paid: GHS {amount:.2f}.")

        self.amount_paid = amount
        self.payment_date = datetime.now()
        self.status = PaymentStatus.COMPLETED
        excess = amount - total_due
        msg = (f"Payment of GHS {amount:.2f} processed successfully for "
               f"Payment ID: {self.payment_id}.")
        if excess > 0:
            msg += f" Excess payment of GHS {excess:.2f} will be credited."
        return msg

    def send_reminder(self) -> str:
        """
        Send a payment reminder to the policyholder.

        Returns:
            str: Reminder message content.
        """
        if self.status == PaymentStatus.COMPLETED:
            return f"No reminder needed. Payment {self.payment_id} is already completed."

        days_until_due = (self.due_date - datetime.now()).days
        self.reminder_sent = True

        if days_until_due < 0:
            msg = (f"[OVERDUE REMINDER] Payment {self.payment_id} for Policyholder "
                   f"{self.policyholder_id} was due on "
                   f"{self.due_date.strftime('%Y-%m-%d')}. "
                   f"Amount due: GHS {self.amount_due + self.penalty_amount:.2f} "
                   f"(includes penalty). Please pay immediately.")
        else:
            msg = (f"[PAYMENT REMINDER] Payment {self.payment_id} for Policyholder "
                   f"{self.policyholder_id} is due on "
                   f"{self.due_date.strftime('%Y-%m-%d')} "
                   f"({days_until_due} day(s) remaining). "
                   f"Amount due: GHS {self.amount_due:.2f}.")

        return msg

    def apply_penalty(self) -> str:
        """
        Apply a late payment penalty if the payment is overdue.

        Returns:
            str: Message about penalty application.
        """
        if self.status == PaymentStatus.COMPLETED:
            return f"Payment {self.payment_id} is already completed. No penalty applicable."

        if datetime.now() > self.due_date:
            self.penalty_amount = round(self.amount_due * self.penalty_rate, 2)
            self.status = PaymentStatus.OVERDUE
            return (f"Penalty of GHS {self.penalty_amount:.2f} "
                    f"({self.penalty_rate * 100:.0f}%) applied to Payment {self.payment_id}. "
                    f"Total amount now due: GHS {self.amount_due + self.penalty_amount:.2f}.")
        else:
            return (f"Payment {self.payment_id} is not yet overdue. "
                    f"Due date: {self.due_date.strftime('%Y-%m-%d')}.")

    def waive_penalty(self) -> str:
        """
        Waive any penalties applied to this payment.

        Returns:
            str: Confirmation message.
        """
        if self.penalty_amount == 0:
            return f"No penalty to waive for Payment {self.payment_id}."
        waived = self.penalty_amount
        self.penalty_amount = 0.0
        if self.status == PaymentStatus.OVERDUE:
            self.status = PaymentStatus.PENDING
        return (f"Penalty of GHS {waived:.2f} waived for Payment {self.payment_id}. "
                f"Amount due is now GHS {self.amount_due:.2f}.")

    def get_details(self) -> dict:
        """
        Retrieve full payment details as a dictionary.

        Returns:
            dict: Payment details.
        """
        return {
            "Payment ID": self.payment_id,
            "Policyholder ID": self.policyholder_id,
            "Product ID": self.product_id,
            "Amount Due": f"GHS {self.amount_due:.2f}",
            "Penalty Amount": f"GHS {self.penalty_amount:.2f}",
            "Total Due": f"GHS {self.amount_due + self.penalty_amount:.2f}",
            "Amount Paid": f"GHS {self.amount_paid:.2f}",
            "Due Date": self.due_date.strftime("%Y-%m-%d"),
            "Payment Date": self.payment_date.strftime("%Y-%m-%d %H:%M:%S") if self.payment_date else "Not yet paid",
            "Status": self.status.value,
            "Reminder Sent": "Yes" if self.reminder_sent else "No",
            "Notes": self.notes if self.notes else "None",
        }

    def __str__(self):
        return (f"Payment[{self.payment_id}] | Policyholder: {self.policyholder_id} | "
                f"Due: GHS {self.amount_due:.2f} | Status: {self.status.value}")

    def __repr__(self):
        return (f"Payment(payment_id='{self.payment_id}', "
                f"policyholder_id='{self.policyholder_id}', "
                f"amount_due={self.amount_due}, status='{self.status.value}')")
