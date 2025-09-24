from django.urls import path
from django.http import HttpResponse
from graphene_django.views import GraphQLView

def home(request):
    return HttpResponse('<h1>Todo GraphQL API</h1><p><a href="/graphql/">Go to GraphQL Interface</a></p>')

urlpatterns = [
    path('', home),
    path('graphql/', GraphQLView.as_view(graphiql=True)),
]
