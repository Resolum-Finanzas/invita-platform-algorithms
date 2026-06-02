from dataclasses import dataclass

from app.shared.domain.model.base_entity import BaseEntity


@dataclass
class PaymentSchedule(BaseEntity):
    """
    Represents the payment schedule for a loan, including total interest, amortization, insurance, and payments.

    Attributes:
        total_interest (float): The total interest paid on the loan.
        total_amortization (float): The total principal paid on the loan.
        total_mortgage_protection_insurance (float): The total amount of mortgage protection insurance paid on the loan.
        total_vehicular_insurance (float): The total amount of vehicular insurance paid on the loan.
        total_payment (float): The total amount paid on the loan, including interest, amortization, and insurance.
        total_grace_interest (float): The total amount of interest paid during the grace period.
    """
    total_interest: float
    total_amortization: float
    total_mortgage_protection_insurance: float
    total_vehicular_insurance: float
    total_payment: float
    total_grace_interest: float