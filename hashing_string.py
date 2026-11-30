word = 'abcdefgabcd'

def findWrdCounts(word):
    freq = {}

    for wrd in word:
        freq[wrd] =  freq.get(wrd, 0) +1
    return freq




print(findWrdCounts(word))

# first = 'f'
# second = 'a'
# print(ord(first) - ord(second))