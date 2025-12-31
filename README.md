# Task Manager – Django Project
+ A Task Management Web Application built using Django that allows users to create, update, delete, and manage tasks efficiently.
+ The project includes API endpoints, web templates, admin panel, and database integration using SQLite.
## Features:
### Core Features
- Add new tasks
- Update existing tasks
- Delete tasks
- View task list
- Filter tasks by status:
  - Pending
  - Completed
- Home dashboard with navigation buttons
### Admin Features
- Django Admin panel
- View and manage all tasks
- Filter tasks by status
- Search tasks by title
### Technical Features
- SQLite database
- Django ORM
- HTML templates with Django template engine
- REST-ready architecture
- Clean project structure

### Project Structure
```
todo_project/
│
├── todo_project/
│ ├── settings.py
│ ├── urls.py
│ └── wsgi.py
│
├── tasks/
│ ├── migrations/
│ ├── templates/tasks/
│ │ ├── home.html
│ │ ├── task_list.html
│ │ ├── add_task.html
│ │ └── update_task.html
│ ├── admin.py
│ ├── models.py
│ ├── views.py
│ ├── urls.py
│ └── tests.py
│
├── db.sqlite3
├── manage.py
└── README.md
```
### Database
- Database Used: SQLite
- Database File: db.sqlite3
- Table: tasks_task
### TASK MODEL FIELDS

```
Field | Type  
 title | CharField  
 description | TextField  
 due_date | DateField  
 status | CharField (pending/completed)
created_at | DateTimeField
```
### API Setup & Usage (Django REST Framework)

- Install Dependencies
  ```pip install djangorestframework```
- Add to settings.py
  ```INSTALLED_APPS = [
  ...
  'rest_framework',
  'tasks',
  ]
### API ENDPOINTS
Method | Endpoint | Description  
- GET | `/tasks/` | Get all tasks  
- GET | `/tasks/?status=pending` | Get pending tasks  
- GET | `/tasks/?status=completed` | Get completed tasks
- POST | `/tasks/add/` | Create new task  
- POST | `/tasks/update/<id>/` | Update task  
- POST | `/tasks/delete/<id>/` | Delete task  

#### GET /api/tasks/
```
HTTP 200 OK
Allow: OPTIONS, GET
Content-Type: application/json
Vary: Accept

[
{
"id": 1,
"title": "jkn",
"description": "jk",
"due_date": "2025-12-30",
"status": "completed"
},
{
"id": 2,
"title": "hjhk",
"description": "jik",
"due_date": "2026-01-01",
"status": "pending"
},
{
"id": 3,
"title": "jjkjkjk",
"description": "jkkkkkkkkkkkkkkkkkk",
"due_date": "2026-01-02",
"status": "pending"
},
{
"id": 4,
"title": "jnk",
"description": "klk';",
"due_date": "2025-12-30",
"status": "completed"
},
{
"id": 5,
"title": "kjl",
"description": "klml",
"due_date": "2025-12-24",
"status": "completed"
},
{
"id": 6,
"title": "www",
"description": "wwwwwwwwwwwwwwww",
"due_date": "2025-12-31",
"status": "Pending"
}
]
```
#### GET /api/tasks/10/
```
HTTP 200 OK
Allow: GET, PUT, PATCH, DELETE, HEAD, OPTIONS
Content-Type: application/json
Vary: Accept

{
    "id": 10,
    "title": "Test",
    "description": "Test description",
    "due_date": "2026-01-01",
    "status": "pending",
    "created_at": "2025-12-31T14:14:13.150904Z"
}
```
### DELETE /api/tasks/5/
```
HTTP 204 No Content
Allow: GET, PUT, PATCH, DELETE, HEAD, OPTIONS
Content-Type: application/json
Vary: Accept
```
### PUT /api/tasks/8/
```
HTTP 200 OK
Allow: GET, PUT, PATCH, DELETE, HEAD, OPTIONS
Content-Type: application/json
Vary: Accept

{
    "id": 8,
    "title": "To Order Food Online",
    "description": "Order Cake from Zomato on Karan's Birthday",
    "due_date": "2026-01-10",
    "status": "pending",
    "created_at": "2025-12-31T06:38:50.718026Z"
}
```

- API View Implementation
```
  @api_view(['GET'])
  def task_list_api(request):
  tasks = Task.objects.all().values(
  'id', 'title', 'description', 'due_date', 'status'
  )
  return Response(tasks)
```
- API URL Configuration
```
  path('api/tasks/', task_list_api, name='api_tasks')
```
### How to Test API

1. Start server
   `python manage.py runserver`
2. Open browser
   `http://127.0.0.1:8000/api/tasks/`

## API Documentation
### Swagger UI:

- http://127.0.0.1:8000/swagger/

**Steps to view data:**

1. Create task using POST /tasks/
2. Use GET /tasks/ to view JSON response
3. Login & authorize if authentication is enabled

#### Web Pages

- Page | URL  
- Home Dashboard | `/`  
- Add Task | `/tasks/add/`  
- List Tasks | `/tasks/`  
- Update Task | `/tasks/update/<id>/`
- Admin Panel | `/admin/`

#### Admin Login

1. Create superuser: `python manage.py createsuperuser`
2. Login at: http://127.0.0.1:8000/admin/
3. Manage tasks using admin dashboard

#### Testing

+ Framework: pytest / Django TestCase
+ API endpoint tests included
+ CRUD operation tests ready

#### Run tests 

`pytest or python manage.py test`

#### Setup Instructions

1. Clone Repository
```
   git clone <repository-url>
   cd todo_project
```
3. Create Virtual Environment
```
   python -m venv venv
   venv\Scripts\activate
```
5. Install Dependencies
   `pip install django`

6. Run Migrations
   `python manage.py migrate`

7. Start Server
   `python manage.py runserver`

#### Technologies Used
```
Django
Django REST Framework
SQLite
HTML / CSS
Pytest (for API testing)
```
#### Future Enhancements

1. Django REST Framework APIs
2. AJAX-based status toggle
3. User authentication
4. Task pagination & search
5. Role-based permissions
6. Frontend with React / Angular

#### Author
```
Monika Maurya
Python | Django | REST APIs
```
