import strawberry
from app.features.fraud_features import (
    avg_transaction_amount,
    transaction_velocity
)

@strawberry.type
class FraudFeatures:
    avg_transaction_amount: float
    transaction_velocity: int

@strawberry.type
class FraudQuery:
    @strawberry.field
    def fraud_features(self, user_id: int) -> FraudFeatures:
        return FraudFeatures(
            avg_transaction_amount=avg_transaction_amount(user_id),
            transaction_velocity=transaction_velocity(user_id)
        )
