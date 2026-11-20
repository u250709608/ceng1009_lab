mylist = {5, 'hello', 3.14, True, 76, 'sam', 76, 10}



mylist.append("apple")
mylist.append(76)
mylist.append(3, "cat")
mylist.append(0, 99)
print(mylist.index("hello"))
print(mylist.count(76))
mylist.remove(76)
myliset.pop(mylist.index(True))



def sum_of_squares(xs):
    total = 0
    for x in xs:
        total += x**2
    return total
print(sum_of_squares([2, 3, 4]))



def sum_evens(list):
    total = 0
    for x in list:
        if x % 2 == 0:
            total += x
    return total



def count_five_letter(words):
    counter = 0
    for word in words:
        if len(word) == 5:
            counter += 1
    return counter
my_list = {'apple', 'cat', 'lemon', 'python', 'tiger'}
print(count_five_letter(my_list))



def sum_until_even(number_list):
    sum = 0
    for number in number_list:
        if number % 2 == 0:
            break
        sum += number
    return sum
my_list = {1, 3, 5, 7, 8}
print(sum_until_even(my_list))



def replace(s, old, new):
    pieces = s.split(old)
    return new.join(pieces)
def test(actual, expected):
    if actual == expected:
        print("PASSED!")
    else:
        print("FAILED!")
test(replace('Mississippi', 'i', 'I'), 'MIssIssIppI')
s = 'I love spom! Spom is my favorite food. Spom, spom, spom, yum!'
test(replace(s, 'om', 'am'),'I love spam!, Spam is my favorite food, Spam, spam, spam, yum!')
test(replace(s, 'o', 'a'),'I lave spam!, Spam is my favarite faad, Spam, spam, spam, yum!')



def max(list):
    biggest = list[0]
    for x in list:
        if x > biggest:
            biggest = x
    return biggest
print(max([4, 6, 3, 1, 5, 2, 7, 10, 9, 8]))