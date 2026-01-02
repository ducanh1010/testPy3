from accounts.repositories.account_repository import AccountRepository
from core.service.base_service import BaseService
from core.utils.hash import hash_password


class AccountService(BaseService):
    repository = AccountRepository()

    def login(self, username, password):
        account = self.repository.filter(username=username).first()
        if not account:
            return False
        if not account.check_password(password):
            return False
        return self.get_access_token()

    def get_access_token(self):
        return {
            "access_token": "214234juesdncjksandkvsiudfh89q3euq938urew3ufhwejkfnk",
            "refresh_token": "214234juesdncjksandkvsiudfh89q3euq9hvkjsdnvksndvk",
            "scope": "Admin",
        }


    def create(self, username, password):
        if self.repository.filter(username=username).exists():
            raise Exception("Tên đăng nhập đã tồn tại.")
        password = hash_password(password)
        return self.repository.create(**{
            'username': username,
            'password': password
        })