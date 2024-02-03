from flask_login import UserMixin

# Custom User class for Flask-Login, extending UserMixin.
#    Attributes:
#    - id (int): User identifier.
#    - email (str): User email.
#    - username (str): User username.
#    - name (str): User full name.
#    - first_name (str): User first name.
#    - gender (str): User gender.
#    - bachelor_flag (int): Flag indicating if the user is pursuing a bachelor's degree.
#    - role_id (int): User role identifier.
#    - course_of_study_id (int): Identifier for the user's course of study.
#    - password (str): User password.
#    - valid_flag (int): Flag indicating if the user is valid.
#    - _is_active (bool): Property indicating if the user is active.
#    Methods:
#    - is_active (property): Getter for the _is_active property.
#    - is_active (setter): Setter for the _is_active property.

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

# Property indicating if the user is active.

# Returns:
#    - bool: True if the user is active, False otherwise.
        
    @property
    def is_active(self):
        return self._is_active

# Setter for the is_active property.

# Args:
# - value (bool): New value for the is_active property.
    
    @is_active.setter
    def is_active(self, value):
        self._is_active = value

