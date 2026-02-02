import strawberry 
from app.schema.engagement_schema import EngagementQuery 
from app.schema.fraud_schema import FraudQuery 

@strawberry.type 
class Query(EngagementQuery,FraudQuery):
    pass 

schema=strawberry.Schema(query=Query)
