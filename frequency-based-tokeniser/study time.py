class Base:
    def tok(self, t):
        return t.split()

class Low(Base):
    def tok(self, t):
        return [w.lower() for w in super().tok(t)]

print(Low().tok("The Cat"))