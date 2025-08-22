import random
import string

from attr import attrib, attrs
from faker import Faker

from common.enum.mail_tld import MailTld


@attrs
class StringUtils:
    string_len = attrib(default=10)

    @staticmethod
    def get_random_first_name():
        return Faker().unique.first_name()

    @staticmethod
    def get_random_last_name():
        return Faker().unique.last_name()

    def get_random_string(self, chars=string.ascii_letters, string_len=None, start_with=None, use_spaces=False):
        if use_spaces:
            chars += " "
        random_value = "".join(random.choices(chars, k=string_len or self.string_len)).lstrip(" ")
        random_value = start_with + random_value if start_with else random_value
        return random_value.rstrip(" ").replace("  ", " ")

    def get_random_email(self, mail=None, host=None, tld=None):
        mail = mail or self.get_random_string(string_len=random.randint(7, 12))
        tld = tld or random.choice(MailTld.__all__)
        host = host or self.get_random_string(string_len=random.randint(4, 5))
        return f"{mail}@{host}.{tld}".lower()
