from __future__ import annotations

from typing import TYPE_CHECKING

from .base import model
from .media import Media

if TYPE_CHECKING:
    from ..client import Client


@model(reprs='url')
class URL:
    display_url: str
    expanded_url: str
    url: str
    indices: list[int]

    @classmethod
    def _from_payload(cls, payload: dict):
        return cls(
            display_url=payload.get('display_url'),
            expanded_url=payload.get('expanded_url'),
            url=payload.get('url'),
            indices=payload.get('indices'),
        )


@model(reprs='text')
class Hashtag:
    text: str
    indices: list[int]

    @classmethod
    def _from_payload(cls, payload: dict):
        return cls(text=payload.get('text'), indices=payload.get('indices'))


@model(reprs='text')
class Symbol:
    text: str
    indices: list[int]

    @classmethod
    def _from_payload(cls, payload: dict):
        return cls(text=payload.get('text'), indices=payload.get('indices'))


@model(reprs='id')
class Mention:
    id: str
    name: str
    screen_name: str
    indices: list[int]

    @classmethod
    def _from_payload(cls, payload: dict):
        return cls(
            id=payload.get('id_str'),
            name=payload.get('name'),
            screen_name=payload.get('screen_name'),
            indices=payload.get('indices'),
        )


def create_entities(entities_data: dict, client: Client):
    return {
        'urls': [URL._from_payload(p) for p in entities_data.get('urls', [])],
        'hashtags': [
            Hashtag._from_payload(p) for p in entities_data.get('hashtags', [])
        ],
        'symbols': [Symbol._from_payload(p) for p in entities_data.get('symbols', [])],
        'mentions': [
            Mention._from_payload(p) for p in entities_data.get('user_mentions', [])
        ],
        'media': [
            Media._from_payload(p, client) for p in entities_data.get('media', [])
        ],
    }


@model()
class TweetEntitiesMixin:
    urls: list[URL]
    hashtags: list[Hashtag]
    symbols: list[Symbol]
    mentions: list[Mention]
    media: list[Media]
