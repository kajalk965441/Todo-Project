import graphene
from todos.schema import Query as TodoQuery, Mutation as TodoMutation

class Query(TodoQuery, graphene.ObjectType):
    pass

class Mutation(TodoMutation, graphene.ObjectType):
    pass

schema = graphene.Schema(query=Query, mutation=Mutation)
