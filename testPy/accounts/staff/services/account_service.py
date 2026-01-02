from accounts.staff.repositories.account_repository import AccountRepository
from core.backend.auth.service.base_login_service import BaseLoginService
from core.service.base_service import BaseService
from core.utils.hash import hash_password


class AccountService(BaseService, BaseLoginService):
    repository = AccountRepository()

    def create(self, **data):
        password = hash_password(data['password'])
        data['password'] = password
        return self.repository.create(**data)