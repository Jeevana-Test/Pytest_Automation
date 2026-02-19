def count_occurence(items,target):
    count=0
    for item in items:
        if item==target:
            count+=1
    return count

def remove_empty_string(str):
    result=[]
    for s in str:
        if s.strip() !="":
            result.append(s)
    return result
def second_largest_number(numbers):
    largest=numbers[0]
    second=numbers[0]
    for num in numbers:
        if num > largest:
            second=largest
            largest=num
        elif num > second and num !=largest:
            second=num
    return second

def check_palindrome(str):
    if str[0] != str[-1]:
        return False
    left =0
    right =len(str)-1

    while left <right:
        if str[left] != str[right]:
            return False
        left +=1
        right -=1
    return True

def merge_lists(a,b):
    results=[]
    for item in a:
        results.append(item)
    for item in b:
        results.append(item)
    return results

def convert_to_str(numbers):
    result=[]
    for n in numbers:
        result.append(str(n))
    return result

def find_duplicates(items):
    seen=()
    duplicates=[]
    for item in items:
        if item in seen:
            duplicates.append(item)
        else:
            seen.add(item)
    return duplicates

def reverse_str(string):
    res=""
    for ch in string:
        res=ch+res
    return result

def count_vowels(text):
    vowel="aeiou"
    count=0
    for ch in text:
        if ch in vowel:
            count+=1
    return count

def max_num(numbers):
    maximum=numbers[0]
    for num in numbers:
        if num >maximum:
            maximum=num

    return max
def remove_duplicates(items):
    seen=[]
    for num in items:
        if num not in seen:
            seen.append(num)
    return seen

def first_non_repeating(str):
    freq={}
    for ch in str:
        if ch in freq:
            freq[ch]+=1
        else:
            freq[ch]=1
    for ch in str:
        if freq[ch] == 1:
            return ch
    return None

def find_Pairs(ls,target):
    res=[]
    for i in range(len(ls)):
        for j in range(i+1,len(ls)):
            if ls[i]+ls[j] == target:
                res.append((ls[i],ls[j]))
    return res

def flatten_nested_list(list1):
    res=[]
    for ls in list1:
        for inner in ls:
            res.append(inner)
    return res

def find_common_element(lis1,lis2):
    res=[]
    freq={}
    for num in lis1:
        freq[num]=1
    for num in lis2:
        if num in freq:
            res.append(num)
    return res

def Anagram_checker(str1,str2):
    if len(str1) !=len(str2):
        return False
    freq={}
    for ch in str1:
        if ch in freq:
            freq[ch]+=1
        else:
            freq[ch]=1
    for ch in str2:
        if ch in freq:
            freq[ch]-=1
        else:
            return False

    for ch,val in freq.items():
        if val !=0:
            return False
    return True

