from dataclasses import dataclass

from app.shared.domain.model.base_entity import BaseEntity


@dataclass
class LoanParameters(BaseEntity):
    """
    LoanParameters is a class that represents the parameters of a loan. It contains the following attributes:

    Attributes:
        bank_entity (str): The name of the bank entity that provides the loan.
        credit_term_in_months (int): The term of the loan in months.
        initial_payment_amount (float): The amount of the initial payment for the loan.
        credit_price (float): The price of the credit for the loan. It is the price of the vehicle.
        financed_amount (float): The amount of the loan that is financed.
        payment_frequency (str): The frequency of the payments for the loan. It can be "monthly", "biweekly", or "weekly".
        tea_percentage (float): The annual effective rate (TEA) percentage for the loan.
        balloon_payment_percentage (float): The percentage of the balloon payment for the loan. It is the percentage of the financed amount that will be paid at the end of the loan term.
        vehicular_insurance_enabled (bool): A boolean that indicates if the vehicular insurance is enabled for the loan.
        vehicular_insurance_amount (float): The amount of the vehicular insurance for the loan.
        mortgage_protection_insurance_enabled (bool): A boolean that indicates if the mortgage protection insurance is enabled for the loan.
        mortgage_protection_insurance_amount (float): The amount of the mortgage protection insurance for the loan.
        grace_period_enabled (bool): A boolean that indicates if the grace period is enabled for the loan.
        grace_period_type (str): The type of the grace period for the loan. It can be "total" or "partial".
        grace_period_in_months (int): The number of months of the grace period for the loan.
        vehicle_id (str): The ID of the vehicle that is being financed with the loan.
        user_id (str): The ID of the user that is taking the loan.
    """
    bank_entity: str
    credit_term_in_months: int
    initial_payment_amount: float
    credit_price: float
    financed_amount: float
    payment_frequency: str
    tea_percentage: float
    balloon_payment_percentage: float
    vehicular_insurance_enabled: bool
    vehicular_insurance_amount: float
    mortgage_protection_insurance_enabled: bool
    mortgage_protection_insurance_amount: float
    grace_period_enabled: bool
    grace_period_type: str
    grace_period_in_months: int
    vehicle_id: str
    user_id: str