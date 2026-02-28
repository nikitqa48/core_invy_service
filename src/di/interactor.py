from dishka import Provider, Scope, provide


class InteractorProvider(Provider):
    scope = Scope.REQUEST

    # todo: add interactor providers