import graphene
from graphene_django import DjangoObjectType
from todos.models import Todo

class TodoType(DjangoObjectType):
    class Meta:
        model = Todo

class Query(graphene.ObjectType):
    todos = graphene.List(TodoType)
    
    def resolve_todos(self, info):
        return Todo.objects.all()

class CreateTodo(graphene.Mutation):
    class Arguments:
        title = graphene.String(required=True)
    
    todo = graphene.Field(TodoType)
    
    def mutate(self, info, title):
        todo = Todo.objects.create(title=title)
        return CreateTodo(todo=todo)

class ToggleTodo(graphene.Mutation):
    class Arguments:
        id = graphene.Int(required=True)
    
    todo = graphene.Field(TodoType)
    
    def mutate(self, info, id):
        todo = Todo.objects.get(pk=id)
        todo.completed = not todo.completed
        todo.save()
        return ToggleTodo(todo=todo)

class Mutation(graphene.ObjectType):
    create_todo = CreateTodo.Field()
    toggle_todo = ToggleTodo.Field()

schema = graphene.Schema(query=Query, mutation=Mutation)
