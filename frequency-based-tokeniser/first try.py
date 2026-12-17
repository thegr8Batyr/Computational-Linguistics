
import re

brown_path = r"C:\Users\Batyrkhan\OneDrive\Рабочий стол\Masters\Computational Linguistics\Coursework 2\data.txt"
with open(brown_path, "r", encoding="utf-8") as file:
    brown_corpus = file.read()


class Tokeniser:
    def __init__(self):
        self.vocab= {} 
        #self.trained_tokens = [] not sure if needed
        self.trained = False
        #The __init__ method should initialise the tokeniser. The tokenise_on_punctuation method can be used without training the tokeniser. 
        #It should split the input on any kind of whitespace (including tab characters and newlines) and on punctuation signs. 
        # The punctuation signs are as follows: !"#%&'()*,-./:;?@[\]_{}¡§«¶·»¿‘’“”–—
    
    
    def tokenise_on_punctuation(self, text):
        text = re.sub(r"""[\[\]\s!"#%&'()*,-./:;?@_{}¡§«¶·»¿‘’“”– — \\]+""", " ", text)
        text = text.split()
        
        
        self.tokens = []
        for token in text:
            self.tokens.append(token) #the
            #print(self.tokens)
        return self.tokens


    #The train method should take as input a corpus and prepare the tokeniser for use on new texts. 
    # The trained tokeniser can be used by invoking the last three methods. 
    # If the user tries to invoke them before training the tokeniser, your code should raise a RuntimeError with the message 
    # The tokeniser has not been trained yet..
    def train(self, text):
           
        for token in self.tokenise_on_punctuation(text):
            #self.trained_tokens.append(token) not sure if needed
            self.vocab[token] = self.vocab.get(token, 0) + 1
            self.trained = True
        return self.vocab

        

    def tokenise(self, text, use_unk=False):
        tokenized = []
        if self.trained == False:
            raise RuntimeError("The tokenizer has not been trained yet...")
        for token in self.tokenise_on_punctuation(text):     #the fulton county      
            if use_unk == False:            
                if token in self.vocab:          #known
                    tokenized.append(token) # the fulton county
                if token not in self.vocab:
                    tokenized.extend([char for char in token])
            if use_unk == True:
                if token in self.vocab:
                    tokenized.append(token)
                if token not in self.vocab:
                    tokenized.append("UNK")     
        return tokenized
            
        

    def tokenise_with_count_threshold(self, text, threshold, use_unk=False):
        output = []
        for token in self.tokenise_on_punctuation(text):
            if use_unk == False:
                if token in self.vocab:
                    if self.vocab.get(token, 0) >= threshold:
                        output.append(token)
            if use_unk == True:
                if token in self.vocab:
                    if self.vocab.get(token, 0) >= threshold:
                        output.append(token)
                if token not in self.vocab:
                    output.extend("UNK")
        return output

      

    def tokenise_with_freq_threshold(self, text, threshold, use_unk=False):
        pass


    def get_stats(text):
        pass





brown_250 = r"""The Fulton County Grand Jury said Friday an investigation of Atlanta's recent primary election produced "no evidence" that any irregularities took place.
 The jury further said in term-end presentments that the City Executive Committee, which had"""

tokeniser = Tokeniser()
#print(Test.tokenise_on_punctuation("Hello!    I am Han  \tsee \n you!#%&'()*,-./:;?@[\ soon]_{}¡§«¶·»¿‘’“”–—]"))
tokeniser.train(brown_corpus)
repr(tokeniser.tokenise(brown_250))
#print(repr(tokeniser.tokenise('Budget : l’effort demandé aux départements sera réduit «très significativement»,'
#                              ' annonce Michel Barnier')))
# print(repr(
#     tokeniser.tokenise(
#     'Budget : l’effort demandé aux départements sera réduit «très significativement», annonce Michel Barnier',
#     use_unk=True)))#


print(repr(
    tokeniser.tokenise_with_count_threshold(brown_250, 1000)))