import pandas


string = ("this is a good ball, amazing, great amazing amazing")
vocab = ["great", "good", "amazing"]
review_split = string.strip(",").split()
#print (review_split)
vector = [0] * len(vocab)

weights =[5, 2, 4]

for i in range(len(review_split)):
    if review_split[i] in vocab:
        for j in range(len(vocab)):
            if vocab[j] == review_split[i]:
                vector[j] += 1
    elif review_split[i] not in vocab:
        print (f"{i} is not in vocab")
    #print (vector)




print(vector)
print(len(vector))
# print(review_split)
# print(review_split[i])
# print([0] * len(vocab))

# word = "hello, i am Han"
# words = "hello i am Han"
# word_s = word.strip()
# words_s = words.split()
# print (words_s, word_s)