from dataclasses import dataclass, field

from .base import model
from .media import Media


@model(reprs='url')
class URL:
    display_url: str
    expanded_url: str
    url: str
    indices: list[int]

    @classmethod
    def _from_payload(cls, payload):
        return cls(
            display_url=payload.get('display_url'),
            expanded_url=payload.get('expanded_url'),
            url=payload.get('url'),
            indices=payload.get('indices')
        )


@model(reprs='text')
class Hashtag:
    text: str
    indices: list[int]

    @classmethod
    def _from_payload(cls, payload: dict):
        return cls(
            text=payload.get('text'),
            indices=payload.get('indices')
        )


@model(reprs='text')
class Symbol:
    text: str
    indices: list[int]

    @classmethod
    def _from_payload(cls, payload: dict):
        return cls(
            text=payload.get('text'),
            indices=payload.get('indices')
        )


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
            indices=payload.get('indices')
        )


@dataclass(repr=False, slots=True)
class TweetEntitiesMixin:
    urls: list[URL] = field(init=False)
    hashtags: list[Hashtag] = field(init=False)
    symbols: list[Symbol] = field(init=False)
    mentions: list[Mention] = field(init=False)
    media: list[Media] = field(init=False)

    def _init_entities(self, entities: dict):
        self.urls = [
            URL._from_payload(p)
            for p in entities.get('urls', [])
        ]
        self.hashtags = [
            Hashtag._from_payload(p)
            for p in entities.get('hashtags', [])
        ]
        self.symbols = [
            Symbol._from_payload(p)
            for p in entities.get('symbols', [])
        ]
        self.mentions = [
            Mention._from_payload(p)
            for p in entities.get('user_mentions', [])
        ]
        self.media = [
            Media._from_payload(p, self._client)
            for p in entities.get('media', [])
        ]
