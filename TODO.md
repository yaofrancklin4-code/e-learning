# TODO List for Adding Login, More Courses, and Contact Details

## Implementation Steps
- [x] Add login view in learning/views.py
- [x] Add login URL in learning/urls.py
- [x] Create login.html template
- [x] Update base.html navbar to include login link for non-authenticated users
- [x] Add more courses and lessons to learning/fixtures/initial_data.json
- [x] Update phone number in learning/templates/learning/contact.html to 05-01-70-78-87
- [x] Load fixtures with python manage.py loaddata initial_data

## Testing Steps (Critical Path)
- [ ] Test login functionality: register user, logout, login again
- [ ] Test course display: verify new courses appear
- [ ] Test contact page: verify phone number update
- [ ] Test navigation: login/logout links work
