# Zippee Assignment

### My name is Akshat Jain.
##### Email: aki.jain51@gmail.com
##### Phone: 8076177654
I have created this repo as my submission for the zippee assignment linked here: https://github.com/ZFWHospitality/r-ztm-f-d

To run this code first make sure that pip is updated to latest version and following dependencies are installed:
 - flask
 - pyJWT
 - flask_sqlalchemy

Then run this command:
```python -m flask run```
---
### Code walkthrough

2 models are made: `User` and `Task`. User is able to register username and password using `/register` endpoint, then can login using `/login` endpoint. Upon login user gets a jwt token stored in the response headers.

For CRUD operations, 5 apis are there:<br>
1. `/tasks` GET - to get all tasks
2. `/tasks` POST - to create task
3. `/task/:id` GET - get task by id
4. `/task/:id` PATCH - to update a task by id
5. `/task/:id` DELETE - to delete a task by id

A middleware `auth` is used on each of the route to authenticate user before allowing any action. This middleware decode the jwt token and verify its signature to authenticate the user.
