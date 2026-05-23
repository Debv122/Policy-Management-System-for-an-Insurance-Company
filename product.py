"""
product.py - Policy Product Management
Insurance Policy Management System
"""

from datetime import datetime


class Product:
    """
    Represents an insurance policy product.

    Attributes:
        product_id (str): Unique identifier for the product.
        name (str): Name of the product.
        description (str): Description of the product.
        premium (float): Monthly premium amount.
        coverage_amount (float): Maximum coverage/payout amount.
        category (str): Category of insurance (e.g., Health, Life, Auto).
        is_active (bool): Whether the product is currently active/available.
        created_at (datetime): Timestamp when the product was created.
        updated_at (datetime): Timestamp of the last update.
    """

    def __init__(self, product_id: str, name: str, description: str,
                 premium: float, coverage_amount: float, category: str):
        """
        Initialise a new Product instance.

        Args:
            product_id (str): Unique product identifier.
            name (str): Product name.
            description (str): Product description.
            premium (float): Monthly premium cost.
            coverage_amount (float): Maximum coverage amount.
            category (str): Insurance category.
        """
        self.product_id = product_id
        self.name = name
        self.description = description
        self.premium = premium
        self.coverage_amount = coverage_amount
        self.category = category
        self.is_active = True
        self.created_at = datetime.now()
        self.updated_at = datetime.now()

    def update_product(self, name: str = None, description: str = None,
                       premium: float = None, coverage_amount: float = None,
                       category: str = None):
        """
        Update product details. Only fields provided (not None) will be updated.

        Args:
            name (str, optional): New product name.
            description (str, optional): New description.
            premium (float, optional): New premium amount.
            coverage_amount (float, optional): New coverage amount.
            category (str, optional): New category.

        Returns:
            str: Confirmation message.
        """
        if name is not None:
            self.name = name
        if description is not None:
            self.description = description
        if premium is not None:
            if premium <= 0:
                raise ValueError("Premium must be greater than zero.")
            self.premium = premium
        if coverage_amount is not None:
            if coverage_amount <= 0:
                raise ValueError("Coverage amount must be greater than zero.")
            self.coverage_amount = coverage_amount
        if category is not None:
            self.category = category

        self.updated_at = datetime.now()
        return f"Product '{self.name}' (ID: {self.product_id}) updated successfully."

    def suspend_product(self):
        """
        Suspend (deactivate) the product so it is no longer available.

        Returns:
            str: Confirmation or warning message.
        """
        if not self.is_active:
            return f"Product '{self.name}' is already suspended."
        self.is_active = False
        self.updated_at = datetime.now()
        return f"Product '{self.name}' (ID: {self.product_id}) has been suspended."

    def reactivate_product(self):
        """
        Reactivate a previously suspended product.

        Returns:
            str: Confirmation or warning message.
        """
        if self.is_active:
            return f"Product '{self.name}' is already active."
        self.is_active = True
        self.updated_at = datetime.now()
        return f"Product '{self.name}' (ID: {self.product_id}) has been reactivated."

    def remove_product(self):
        """
        Permanently remove/deactivate the product (alias for suspend with a note).

        Returns:
            str: Confirmation message.
        """
        self.is_active = False
        self.updated_at = datetime.now()
        return f"Product '{self.name}' (ID: {self.product_id}) has been removed from the catalogue."

    def get_details(self) -> dict:
        """
        Retrieve full product details as a dictionary.

        Returns:
            dict: Product details.
        """
        return {
            "Product ID": self.product_id,
            "Name": self.name,
            "Description": self.description,
            "Category": self.category,
            "Monthly Premium": f"GHS {self.premium:.2f}",
            "Coverage Amount": f"GHS {self.coverage_amount:,.2f}",
            "Status": "Active" if self.is_active else "Suspended/Removed",
            "Created At": self.created_at.strftime("%Y-%m-%d %H:%M:%S"),
            "Last Updated": self.updated_at.strftime("%Y-%m-%d %H:%M:%S"),
        }

    def __str__(self):
        status = "Active" if self.is_active else "Inactive"
        return (f"Product[{self.product_id}] | {self.name} | "
                f"{self.category} | Premium: GHS {self.premium:.2f} | {status}")

    def __repr__(self):
        return (f"Product(product_id='{self.product_id}', name='{self.name}', "
                f"premium={self.premium}, is_active={self.is_active})")
