from accounts.models import Account
from core.repository.repository import BaseRepository


class AccountRepository(BaseRepository):
    model = Account