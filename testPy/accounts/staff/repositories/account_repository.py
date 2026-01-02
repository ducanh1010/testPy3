from accounts.staff.models import Admin
from core.repository.repository import BaseRepository


class AccountRepository(BaseRepository):
    model = Admin