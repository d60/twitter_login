from __future__ import annotations

from typing import TYPE_CHECKING

from ..utils import optional_chaining, safe_convert
from .base import model
from .card import Card
from .notetweet import NoteTweet
from .tweet_entities import TweetEntitiesMixin, create_entities
from .user import User

if TYPE_CHECKING:
    from ..client import Client
    from .tweet_entities import URL, Hashtag, Mention, Symbol


@model(reprs='id')
class Tweet(TweetEntitiesMixin):
    _client: Client
    #: The unique identifier of the tweet.
    id: str
    #: The text of the tweet. Use :attr:`.full_text` to get full text.
    text: str
    #: The state of the tweet views.
    view_count: int
    #: The count of bookmarks for the tweet.
    bookmark_count: int
    #: Indicates if the tweet is bookmarked.
    bookmarked: bool
    #: The date and time when the tweet was created.
    created_at: str
    #: The count of favorites for the tweet.
    favorite_count: int
    #: Indicates if the tweet is favorited.
    favorited: bool
    #: Indicates if the tweet is a quote tweet.
    is_quote_status: bool
    in_reply_to_screen_name: str | None
    in_reply_to_user_id: str | None
    #: The language of the tweet.
    lang: str
    #: The count of quotes for the tweet.
    quote_count: int
    #: The count of replies to the tweet.
    reply_count: int
    #: The count of retweets for the tweet.
    retweet_count: int
    #: Indicates if the tweet is retweeted.
    retweeted: bool
    #: ID of the author user.
    user_id: str
    source: str
    #: The conversation id.
    conversation_id: str

    #: Author of the tweet.
    user: User
    note_tweet: NoteTweet
    # card: Card

    @classmethod
    def _from_payload(cls: type['Tweet'], payload: dict, client: Client, user: User | None = None):
        legacy: dict = payload.get('legacy', {})
        views = payload.get('views', {})

        if not user:
            user_data = optional_chaining(
                payload, 'core', 'user_results', 'result'
            )
            user = User._from_payload(user_data, client)

        note_tweet_data = optional_chaining(
            payload, 'note_tweet', 'note_tweet_results', 'result'
        )
        note_tweet = None
        if note_tweet_data:
            note_tweet = NoteTweet._from_payload(note_tweet_data, client)

        entities_data = legacy.get('entities', {})
        entities = create_entities(entities_data, client)

        instance = cls(
            _client=client,
            **entities,
            id=payload.get('rest_id'),
            text=legacy.get('full_text'),
            view_count=safe_convert(views.get('count', 0), int),
            bookmark_count=legacy.get('bookmark_count'),
            bookmarked=legacy.get('bookmarked'),
            created_at=legacy.get('created_at'),
            favorite_count=legacy.get('favorite_count'),
            favorited=legacy.get('favorited'),
            is_quote_status=legacy.get('is_quote_status'),
            in_reply_to_screen_name=legacy.get('in_reply_to_screen_name'),
            in_reply_to_user_id=legacy.get('in_reply_to_user_id_str'),
            lang=legacy.get('lang'),
            quote_count=legacy.get('quote_count'),
            reply_count=legacy.get('reply_count'),
            retweet_count=legacy.get('retweet_count'),
            retweeted=legacy.get('retweeted'),
            user_id=legacy.get('user_id_str'),
            source=payload.get('source'),
            conversation_id=legacy.get('conversation_id_str'),
            user=user,
            note_tweet=note_tweet
        )

        return instance

    def _fallback_to_note(self, attr_name):
        # Returns the attribute of the note if the tweet has a note.
        if self.note_tweet:
            return getattr(self.note_tweet, attr_name)
        return getattr(self, attr_name)

    @property
    def full_text(self) -> str:
        return self._fallback_to_note('text')

    @property
    def full_urls(self) -> list[URL]:
        return self._fallback_to_note('urls')

    @property
    def full_hashtags(self) -> list[Hashtag]:
        return self._fallback_to_note('hashtags')

    @property
    def full_symbols(self) -> list[Symbol]:
        return self._fallback_to_note('symbols')

    @property
    def full_mentions(self) -> list[Mention]:
        return self._fallback_to_note('mentions')
