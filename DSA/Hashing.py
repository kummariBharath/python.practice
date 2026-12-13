n = int(input())

arr = list(map(int, input().split()))

hash_table = [0] * 13

for number in arr:
    hash_table[number] += 1

q = int(input())

for _ in range(q):
    number = int(input())
    print(hash_table[number])

#For 26 alphabet letters
s=input()
hash_table = [0] *26
for char in s:
    hash_table[ord(char)-ord('a')]+=1
q=int(input())
for _ in range(q):
    char=input()
    print(hash_table[ord(char)-ord('a')])


#using for loop and dictionary
n = int(input())

arr = list(map(int, input().split()))

# Pre-compute frequencies
freq = {}

for number in arr:
    freq[number] = freq.get(number, 0) + 1

# Number of queries
q = int(input())

# Answer queries
for _ in range(q):
    number = int(input())
    print(freq.get(number, 0))

#problem

