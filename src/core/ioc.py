from dishka import Provider, Scope, provide

from core.config import Settings, get_encrypter, get_settings
from utils.encrypter import Encrypter


class AppProvider(Provider):
    @provide(scope=Scope.APP)
    def settings() -> Settings:
        return get_settings()

    @provide(scope=Scope.APP)
    def encrypter() -> Encrypter:
        return get_encrypter()
