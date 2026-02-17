def sum_of_numbers(numbers:list[int])->int:
   total=0
   for num in numbers:
       if num%2==0:
           total+=num
   return total
def longest_word_len(words:list[str])->int:
    if not words:
        return False
    longest=0
    for word in words:
        if len(word) > longest:
            longest=len(word)
    return longest

def Unique_num(numbers:list[int])->int:
    seen=[]
    for num in numbers:
        if num not in seen:
            seen.append(num)
    return seen

def first_occurance(numbers:list[int], target:int)->int:
    for i in range(len(numbers)):
        if numbers[i] == target:
            return i
    return -1

def vowels_count(words:list[str])->int:
    vowels="aeiou"
    freq={}
    for word in words:
        for ch in word.lower():
            if ch in vowels:
               if ch in freq:
                   freq[ch]+=1
               else:
                   freq[ch]=1
    return freq









