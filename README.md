# Insurance Policy Management System

A Python-based command-line application for managing insurance policyholders, policy products, and payments.

---

## Project Structure

```
insurance_system/
├── product.py          # Product class – policy product management
├── policyholder.py     # Policyholder class – member management
├── payment.py          # Payment class – payment processing & tracking
├── main.py             # Demonstration script (entry point)
└── README.md           # This file
```

---

## Features

### Product Management (`product.py`)
- Create new policy products with premium and coverage details
- Update product name, description, premium, coverage, and category
- Suspend or remove a product from the catalogue
- Reactivate a previously suspended product

### Policyholder Management (`policyholder.py`)
- Register new policyholders (transitions from `Pending` → `Active`)
- Suspend an active policyholder (with reason tracking)
- Reactivate a suspended policyholder
- Enrol or unenrol policyholders from products
- Link payment records to a policyholder
- View total amount paid and outstanding balance

### Payment Management (`payment.py`)
- Create payment records linked to a policyholder and product
- Process payments (validates full amount including any penalties)
- Send payment reminders (with overdue detection)
- Apply late-payment penalties (default 5%)
- Waive penalties when appropriate
- Track payment status: `Pending`, `Completed`, `Failed`, `Overdue`, `Waived`

---

## Requirements

- **Python 3.8** or higher
- No third-party packages required (standard library only)

---

## How to Run

1. **Clone or unzip** the project folder.

2. **Navigate** to the project directory:
   ```bash
   cd insurance_system
   ```

3. **Run the demonstration script**:
   ```bash
   python main.py
   ```

   This will execute the full demonstration, including:
   - Creating three policy products
   - Registering three policyholders
   - Enrolling policyholders in products
   - Processing payments (on-time and overdue with penalties)
   - Displaying full account details for two policyholders

---

## Class Overview

### `Product`
| Method | Description |
|---|---|
| `update_product(...)` | Update one or more product fields |
| `suspend_product()` | Deactivate the product |
| `reactivate_product()` | Re-enable a suspended product |
| `remove_product()` | Permanently remove from catalogue |
| `get_details()` | Return a dict of all product information |

### `Policyholder`
| Method | Description |
|---|---|
| `register()` | Activate a new member account |
| `suspend(reason)` | Suspend account with a reason |
| `reactivate()` | Restore a suspended account |
| `enroll_in_product(product)` | Enrol member in a policy product |
| `unenroll_from_product(product_id)` | Remove enrolment |
| `add_payment(payment)` | Link a payment record |
| `get_payment_history()` | Return list of all payment records |
| `get_total_paid()` | Sum of all completed payments |
| `get_outstanding_balance()` | Sum of pending/overdue amounts |
| `get_details()` | Return a dict of full account details |

### `Payment`
| Method | Description |
|---|---|
| `process_payment(amount)` | Record and validate a payment |
| `send_reminder()` | Generate a reminder message |
| `apply_penalty()` | Apply overdue penalty (5%) |
| `waive_penalty()` | Remove applied penalty |
| `get_details()` | Return a dict of payment details |

---

## Sample Output (excerpt)

```
=================================================================
  1. PRODUCT MANAGEMENT
=================================================================

  >> Creating Policy Products
  -------------------------------------------------------
    Created: Product[PRD-001] | ComprehensiveCare Health Plan | Health | Premium: GHS 250.00 | Active
    ...

=================================================================
  5. POLICYHOLDER ACCOUNT DETAILS
=================================================================

  >> Account Details: Ama Mensah
  -------------------------------------------------------
    Policyholder ID          : PH-1001
    Full Name                : Ama Mensah
    Email                    : ama.mensah@email.com
    ...
    Total Amount Paid        : GHS 455.00
    Outstanding Balance      : GHS 0.00
```

---

## Design Decisions

- **Separate files** for each class keeps responsibilities clearly separated (Single Responsibility Principle).
- **Enumerations** (`PolicyholderStatus`, `PaymentStatus`) make status comparisons explicit and safe.
- **No external dependencies** – the system runs on Python's standard library, making it portable and easy to assess.
- **GHS (Ghanaian Cedi)** used as the currency throughout.
