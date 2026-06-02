from dataclasses import dataclass
from datetime import datetime

from app.shared.domain.model.base_entity import BaseEntity


@dataclass
class PaymentPeriod(BaseEntity):
    """
    Represents a payment period in the amortization schedule of a loan. It contains details about the payment for that period, including the interest amount, amortization amount, insurance amounts, total payment, and the final balance at the end of the period. It also indicates whether the period is a balloon payment or a grace period.

    Attributes:
        period_number (int): The number of the payment period (e.g., 1 for the first period).
        current_balance (float): The outstanding balance at the beginning of the period.
        interest_amount (float): The amount of interest paid during the period.
        amortization_amount (float): The amount of principal paid during the period.
        mortgage_protection_insurance_amount (float): The amount paid for mortgage protection insurance during the period.
        vehicular_insurance_amount (float): The amount paid for vehicular insurance during the period.
        total_payment (float): The total payment made during the period, including interest, amortization, and insurance amounts.
        final_balance_at_end_of_period (float): The outstanding balance at the end of the period after making the payment.
        net_flow (float): The net cash flow for the period, calculated as total payment minus any inflows.
        is_balloon (bool): Indicates whether this payment is a balloon payment.
        is_grace_period (bool): Indicates whether this period is a grace period where no payments are made.
        payment_date (datetime): The date on which the payment is made.
        payment_schedule_id (str): The ID of the payment schedule that this payment period belongs to.
    """
    period_number: int
    current_balance: float
    interest_amount: float
    amortization_amount: float
    mortgage_protection_insurance_amount: float
    vehicular_insurance_amount: float
    total_payment: float
    final_balance_at_end_of_period: float
    net_flow: float
    is_balloon: bool
    is_grace_period: bool
    payment_date: datetime
    payment_schedule_id: str