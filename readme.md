## Part 1: Refactor Buggy View
See `users/views.py:get_users()`.  
Identify at least 3 issues.
Refactor and explain your reasoning/decisions in comments.

## Part 2: Build Pressroom App
Imagine your team works in an office where every Friday someone shares a little press release: a short internal post summarizing the best articles, ideas, or updates from the week. They currently just email it around, but now they want something better.

Your task: Build a simple Django app (`pressroom`) that allows internal staff to manage and publish these internal press releases.

A staff person should be able to:
- Log into the Django admin
- Create a new press release
- Edit their own press release if they made a mistake
- Publish it when it’s ready
- See their published release live on the site

### Optional:
- Search by title/content
- Pagination
- Template inheritance

### Setup

- bash
- pip install -r requirements.txt
- python manage.py migrate
- python manage.py createsuperuser
- python manage.py runserver
