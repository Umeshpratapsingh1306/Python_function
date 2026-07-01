s = input("Enter a string: ")

def vowel_count(s):
    v = 0
    for i in s:
        if i in "aeiouAEIOU":
            v += 1
    print("Number of vowels in the string is :- ",v)


number_of_vowel = vowel_count(s)
number_of_vowel