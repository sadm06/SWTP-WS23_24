import pytest

import backend.logic.user.check_user as checkU

# password_test
def test_check_user_pass_match():
    user_password = "1234567Qw."
    user_id = 17
    value = checkU.check_user(user_password,1,user_id)
    assert value == 60

def test_check_user_pass_dont_match():
    user_password = "1234567qw."
    user_id = 17
    value = checkU.check_user(user_password,1,user_id)
    assert value == -60

# username_test
def test_check_user_username_match():
    username = "musterman"
    value = checkU.check_user(username,2)
    assert value == 61

def test_check_user_username_dont_match():
    username = "testuser"
    value = checkU.check_user(username,2)
    assert value == -61

# email_test
def test_check_user_email_match():
    user_mail = "li@wang.com"
    value = checkU.check_user(user_mail,3)
    assert value == 62

def test_check_user_email_dont_match():
    user_mail = "test@wang.com"
    value = checkU.check_user(user_mail,3)
    assert value == -62