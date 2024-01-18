from flask_login import UserMixin

class User(UserMixin):
    def __init__(self, user_data):
        self.id = user_data['user_id']
        self.email = user_data['user_email']
        self.username = user_data['username']
        self.name = user_data['name']
        self.first_name = user_data['first_name']
        self.gender = user_data['gender']
        self.bachelor_flag = user_data['bachelor_flag']
        self.role_id = user_data['role_id']
        self.course_of_study_id = user_data['course_of_study_id']
        self.password = user_data['password']
        self.valid_flag = user_data['valid_flag']
        self.is_active = user_data['is_active']


    @property
    def is_active(self):
        return self._is_active

    @is_active.setter
    def is_active(self, value):
        self._is_active = value

