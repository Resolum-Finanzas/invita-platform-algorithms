from dataclasses import dataclass

from app.shared.domain.model.base_entity import BaseEntity


@dataclass
class LoanSimulation(BaseEntity):
    """
    LoanSimulation is a class that represents the results of a loan simulation. It contains the following attributes:

    Attributes:
        tcea_percentage (float): The annual effective cost rate (TCEA) percentage for the loan simulation.
        ballon_payment_amount (float): The amount of the balloon payment for the loan simulation.
        van (float): The net present value (VAN) of the loan simulation.
        tir (float): The internal rate of return (TIR) of the loan simulation.
        grace_interest (float): The amount of interest that is paid during the grace period for the loan simulation.
        loan_parameters_id (str): The ID of the loan parameters that were used for the loan simulation.
        payment_schedule_id (str): The ID of the payment schedule that was generated for the loan simulation.
        user_id (str): The ID of the user that performed the loan simulation.
    """
    tcea_percentage: float
    ballon_payment_amount: float
    van: float
    tir: float
    grace_interest: float
    loan_parameters_id: str
    payment_schedule_id: str
    user_id: str
