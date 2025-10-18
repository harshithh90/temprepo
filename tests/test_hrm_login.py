import pytest
from utils.constants import Constants

@pytest.mark.usefixtures("setup")
class TestHRMLogin:
    def test_verify_login(self):
        self.lp.enter_username(Constants.ADMIN_USER)
        self.lp.enter_password(Constants.ADMIN_PASS)
        self.lp.click_login_button()
        self.lp.verify_application_title("OrangeHRM")
        self.lp.click_user_dropdown()
        self.lp.click_logout()