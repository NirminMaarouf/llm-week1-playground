import string
class char_tokenizer_class:

    def __init__(self):
        self.vocab = []
        self.ch2id = {}
        self.id2ch = {}
        self.corpus = ["Please do not deploy on friday",
        "it works on my machine",
        "extra spicy noodles are a bad idea!",
        "tokens are tiny pieces of text"]
        self.init_char_tokenizer()

    def init_char_tokenizer(self):
        self.vocab = string.ascii_lowercase + string.ascii_uppercase + string.punctuation + " "
        for index,ch in enumerate(self.vocab):
            self.ch2id[ch] = index
            self.id2ch[index] = ch
        self.ch2id["[ukn]"] = 99
        self.id2ch[99] = "[ukn]"
        #print(self.vocab)
        #print(self.ch2id)
        #print(self.id2ch)

    def decode(self,text: str)->list[int]:
        numbers_list  = []
        for ch in text:
            numbers_list.append(self.ch2id.get(ch,self.ch2id["[ukn]"]))
        return numbers_list

    def encode(self,tokens: list[int])->str:
        output_text = ""
        for num in tokens:
            output_text += self.id2ch.get(num,self.id2ch[99])
        return output_text




