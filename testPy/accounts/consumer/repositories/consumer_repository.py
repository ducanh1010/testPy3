from accounts.consumer.models import Consumer
from core.repository.repository import BaseRepository


class ConsumerRepository(BaseRepository):
    model = Consumer