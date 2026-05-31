class word_tokenizer_class:
    def __init__(self):
        self.vocab = []
        self.word2id = {}
        self.id2word = {}
        self.corpus = ["Please do not deploy on friday",
        "it works on my machine",
        "extra spicy noodles are a bad idea!",
        "tokens are tiny pieces of text UKN"]
        self.init_word_tokenizer()
    #=========================================================================================
    def init_word_tokenizer(self):

        words = set()
        for doc in self.corpus:
            splitted_doc = doc.lower().split(" ")
            words.update(splitted_doc)
        vocab = list(sorted(words))
        for index,item in enumerate(vocab):
            self.word2id[item] = index
            self.id2word[index] = item
        print(self.word2id)
    #=========================================================================================
    def encode(self, text: str)-> list[int]:
        encoded_ids = []
        splitted_text = text.lower().split(" ")
        
        for word in splitted_text:
            id = self.word2id.get(word,self.word2id["ukn"])
            encoded_ids.append(id)
        return encoded_ids
    #=========================================================================================
    def decode(self, ids: list[int])-> str:
        decoded_words = []
        for id in ids:
            word = self.id2word.get(id,self.id2word[21])
            decoded_words.append(word)
        return ' '.join(decoded_words)
    

