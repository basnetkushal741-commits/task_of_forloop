##QNO.1
# user_input=input('enter a word:').lower()
# vowels=set()
# for i in user_input:
#     if i in 'aeiou':
#         vowels.add(i)
# print(vowels)
# print('unique no. of vowels found:', len(vowels))

##QNO.2
# dictionary={}
# unique_word=set()
# user_input=int(input('how many words do you want to add?:'))
# for i in range(1,user_input+1):
#     choice=int(input('press 1 add, 2 dispaly, 3 remove, 4 exit'))
#     if choice==1:
#         word=input('enter a word: ')
#         if word in unique_word:
#             print(f'{word} already exists ')
#         else:
#             meaning=input('enter meaning of the word: ')
#             dictionary[word]=meaning
#             unique_word.add(word)
#     elif choice==2:
#         for i, j in dictionary.items():
#             print(i,' ',j)
#     elif choice==3:
#         word=input('enter a word to remove:')
#         if word  not in unique_word:
#             print(f'{word} does not exist ')
#         else:
#             dictionary.pop(word)
#             unique_word.remove(word)
#     else:
#         break
# print(unique_word)

##QNO.3
# import random

# quiz_questions = {
#     "Q1": {
#         "question": "What is the capital of Nepal?",
#         "options": {
#             "A": "Pokhara",
#             "B": "Kathmandu",
#             "C": "Lalitpur",
#             "D": "Biratnagar"
#         },
#         "answer": "B"
#     },
#     "Q2": {
#         "question": "Which data type is immutable in Python?",
#         "options": {
#             "A": "List",
#             "B": "Set",
#             "C": "Dictionary",
#             "D": "Tuple"
#         },
#         "answer": "D"
#     },
#     "Q3": {
#         "question": "Which keyword is used to define a function in Python?",
#         "options": {
#             "A": "func",
#             "B": "define",
#             "C": "def",
#             "D": "function"
#         },
#         "answer": "C"
#     }
# }

# keys = list(quiz_questions.keys())
# random.shuffle(keys)

# score = 0

# for key in keys:
#     print("\n" + quiz_questions[key]["question"])
#     for opt, val in quiz_questions[key]["options"].items():
#         print(f"{opt}. {val}")
#     ans = input("Enter your answer (A/B/C/D): ").upper()
#     if ans == quiz_questions[key]["answer"]:
#         score += 1

# print("Final Score:", score, "out of", len(quiz_questions))

#QNO.4
# user_input=int(input('total numbers of items you purchased?:'))
# prices=[]
# for i in range(1,user_input + 1):
#     price=float(input(f'enter price of item{i}:'))
#     prices.append(price)
# total_cost=sum(prices)
# print(f'your total is:', total_cost)

##QNo.5
# sentence=input('enter a full sentence:')
# words=sentence.split()
# unique_words=set()
# total_words=len(words)
# for i in words:
#     unique_words.add(i.lower())

# print("Number of unique words:", len(unique_words))
# print("Unique words used:", unique_words)

##Qno.6
# sentence=input('enter a sentence:')
# words=sentence.split()
# words_count={}
# for i in words:
#     i=i.lower()
#     words_count[i]=words_count.get(i, 0)+1
# for i in sorted(words_count) :
#     print(f"{i}: {words_count[i]}")






  
   
    

