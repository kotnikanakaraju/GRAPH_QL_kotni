from fastapi import FastAPI 
from strawberry.fastapi import GraphQLRouter 
from app.schema.root_schema import schema

app = FastAPI(title="Kafka + GraphQL Feature Store")

graphql_app = GraphQLRouter(schema)
app.include_router(graphql_app, prefix="/graphql")