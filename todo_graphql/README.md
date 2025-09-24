# GraphQL Todo App

## Setup
```bash
cd todo_graphql
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```

## GraphQL Endpoint
Visit: http://127.0.0.1:8000/graphql/

## Example Queries

### Get all todos
```graphql
query {
  todos {
    id
    title
    completed
    createdAt
  }
}
```

### Create todo
```graphql
mutation {
  createTodo(title: "Learn GraphQL") {
    todo {
      id
      title
      completed
    }
  }
}
```

### Update todo
```graphql
mutation {
  updateTodo(id: 1, completed: true) {
    todo {
      id
      title
      completed
    }
  }
}
```

### Delete todo
```graphql
mutation {
  deleteTodo(id: 1) {
    success
  }
}
```
