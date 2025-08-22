import pytest


class TestGoogleLogin:

    def test_open_login_page(self, main_page):
        main_page.open_login_page()

    @pytest.mark.parametrize(
        "email",
        ["None", "asdq", "False", "sdfasd@a.com", "ksai.google.com", '<img src="x" onerror="console.log(\'xss\')">'],
    )
    def test_fill_wrong_email(self, login_page, email, refresh_page):
        (login_page.fill_email(email).next_step().validate_email_error(exists=True))

    def test_fill_xss_email(self, login_page, refresh_page):
        (
            login_page.fill_email('<img src="x" onerror="console.log(\'xss\')">')
            .next_step()
            .validate_email_error(email=False, exists=True)
        )

    def test_fill_correct_email(self, login_page, correct_user):
        login_page.fill_email(correct_user.email)
        login_page.next_step()

    @pytest.mark.parametrize(
        "password",
        [
            "None",
            "asdq",
            "False",
            "sdfasd@a.com",
            "ksai.google.com",
            123,
            0,
            "         ",
            '<img src="x" onerror="console.log(\'xss\')">',
        ],
    )
    def test_fill_wrong_password(self, login_page, refresh_page, password):
        (login_page.fill_password(password).next_step().validate_password_error(exists=True))

    def test_fill_correct_password(self, login_page, correct_user, refresh_page):
        login_page.fill_password(correct_user.password)
        login_page.next_step()

    def test_wrong_2fa(self):
        """
        Steps:
            implement 2FA for devices (mobile, email)
            set wrong 2fa
        Expected result: error
        """

    def test_correct_2fa(self):
        """
        Steps:
            implement 2FA for devices (mobile, email)
            set correct 2fa
        Expected result: success login
        """

    def test_success_login_without_2fa(self, main_page, login_page, correct_user):
        (main_page.go_to_main_page().open_login_page())
        login_page.login(correct_user)

    def test_logout(self, login_page, correct_user):
        pass

    def test_ghost_mode_tip(self):
        pass

    def test_ghost_mode(self):
        pass

    def test_wrong_registration(self):
        pass

    def test_correct_registration(self):
        pass

    def test_wrong_email_restoration(self):
        pass

    def test_correct_email_restoration(self):
        pass

    def test_wrong_password_restoration(self):
        pass

    def test_correct_password_restoration(self):
        pass
