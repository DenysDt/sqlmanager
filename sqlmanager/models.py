class Column:
    def __init__(self, name, type, default = None):
        self.name = name
        self.type = type
        self.default = default

class Result:
    def __init__(self, ok: bool, description: str|None):
        self.ok = ok
        self.description = description