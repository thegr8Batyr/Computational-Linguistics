

path = r""
import re

class Tokeniser:
    def __init__(self, name):
        self.name = name

        #The __init__ method should initialise the tokeniser. The tokenise_on_punctuation method can be used without training the tokeniser. 
        #It should split the input on any kind of whitespace (including tab characters and newlines) and on punctuation signs. 
        # The punctuation signs are as follows: !"#%&'()*,-./:;?@[\]_{}¡§«¶·»¿‘’“”–—
    def tokenise_on_punctuation(self, text):
        #text = re.split(r"""[[\]\s!"#%&'()*,-./:;?@_{}¡§«¶·»¿‘’“”– — \\]+""", text)
        text = re.sub(r"""[[\]\s!"#%&'()*,-./:;?@_{}¡§«¶·»¿‘’“”– — \\]+""", " ", text)
        text = text.split()
        #text = re.split(r"!#%&'()*,-./:;?@[\]_{}¡§«¶·»¿‘’“”–—")
        #text = re.split(r"")
        tokens = []
        for token in text:
            tokens.append(token)
            print(tokens)
        return tokens


    #The train method should take as input a corpus and prepare the tokeniser for use on new texts. 
    # The trained tokeniser can be used by invoking the last three methods. 
    # If the user tries to invoke them before training the tokeniser, your code should raise a RuntimeError with the message 
    # The tokeniser has not been trained yet..
    def train(self, text):
        tokenized = False
        self.vocab = text.count
        if tokenized == False:
            print("The tokeniser has not been trained yet...")
            
        self.vocab = {}
        pass

    def tokenise(self, text, use_unk=False):
        pass

    def tokenise_with_count_threshold(self, text, threshold, use_unk=False):
        pass

    def tokenise_with_freq_threshold(self, text, threshold, use_unk=False):
        pass


    def get_stats(text):
        pass

Test = Tokeniser("Test")
print(Test.tokenise_on_punctuation("Hello!    I am Han  \tsee \n you!#%&'()*,-./:;?@[\ soon]_{}¡§«¶·»¿‘’“”–—]"))




