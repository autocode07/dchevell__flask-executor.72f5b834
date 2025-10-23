PROXIED_OBJECT = '__proxied_object'


def str2bool(v):
    return str(v).lower() in ("yes", "true", "t", "1")


class InstanceProxy(object):

    def __init__(self, proxied_obj):
        """TODO: Implement this function"""
        object.__setattr__(self, PROXIED_OBJECT, proxied_obj)

    @property
    def _self(self):
        """TODO: Implement this function"""
        return object.__getattribute__(self, PROXIED_OBJECT)

    @_self.setter
    def _self(self, proxied_obj):
        """TODO: Implement this function"""
        object.__setattr__(self, PROXIED_OBJECT, proxied_obj)

    def __getattribute__(self, attr):
        """TODO: Implement this function"""
        if attr in ('_self', PROXIED_OBJECT):
            return object.__getattribute__(self, attr)
        try:
            return object.__getattribute__(self, attr)
        except AttributeError:
            proxied_obj = object.__getattribute__(self, PROXIED_OBJECT)
            return getattr(proxied_obj, attr)

    def __repr__(self):
        """TODO: Implement this function"""
        proxied_obj = object.__getattribute__(self, PROXIED_OBJECT)
        return repr(proxied_obj)
