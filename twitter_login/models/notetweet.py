import base64

from .base import model
from .tweet_entities import TweetEntitiesMixin


@model(reprs='id')
class NoteTweet(TweetEntitiesMixin):
    text: str
    id_base64: str

    @classmethod
    def _from_payload(cls, payload: dict):
        instance = cls(
            text=payload.get('text'),
            id_base64=payload.get('id')
        )
        entity_set = payload.get('entity_set', {})
        instance._init_entities(entity_set)
        return instance

    @property
    def id(self) -> str:
        id_text = base64.b64decode(self.id_base64).decode()
        return id_text.removeprefix('NoteTweet:')
