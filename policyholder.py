"""
policyholder.py - Policyholder Management
Insurance Policy Management System
"""

from datetime import datetime
from enum import Enum


class PolicyholderStatus(Enum):
    """Enumeration for policyholder account statuses."""
    ACTIVE = "Active"
    SUSPENDED = "Suspended"
    PENDING = "Pending Registration"


class Policyholder:
    """
    Represents an insurance policyholder (member/customer).

    Attributes:
        policyholder_id (str): Unique identifier for the policyholder.
        first_name (str): Policyholder's first name.
        last_name (str): Policyholder's last name.
        email (str): Email address.
        phone (str): Phone number.
        date_of_birth (str): Date of birth (YYYY-MM-DD format).
        address (str): Residential address.
        status (PolicyholderStatus): Current account status.
        enrolled_products (list): List of product IDs the holder is enrolled in.
        payments (list): List of Payment objects linked to this policyholder.
        registered_at (datetime): When the account was registered.
        updated_at (datetime): When the account was last updated.
        suspension_reason (str): Reason for suspension, if applicable.
    """

    def __init__(self, policyholder_id: str, first_name: str, last_name: str,
                 email: str, phone: str, date_of_birth: str, address: str):
        """
        Initialise a new Policyholder instance.

        Args:
            policyholder_id (str): Unique identifier.
            first_name (str): First name.
            last_name (str): Last name.
            email (str): Email address.
            phone (str): Phone number.
            date_of_birth (str): Date of birth (YYYY-MM-DD).
            address (str): Residential address.
        """
        self.policyholder_id = policyholder_id
        self.first_name = first_name
        self.last_name = last_name
        self.email = email
        self.phone = phone
        self.date_of_birth = date_of_birth
        self.address = address
        self.status = PolicyholderStatus.PENDING
        self.enrolled_products = []   # List of product_ids
        self.payments = []            # List of Payment objects
        self.registered_at = datetime.now()
        self.updated_at = datetime.now()
        self.suspension_reason = ""

    @property
    def full_name(self) -> str:
        """Return the policyholder's full name."""
        return f"{self.first_name} {self.last_name}"

    def register(self) -> str:
        """
        Register and activate a new policyholder account.

        Returns:
            str: Confirmation or warning message.
        """
        if self.status == PolicyholderStatus.ACTIVE:
            return f"Policyholder '{self.full_name}' is already registered and active."
        self.status = PolicyholderStatus.ACTIVE
        self.updated_at = datetime.now()
        return (f"Policyholder '{self.full_name}' (ID: {self.policyholder_id}) "
                f"has been successfully registered.")

    def suspend(self, reason: str = "Unspecified") -> str:
        """
        Suspend a policyholder's account.

        Args:
            reason (str): The reason for suspension.

        Returns:
            str: Confirmation or warning message.
        """
        if self.status == PolicyholderStatus.SUSPENDED:
            return f"Policyholder '{self.full_name}' is already suspended."
        self.status = PolicyholderStatus.SUSPENDED
        self.suspension_reason = reason
        self.updated_at = datetime.now()
        return (f"Policyholder '{self.full_name}' (ID: {self.policyholder_id}) "
                f"has been suspended. Reason: {reason}.")

    def reactivate(self) -> str:
        """
        Reactivate a suspended policyholder's account.

        Returns:
            str: Confirmation or warning message.
        """
        if self.status == PolicyholderStatus.ACTIVE:
            return f"Policyholder '{self.full_name}' is already active."
        self.status = PolicyholderStatus.ACTIVE
        self.suspension_reason = ""
        self.updated_at = datetime.now()
        return (f"Policyholder '{self.full_name}' (ID: {self.policyholder_id}) "
                f"has been reactivated successfully.")

    def enroll_in_product(self, product) -> str:
        """
        Enroll the policyholder in a policy product.

        Args:
            product (Product): The product to enrol in.

        Returns:
            str: Confirmation or error message.
        """
        if self.status != PolicyholderStatus.ACTIVE:
            return (f"Cannot enrol '{self.full_name}': account is not active "
                    f"(current status: {self.status.value}).")
        if not product.is_active:
            return f"Cannot enrol in '{product.name}': product is not active."
        if product.product_id in self.enrolled_products:
            return (f"'{self.full_name}' is already enrolled in "
                    f"product '{product.name}'.")
        self.enrolled_products.append(product.product_id)
        self.updated_at = datetime.now()
        return (f"'{self.full_name}' has been enrolled in "
                f"'{product.name}' (Product ID: {product.product_id}).")

    def unenroll_from_product(self, product_id: str) -> str:
        """
        Remove the policyholder from a policy product.

        Args:
            product_id (str): The ID of the product to unenrol from.

        Returns:
            str: Confirmation or error message.
        """
        if product_id not in self.enrolled_products:
            return (f"'{self.full_name}' is not enrolled in "
                    f"product ID '{product_id}'.")
        self.enrolled_products.remove(product_id)
        self.updated_at = datetime.now()
        return (f"'{self.full_name}' has been unenrolled from "
                f"product ID '{product_id}'.")

    def add_payment(self, payment) -> str:
        """
        Link a payment record to this policyholder.

        Args:
            payment (Payment): The payment object to associate.

        Returns:
            str: Confirmation message.
        """
        self.payments.append(payment)
        return (f"Payment {payment.payment_id} added to "
                f"'{self.full_name}' account.")

    def get_payment_history(self) -> list:
        """
        Return the full payment history for this policyholder.

        Returns:
            list: List of payment detail dictionaries.
        """
        return [p.get_details() for p in self.payments]

    def get_total_paid(self) -> float:
        """
        Calculate total amount paid by this policyholder.

        Returns:
            float: Sum of all completed payments.
        """
        from payment import PaymentStatus
        return sum(p.amount_paid for p in self.payments
                   if p.status == PaymentStatus.COMPLETED)

    def get_outstanding_balance(self) -> float:
        """
        Calculate any outstanding (unpaid) balances.

        Returns:
            float: Sum of all pending/overdue amounts.
        """
        from payment import PaymentStatus
        return sum(
            p.amount_due + p.penalty_amount
            for p in self.payments
            if p.status in (PaymentStatus.PENDING, PaymentStatus.OVERDUE)
        )

    def get_details(self) -> dict:
        """
        Retrieve full policyholder account details.

        Returns:
            dict: Account details.
        """
        return {
            "Policyholder ID": self.policyholder_id,
            "Full Name": self.full_name,
            "Email": self.email,
            "Phone": self.phone,
            "Date of Birth": self.date_of_birth,
            "Address": self.address,
            "Account Status": self.status.value,
            "Suspension Reason": self.suspension_reason if self.suspension_reason else "N/A",
            "Enrolled Products": self.enrolled_products if self.enrolled_products else ["None"],
            "Total Payments Made": len(self.payments),
            "Total Amount Paid": f"GHS {self.get_total_paid():.2f}",
            "Outstanding Balance": f"GHS {self.get_outstanding_balance():.2f}",
            "Registered At": self.registered_at.strftime("%Y-%m-%d %H:%M:%S"),
            "Last Updated": self.updated_at.strftime("%Y-%m-%d %H:%M:%S"),
        }

    def __str__(self):
        return (f"Policyholder[{self.policyholder_id}] | {self.full_name} | "
                f"{self.email} | Status: {self.status.value}")

    def __repr__(self):
        return (f"Policyholder(id='{self.policyholder_id}', "
                f"name='{self.full_name}', status='{self.status.value}')")
