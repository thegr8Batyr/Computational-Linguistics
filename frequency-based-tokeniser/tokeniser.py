#STUDENT ID 14537118, COURSE CODE LELA60341
import math
import re

#brown_path = r"C:\Users\Batyrkhan\OneDrive\Рабочий стол\Masters\Computational Linguistics\Coursework 2\data.txt"
#with open(brown_path) as file:
#    brown_corpus = file.read()



class Tokeniser:
    def __init__(self):
        self.vocab= {} 
        self.total_count = 0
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
        self.vocab = {}
        self.total_count = 0   
        for token in self.tokenise_on_punctuation(text):
            #self.trained_tokens.append(token) not sure if needed
            self.vocab[token] = self.vocab.get(token, 0) + 1
            self.trained = True
        self.total_count = sum(self.vocab.values())

        

    def tokenise(self, text, use_unk=False):
        tokenized = []
        if self.trained == False:
            raise RuntimeError("The tokeniser has not been trained yet.")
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
        if self.trained == False:
            raise RuntimeError("The tokeniser has not been trained yet.")
        if self.trained == True:
            for token in self.tokenise_on_punctuation(text):
                if use_unk == False:
                    if token in self.vocab:
                        if self.vocab.get(token, 0) >= threshold:
                            output.append(token)
                        if self.vocab.get(token, 0) < threshold:
                            output.extend([char for char in token])
                    if token not in self.vocab:
                        output.extend([char for char in token])
                if use_unk == True:
                    if token in self.vocab:
                        if self.vocab.get(token, 0) >= threshold:
                            output.append(token)
                        if self.vocab.get(token, 0) < threshold:
                             output.extend(["UNK"])
                    if token not in self.vocab:
                        output.append("UNK")
        return output

      

    def tokenise_with_freq_threshold(self, text, threshold, use_unk=False):
        output = []
        if self.trained == False:
            raise RuntimeError("The tokeniser has not been trained yet.")
        if self.trained == True:
            for token in self.tokenise_on_punctuation(text):
                if use_unk == False:
                    if token in self.vocab:
                            if self.vocab.get(token, 0) / self.total_count >= threshold:
                                output.append(token)
                            if self.vocab.get(token, 0) / self.total_count < threshold:
                                output.extend([char for char in token])
                    if token not in self.vocab:
                        output.extend([char for char in token])
                if use_unk == True:
                    if token in self.vocab:
                        if self.vocab.get(token, 0) / self.total_count >= threshold:
                            output.append(token)
                        if self.vocab.get(token, 0) / self.total_count < threshold:
                             output.extend(["UNK"])
                    if token not in self.vocab:
                        output.append("UNK")
        return output

#It should take a tokenised corpus as input and return a dictionary with the following fields:
def get_stats(tokenised_corpus):
    if len(tokenised_corpus) <= 0:
        raise ValueError ("The corpus is empty")
    if len(tokenised_corpus) > 0:
        output_dict = {}
        # type_count, the number of different tokens in the corpus
        type_count = 0
        temp_dict = {}
        for token in tokenised_corpus:
            temp_dict[token] = temp_dict.get(token, 0) + 1
        type_count = len(temp_dict)
        output_dict["type_count"] = type_count
        token_count = len(tokenised_corpus)
        output_dict["token_count"] = token_count
        ttr = type_count / token_count
        output_dict["type_token_ratio"] = ttr
        token_count_by_length = {}
        average_token_length = 0
        token_length_std = 0
        total_counts = 0
        total_lengths_by_counts = 0
        for token, count in temp_dict.items():
            token_len = int(len(token)) #token length
            token_count_by_length[token_len] = token_count_by_length.get(token_len, 0) + int(count) # 
            #avg = each token length * count / total tokens
            total_counts += count
            total_lengths_by_counts += count * token_len
        token_count_by_length = dict(sorted(token_count_by_length.items()))
        average_token_length += total_lengths_by_counts / total_counts
        #std =sqrt( squared(y - mean) * count / n )
        a= 0
        b=0
        c=0
        for token, count in temp_dict.items():
            a = len(token) - average_token_length
            b = a*a
            c += b * count
        d = c / (total_counts)
        e = math.sqrt(d)
        output_dict["token_count_by_length"] = token_count_by_length
        output_dict["average_token_length"] = average_token_length
        output_dict["token_length_std"] = e      
        return output_dict

        


