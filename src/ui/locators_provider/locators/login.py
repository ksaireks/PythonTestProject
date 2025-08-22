from common.enum.locator_selectors import LocatorSelectors
from ui.locators_provider.locators_provider import LocatorsProvider


class LoginLocators:
    logo = LocatorsProvider(
        web=(
            LocatorSelectors.XPATH,
            "//div[h1[@id='headingText' and span[text()='Sign in']] "
            "and div[@id='headingSubtext' and span[text()='Use your Google Account']]]",
        )
    )
    email = LocatorsProvider(web=(LocatorSelectors.CSS, "input[type='email']"))
    password = LocatorsProvider(web=(LocatorSelectors.CSS, "input[type='password']"))
    forgot_email = LocatorsProvider(web=(LocatorSelectors.XPATH, "//button/text()"))
    forgot_password = LocatorsProvider(web=(LocatorSelectors.XPATH, "//span[text()='Forgot password?']"))
    guest_mode = LocatorsProvider(
        web=(
            LocatorSelectors.XPATH,
            "//div[text()='Not your computer? Use Guest mode to sign in privately. ']"
            "/a[contains(@href, 'https://support.google.com/chrome/answer/6130773')"
            " and text()='Learn more about using Guest mode']",
        )
    )
    create_account = LocatorsProvider(web=(LocatorSelectors.XPATH, "//div/span[text()='Create account']"))
    show_password_checkbox = LocatorsProvider(web=(LocatorSelectors.CSS, "input[aria-labelledby='selectionc1']"))
    next_step = LocatorsProvider(web=(LocatorSelectors.XPATH, "//span[text()='Next']"))
    wrong_password = LocatorsProvider(
        web=(
            LocatorSelectors.XPATH,
            "//div[span and text()='Wrong password. Try again or click ‘Forgot password’ to reset it.']",
        )
    )
    wrong_email = LocatorsProvider(
        web=(LocatorSelectors.XPATH, "//div[span and text()='Couldn’t find your Google Account']")
    )
    incorrect_email = LocatorsProvider(
        web=(LocatorSelectors.XPATH, "//div[span and text()='Enter a valid email or phone number']")
    )

    two_step_verification = LocatorsProvider(
        web=(
            LocatorSelectors.XPATH,
            "//div[h1[@id='headingText' and span[text()='2-Step Verification']] "
            "and div[@id='headingSubtext' and span[text()='To help keep your account safe, Google wants to make sure "
            "that it’s really you trying to sign in']]]",
        )
    )
    login_validation = LocatorsProvider(
        web=(
            LocatorSelectors.XPATH,
            "//a[contains(@aria-label, 'Account Google: {username}') and contains(@aria-label, '{email}') "
            "and contains(@href, 'https://accounts.google.com/SignOutOptions')]]",
        )
    )
