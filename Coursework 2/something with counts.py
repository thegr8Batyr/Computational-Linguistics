counts = {}
for w in "a b a c a".split():
    counts[w] = counts.get(w, 0) + 1
print(counts)
print([w for w in "the cat and the dog".split() if w not in {"the", "and"}])

class A:
    def name(self):
        return "A"
    def describe(self):
        return "I am " + self.name()

class B(A):
    def name(self):
        return "B"

print(B().describe())