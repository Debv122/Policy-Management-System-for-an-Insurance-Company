"""
main.py - Demonstration Script
Insurance Policy Management System

This script demonstrates all core functionality:
  - Product creation, updating, and suspension
  - Policyholder registration, suspension, and reactivation
  - Payment processing, reminders, and penalties
  - Displaying full account details for two policyholders
"""

from datetime import datetime, timedelta
from product import Product
from policyholder import Policyholder
from payment import Payment, PaymentStatus


# ──────────────────────────────────────────────
# HELPER UTILITIES
# ──────────────────────────────────────────────

def section(title: str):
    """Print a clearly visible section header."""
    width = 65
    print("\n" + "=" * width)
    print(f"  {title.upper()}")
    print("=" * width)


def subsection(title: str):
    """Print a subsection header."""
    print(f"\n  >> {title}")
    print("  " + "-" * 55)


def print_dict(d: dict, indent: int = 4):
    """Pretty-print a dictionary."""
    pad = " " * indent
    for key, value in d.items():
        if isinstance(value, list):
            print(f"{pad}{key}:")
            for item in value:
                print(f"{pad}    - {item}")
        else:
            print(f"{pad}{key:<25}: {value}")


# ══════════════════════════════════════════════
# 1.  PRODUCT MANAGEMENT
# ══════════════════════════════════════════════
section("1. Product Management")

subsection("Creating Policy Products")

health_plan = Product(
    product_id="PRD-001",
    name="ComprehensiveCare Health Plan",
    description="Full medical cover including outpatient, inpatient, and dental.",
    premium=250.00,
    coverage_amount=50_000.00,
    category="Health"
)

life_plan = Product(
    product_id="PRD-002",
    name="SecureLife Term Plan",
    description="Life insurance providing financial protection for your family.",
    premium=180.00,
    coverage_amount=200_000.00,
    category="Life"
)

auto_plan = Product(
    product_id="PRD-003",
    name="DriveSafe Auto Cover",
    description="Comprehensive vehicle insurance with roadside assistance.",
    premium=120.00,
    coverage_amount=30_000.00,
    category="Auto"
)

for product in [health_plan, life_plan, auto_plan]:
    print(f"    Created: {product}")

subsection("Updating a Product's Premium")
print(f"    Before: {health_plan}")
result = health_plan.update_product(premium=275.00,
                                    description="Full cover including optometry.")
print(f"    {result}")
print(f"    After:  {health_plan}")

subsection("Suspending a Product")
result = auto_plan.suspend_product()
print(f"    {result}")
print(f"    Status: {auto_plan}")

subsection("Reactivating a Product")
result = auto_plan.reactivate_product()
print(f"    {result}")

subsection("Removing a Product")
temp_product = Product("PRD-099", "Temp Plan", "Temporary.", 50.0, 1000.0, "Misc")
result = temp_product.remove_product()
print(f"    {result}")


# ══════════════════════════════════════════════
# 2.  POLICYHOLDER MANAGEMENT
# ══════════════════════════════════════════════
section("2. Policyholder Management")

subsection("Registering New Policyholders")

ph1 = Policyholder(
    policyholder_id="PH-1001",
    first_name="Ama",
    last_name="Mensah",
    email="ama.mensah@email.com",
    phone="+233 24 111 2233",
    date_of_birth="1990-03-15",
    address="12 Cantonments Road, Accra, Ghana"
)

ph2 = Policyholder(
    policyholder_id="PH-1002",
    first_name="Kweku",
    last_name="Asante",
    email="kweku.asante@email.com",
    phone="+233 20 456 7890",
    date_of_birth="1985-07-22",
    address="45 Tema Motorway, Tema, Ghana"
)

# Third policyholder used to demonstrate suspension/reactivation
ph3 = Policyholder(
    policyholder_id="PH-1003",
    first_name="Abena",
    last_name="Osei",
    email="abena.osei@email.com",
    phone="+233 27 333 4455",
    date_of_birth="1995-11-08",
    address="8 Spintex Road, Accra, Ghana"
)

for ph in [ph1, ph2, ph3]:
    print(f"    {ph.register()}")

subsection("Suspending a Policyholder")
result = ph3.suspend(reason="Non-payment of premiums for 3 consecutive months")
print(f"    {result}")

subsection("Reactivating a Policyholder")
result = ph3.reactivate()
print(f"    {result}")


# ══════════════════════════════════════════════
# 3.  ENROLLING POLICYHOLDERS IN PRODUCTS
# ══════════════════════════════════════════════
section("3. Product Enrolment")

subsection("Enrolling Policyholders")

print(f"    {ph1.enroll_in_product(health_plan)}")
print(f"    {ph1.enroll_in_product(life_plan)}")
print(f"    {ph2.enroll_in_product(health_plan)}")

# Attempt duplicate enrolment
print(f"    {ph1.enroll_in_product(health_plan)}")


# ══════════════════════════════════════════════
# 4.  PAYMENT MANAGEMENT
# ══════════════════════════════════════════════
section("4. Payment Management")

# ── Ama Mensah – Health Plan payment (on time) ──────────────
subsection("Creating Payment Records for Ama Mensah")

pay1 = Payment(
    payment_id="PAY-5001",
    policyholder_id=ph1.policyholder_id,
    product_id=health_plan.product_id,
    amount_due=health_plan.premium,
    due_date=datetime.now() + timedelta(days=10)   # due in 10 days
)

pay2 = Payment(
    payment_id="PAY-5002",
    policyholder_id=ph1.policyholder_id,
    product_id=life_plan.product_id,
    amount_due=life_plan.premium,
    due_date=datetime.now() + timedelta(days=5)    # due in 5 days
)

ph1.add_payment(pay1)
ph1.add_payment(pay2)

print(f"    Sending reminder: {pay1.send_reminder()}")
print(f"    Sending reminder: {pay2.send_reminder()}")

print(f"\n    Processing payment for {ph1.full_name}:")
result = pay1.process_payment(amount=275.00)
print(f"    {result}")
result = pay2.process_payment(amount=180.00)
print(f"    {result}")

# ── Kweku Asante – Health Plan payment (overdue with penalty) ──
subsection("Creating Payment Records for Kweku Asante")

pay3 = Payment(
    payment_id="PAY-5003",
    policyholder_id=ph2.policyholder_id,
    product_id=health_plan.product_id,
    amount_due=health_plan.premium,
    due_date=datetime.now() - timedelta(days=7)    # already overdue (7 days ago)
)

ph2.add_payment(pay3)

print(f"    Sending overdue reminder: {pay3.send_reminder()}")
print(f"    Applying penalty:         {pay3.apply_penalty()}")
print(f"\n    Attempting insufficient payment:")
print(f"    {pay3.process_payment(amount=275.00)}")   # short by penalty
print(f"\n    Processing full payment (including penalty):")
total_with_penalty = pay3.amount_due + pay3.penalty_amount
print(f"    {pay3.process_payment(amount=total_with_penalty)}")

subsection("Waiving a Penalty (demonstration)")
pay_demo = Payment(
    payment_id="PAY-5099",
    policyholder_id=ph2.policyholder_id,
    product_id=health_plan.product_id,
    amount_due=275.00,
    due_date=datetime.now() - timedelta(days=3)
)
pay_demo.apply_penalty()
print(f"    After penalty:  Total due = GHS {pay_demo.amount_due + pay_demo.penalty_amount:.2f}")
print(f"    {pay_demo.waive_penalty()}")


# ══════════════════════════════════════════════
# 5.  ACCOUNT DETAILS – DEMONSTRATION
# ══════════════════════════════════════════════
section("5. Policyholder Account Details")

for policyholder in [ph1, ph2]:
    subsection(f"Account Details: {policyholder.full_name}")
    print_dict(policyholder.get_details())

    if policyholder.payments:
        print(f"\n    {'─'*50}")
        print(f"    Payment History:")
        for payment in policyholder.get_payment_history():
            print()
            print_dict(payment, indent=6)


# ══════════════════════════════════════════════
# 6.  PRODUCT CATALOGUE
# ══════════════════════════════════════════════
section("6. Product Catalogue")

for product in [health_plan, life_plan, auto_plan]:
    subsection(f"Product: {product.name}")
    print_dict(product.get_details())


print("\n" + "=" * 65)
print("  DEMONSTRATION COMPLETE")
print("=" * 65 + "\n")
