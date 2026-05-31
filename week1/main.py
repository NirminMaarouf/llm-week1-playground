from tokenizer.word_tokenizer import word_tokenizer_class
from tokenizer.char_tokenizer import char_tokenizer_class

w_tokenizer = word_tokenizer_class()
print(w_tokenizer.encode("noodles deploy friday hello"))
print(w_tokenizer.decode([11, 3, 6, 21]))

ch_tokenizer = char_tokenizer_class()
print(ch_tokenizer.decode("hi how are you?"))
print(ch_tokenizer.encode([7, 8, 84, 7, 14, 22, 84, 0, 17, 4, 84, 24, 14, 20, 72]))

