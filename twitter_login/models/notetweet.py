from __future__ import annotations

import base64
from typing import TYPE_CHECKING

from .base import model
from .tweet_entities import TweetEntitiesMixin, create_entities

if TYPE_CHECKING:
    from ..client import Client


@model(reprs='id')
class NoteTweet(TweetEntitiesMixin):
    text: str
    id_base64: str

    @classmethod
    def _from_payload(cls: type['NoteTweet'], payload: dict, client: Client):
        entities_data = payload.get('entity_set', {})
        entities = create_entities(entities_data, client)
        instance = cls(
            **entities,
            text=payload.get('text'),
            id_base64=payload.get('id')
        )
        return instance

    @property
    def id(self) -> str:
        id_text = base64.b64decode(self.id_base64).decode()
        return id_text.removeprefix('NoteTweet:')
