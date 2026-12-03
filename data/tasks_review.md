# 任务集 v4 审题文件

共 68 题。需要你重点审阅的是 B 类和 E 类的中文翻译，以及下面 4 组包装语。

## 包装语

- **algo** EN: Complete the following Python function.
  ZH: 请补全下面的 Python 函数。
- **impl** EN: Your code should pass these tests:
  ZH: 你的代码应通过以下测试：
- **bugfix** EN: The following Python program contains a bug on a single line. Find and fix the bug, and provide the corrected program.
  ZH: 下面的 Python 程序中有一行存在 bug。请找出并修复这个 bug，并给出修正后的程序。
- **explain** EN: Provide a concise natural language description of the code.
  ZH: 请用简洁的自然语言描述这段代码。
- **design**：无包装语，题面即标题加原文。

## A. 算法题（HumanEval-XL，中英文均为题集原文）

### algo_01 · HumanEval-XL (python) · python/3

**EN**

Complete the following Python function.

```python
from typing import List, Optional


def longest(strings: List[str]) -> Optional[str]:
    """ Out of list of strings, return the longest one. Return the first one in case of multiple
    strings of the same length. Return None in case the input list is empty.
    >>> longest([])

    >>> longest(['a', 'b', 'c'])
    'a'
    >>> longest(['a', 'bb', 'ccc'])
    'ccc'
    """
```

**ZH**

请补全下面的 Python 函数。

```python
from typing import List, Optional


def longest(strings: List[str]) -> Optional[str]:
    """ 从字符串列表中返回最长的字符串。如果有多个长度相同的字符串，则返回第一个字符串。如果输入列表为空，则返回null。
    
    >>> longest([])

    >>> longest(['a', 'b', 'c'])
    'a'
    >>> longest(['a', 'bb', 'ccc'])
    'ccc'
    """
```

---

### algo_02 · HumanEval-XL (python) · python/9

**EN**

Complete the following Python function.

```python


def is_prime(n):
    """Return true if a given number is prime, and false otherwise.
    >>> is_prime(6)
    False
    >>> is_prime(101)
    True
    >>> is_prime(11)
    True
    >>> is_prime(13441)
    True
    >>> is_prime(61)
    True
    >>> is_prime(4)
    False
    >>> is_prime(1)
    False
    """
```

**ZH**

请补全下面的 Python 函数。

```python


def is_prime(n):
    """如果给定的数字是质数，则返回true，否则返回false。
    
    >>> is_prime(6)
    False
    >>> is_prime(101)
    True
    >>> is_prime(11)
    True
    >>> is_prime(13441)
    True
    >>> is_prime(61)
    True
    >>> is_prime(4)
    False
    >>> is_prime(1)
    False
    """
```

---

### algo_03 · HumanEval-XL (python) · python/15

**EN**

Complete the following Python function.

```python


def median(l: list):
    """Return median of elements in the list l.
    >>> median([3, 1, 2, 4, 5])
    3
    >>> median([-10, 4, 6, 1000, 10, 20])
    15.0
    """
```

**ZH**

请补全下面的 Python 函数。

```python


def median(l: list):
    """返回列表l中元素的中位数。
    
    >>> median([3, 1, 2, 4, 5])
    3
    >>> median([-10, 4, 6, 1000, 10, 20])
    15.0
    """
```

---

### algo_04 · HumanEval-XL (python) · python/17

**EN**

Complete the following Python function.

```python


def remove_vowels(text):
    """
    remove_vowels is a function that takes string and returns string without vowels.
    >>> remove_vowels('')
    ''
    >>> remove_vowels("abcdef\nghijklm")
    'bcdf\nghjklm'
    >>> remove_vowels('abcdef')
    'bcdf'
    >>> remove_vowels('aaaaa')
    ''
    >>> remove_vowels('aaBAA')
    'B'
    >>> remove_vowels('zbcd')
    'zbcd'
    """
```

**ZH**

请补全下面的 Python 函数。

```python


def remove_vowels(text):
    """
    remove_vowels是一个函数，它接受一个字符串并返回没有元音字母的字符串。
    
    >>> remove_vowels('')
    ''
    >>> remove_vowels("abcdef\nghijklm")
    'bcdf\nghjklm'
    >>> remove_vowels('abcdef')
    'bcdf'
    >>> remove_vowels('aaaaa')
    ''
    >>> remove_vowels('aaBAA')
    'B'
    >>> remove_vowels('zbcd')
    'zbcd'
    """
```

---

### algo_05 · HumanEval-XL (python) · python/18

**EN**

Complete the following Python function.

```python


def below_threshold(l: list, t: int):
    """Return True if all numbers in the list l are below threshold t.
    >>> below_threshold([1, 2, 4, 10], 100)
    True
    >>> below_threshold([1, 20, 4, 10], 5)
    False
    """
```

**ZH**

请补全下面的 Python 函数。

```python


def below_threshold(l: list, t: int):
    """如果列表l中的所有数字都低于阈值t，则返回True。
    
    >>> below_threshold([1, 2, 4, 10], 100)
    True
    >>> below_threshold([1, 20, 4, 10], 5)
    False
    """
```

---

### algo_06 · HumanEval-XL (python) · python/22

**EN**

Complete the following Python function.

```python


def common(l1: list, l2: list):
    """Return sorted unique common elements for two lists.
    >>> common([1, 4, 3, 34, 653, 2, 5], [5, 7, 1, 5, 9, 653, 121])
    [1, 5, 653]
    >>> common([5, 3, 2, 8], [3, 2])
    [2, 3]

    """
```

**ZH**

请补全下面的 Python 函数。

```python


def common(l1: list, l2: list):
    """返回两个列表中排序后的唯一公共元素。
    
    >>> common([1, 4, 3, 34, 653, 2, 5], [5, 7, 1, 5, 9, 653, 121])
    [1, 5, 653]
    >>> common([5, 3, 2, 8], [3, 2])
    [2, 3]

    """
```

---

### algo_07 · HumanEval-XL (python) · python/30

**EN**

Complete the following Python function.

```python

def will_it_fly(q,w):
    '''
    Write a function that returns True if the object q will fly, and False otherwise.
    The object q will fly if it's balanced (it is a palindromic list) and the sum of its elements is less than or equal the maximum possible weight w.

    Example:
    will_it_fly([1, 2], 5) ➞ False 
    # 1+2 is less than the maximum possible weight, but it's unbalanced.

    will_it_fly([3, 2, 3], 1) ➞ False
    # it's balanced, but 3+2+3 is more than the maximum possible weight.

    will_it_fly([3, 2, 3], 9) ➞ True
    # 3+2+3 is less than the maximum possible weight, and it's balanced.

    will_it_fly([3], 5) ➞ True
    # 3 is less than the maximum possible weight, and it's balanced.
    '''
```

**ZH**

请补全下面的 Python 函数。

```python

def will_it_fly(q,w):
    '''
    编写一个函数，如果对象q能够飞行则返回True，否则返回False。
    如果对象q平衡（它是一个回文列表）且其元素的总和小于或等于最大可能重量w，则对象q将飞行。

        示例：
    will_it_fly([1, 2], 5) ➞ False 
    # 1+2小于最大可能重量，但不平衡。

        will_it_fly([3, 2, 3], 1) ➞ False
    # 它是平衡的，但3+2+3大于最大可能重量。

        will_it_fly([3, 2, 3], 9) ➞ True
    # 3+2+3小于最大可能重量，且平衡。

        will_it_fly([3], 5) ➞ True
    # 3小于最大可能重量，且平衡。
    
    '''
```

---

### algo_08 · HumanEval-XL (python) · python/32

**EN**

Complete the following Python function.

```python

def decimal_to_binary(decimal):
    """You will be given a number in decimal form and your task is to convert it to
    binary format. The function should return a string, with each character representing a binary
    number. Each character in the string will be '0' or '1'.

    There will be an extra couple of characters 'db' at the beginning and at the end of the string.
    The extra characters are there to help with the format.

    Examples:
    decimal_to_binary(15)   # returns "db1111db"
    decimal_to_binary(32)   # returns "db100000db"
    """
```

**ZH**

请补全下面的 Python 函数。

```python

def decimal_to_binary(decimal):
    """你将会得到一个十进制数，你的任务是将它转换成二进制格式。该函数应该返回一个字符串，每个字符代表一个二进制数。字符串中的每个字符都将是'0'或'1'。

    字符串开头和结尾会有额外的字符'db'。这些额外的字符是为了帮助格式化。

    例子：
    
    decimal_to_binary(15)   # returns "db1111db"
    decimal_to_binary(32)   # returns "db100000db"
    """
```

---

### algo_09 · HumanEval-XL (python) · python/35

**EN**

Complete the following Python function.

```python

def prime_length(string):
    """Write a function that takes a string and returns True if the string
    length is a prime number or False otherwise
    Examples
    prime_length('Hello') == True
    prime_length('abcdcba') == True
    prime_length('kittens') == True
    prime_length('orange') == False
    """
```

**ZH**

请补全下面的 Python 函数。

```python

def prime_length(string):
    """编写一个函数，它接受一个字符串并返回True，如果字符串长度是一个质数，否则返回False。
示例：
    
    prime_length('Hello') == True
    prime_length('abcdcba') == True
    prime_length('kittens') == True
    prime_length('orange') == False
    """
```

---

### algo_10 · HumanEval-XL (python) · python/37

**EN**

Complete the following Python function.

```python

def get_row(lst, x):
    """
    You are given a 2 dimensional data, as a nested lists,
    which is similar to matrix, however, unlike matrices,
    each row may contain a different number of columns.
    Given lst, and integer x, find integers x in the list,
    and return list of tuples, [(x1, y1), (x2, y2) ...] such that
    each tuple is a coordinate - (row, columns), starting with 0.
    Sort coordinates initially by rows in ascending order.
    Also, sort coordinates of the row by columns in descending order.
    
    Examples:
    get_row([
      [1,2,3,4,5,6],
      [1,2,3,4,1,6],
      [1,2,3,4,5,1]
    ], 1) == [(0, 0), (1, 4), (1, 0), (2, 5), (2, 0)]
    get_row([], 1) == []
    get_row([[], [1], [1, 2, 3]], 3) == [(2, 2)]
    """
```

**ZH**

请补全下面的 Python 函数。

```python

def get_row(lst, x):
    """
    给定一个二维数据，作为嵌套列表，类似于矩阵，但与矩阵不同的是，每行可能包含不同数量的列。给定lst和整数x，在列表中查找整数x，并返回元组列表[(x1，y1)，（x2，y2）...]，使得每个元组都是一个坐标-（行，列），从0开始。最初按行按升序排序坐标。此外，按列按降序排序行的坐标。

    例子：
    
    get_row([
      [1,2,3,4,5,6],
      [1,2,3,4,1,6],
      [1,2,3,4,5,1]
    ], 1) == [(0, 0), (1, 4), (1, 0), (2, 5), (2, 0)]
    get_row([], 1) == []
    get_row([[], [1], [1, 2, 3]], 3) == [(2, 2)]
    """
```

---

### algo_11 · HumanEval-XL (python) · python/40

**EN**

Complete the following Python function.

```python


def skjkasdkd(lst):
    """You are given a list of integers.
    You need to find the largest prime value and return the sum of its digits.

    Examples:
    For lst = [0,3,2,1,3,5,7,4,5,5,5,2,181,32,4,32,3,2,32,324,4,3] the output should be 10
    For lst = [1,0,1,8,2,4597,2,1,3,40,1,2,1,2,4,2,5,1] the output should be 25
    For lst = [1,3,1,32,5107,34,83278,109,163,23,2323,32,30,1,9,3] the output should be 13
    For lst = [0,724,32,71,99,32,6,0,5,91,83,0,5,6] the output should be 11
    For lst = [0,81,12,3,1,21] the output should be 3
    For lst = [0,8,1,2,1,7] the output should be 7
    """
```

**ZH**

请补全下面的 Python 函数。

```python


def skjkasdkd(lst):
    """给定一个整数列表。
你需要找到最大的质数值并返回其数字之和。

    例子：
    
    For lst = [0,3,2,1,3,5,7,4,5,5,5,2,181,32,4,32,3,2,32,324,4,3] the output should be 10
    For lst = [1,0,1,8,2,4597,2,1,3,40,1,2,1,2,4,2,5,1] the output should be 25
    For lst = [1,3,1,32,5107,34,83278,109,163,23,2323,32,30,1,9,3] the output should be 13
    For lst = [0,724,32,71,99,32,6,0,5,91,83,0,5,6] the output should be 11
    For lst = [0,81,12,3,1,21] the output should be 3
    For lst = [0,8,1,2,1,7] the output should be 7
    """
```

---

### algo_12 · HumanEval-XL (python) · python/49

**EN**

Complete the following Python function.

```python

def move_one_ball(arr):
    """We have an array 'arr' of N integers arr[1], arr[2], ..., arr[N].The
    numbers in the array will be randomly ordered. Your task is to determine if
    it is possible to get an array sorted in non-decreasing order by performing 
    the following operation on the given array:
        You are allowed to perform right shift operation any number of times.
    
    One right shift operation means shifting all elements of the array by one
    position in the right direction. The last element of the array will be moved to
    the starting position in the array i.e. 0th index. 

    If it is possible to obtain the sorted array by performing the above operation
    then return True else return False.
    If the given array is empty then return True.

    Note: The given list is guaranteed to have unique elements.

    For Example:
    
    move_one_ball([3, 4, 5, 1, 2])==>True
    Explanation: By performin 2 right shift operations, non-decreasing order can
                 be achieved for the given array.
    move_one_ball([3, 5, 4, 1, 2])==>False
    Explanation:It is not possible to get non-decreasing order for the given
                array by performing any number of right shift operations.
                
    """
```

**ZH**

请补全下面的 Python 函数。

```python

def move_one_ball(arr):
    """我们有一个由N个整数组成的数组'arr'，数组中的数字将是随机排序的。你的任务是确定是否可以通过对给定数组执行以下操作来获得按非递减顺序排序的数组：

        您可以执行任意次数的右移操作。
    
    一个右移操作意味着将数组的所有元素向右移动一个位置。数组的最后一个元素将移动到数组的起始位置，即0号索引。

        如果可以通过执行上述操作获得排序后的数组，则返回True，否则返回False。
    如果给定的数组为空，则返回True。

        注意：给定的列表保证具有唯一元素。

        例如：
    
    move_one_ball([3, 4, 5, 1, 2])==>True
    解释：通过执行2次右移操作，可以为给定数组实现非递减顺序。
    move_one_ball([3, 5, 4, 1, 2])==>False
    解释：通过执行任意数量的右移操作，无法为给定数组获得非递减顺序。
    
                
    """
```

---

### algo_13 · HumanEval-XL (python) · python/51

**EN**

Complete the following Python function.

```python

def reverse_delete(s,c):
    """Task
    We are given two strings s and c, you have to deleted all the characters in s that are equal to any character in c
    then check if the result string is palindrome.
    A string is called palindrome if it reads the same backward as forward.
    You should return a tuple containing the result string and True/False for the check.
    Example
    For s = "abcde", c = "ae", the result should be ('bcd',False)
    For s = "abcdef", c = "b"  the result should be ('acdef',False)
    For s = "abcdedcba", c = "ab", the result should be ('cdedc',True)
    """
```

**ZH**

请补全下面的 Python 函数。

```python

def reverse_delete(s,c):
    """任务
给定两个字符串s和c，您必须删除s中所有与c中任何字符相等的字符，然后检查结果字符串是否为回文。
如果一个字符串从前往后读和从后往前读是一样的，那么这个字符串就是回文的。
您应该返回一个包含结果字符串和True/False检查的元组。
例子
对于s =“abcde”，c =“ae”，结果应该是（'bcd'，False）
对于s =“abcdef”，c =“b”，结果应该是（'acdef'，False）
对于s =“abcdedcba”，c =“ab”，结果应该是（'cdedc'，True）
    
    """
```

---

### algo_14 · HumanEval-XL (python) · python/57

**EN**

Complete the following Python function.

```python

def tri(n):
    """Everyone knows Fibonacci sequence, it was studied deeply by mathematicians in 
    the last couple centuries. However, what people don't know is Tribonacci sequence.
    Tribonacci sequence is defined by the recurrence:
    tri(1) = 3
    tri(n) = 1 + n / 2, if n is even.
    tri(n) =  tri(n - 1) + tri(n - 2) + tri(n + 1), if n is odd.
    For example:
    tri(2) = 1 + (2 / 2) = 2
    tri(4) = 3
    tri(3) = tri(2) + tri(1) + tri(4)
           = 2 + 3 + 3 = 8 
    You are given a non-negative integer number n, you have to a return a list of the 
    first n + 1 numbers of the Tribonacci sequence.
    Examples:
    tri(3) = [1, 3, 2, 8]
    """
```

**ZH**

请补全下面的 Python 函数。

```python

def tri(n):
    """每个人都知道斐波那契数列，在过去的几个世纪里，数学家们对其进行了深入研究。然而，人们不知道的是特里波那契数列。特里波那契数列由递归定义：
tri(1) = 3
tri(n) = 1 + n / 2，如果n是偶数。
tri(n) = tri(n - 1) + tri(n - 2) + tri(n + 1)，如果n是奇数。
例如：
tri(2) = 1 + (2 / 2) = 2
tri(4) = 3
tri(3) = tri(2) + tri(1) + tri(4)
= 2 + 3 + 3 = 8
给定一个非负整数n，您必须返回特里波那契数列的前n + 1个数字的列表。
例子：
tri(3) = [1, 3, 2, 8]
    
    """
```

---

### algo_15 · HumanEval-XL (python) · python/67

**EN**

Complete the following Python function.

```python

def order_by_points(nums):
    """
    Write a function which sorts the given list of integers
    in ascending order according to the sum of their digits.
    Note: if there are several items with similar sum of their digits,
    order them based on their index in original list.

    For example:
    >>> order_by_points([1, 11, -1, -11, -12]) == [-1, -11, 1, -12, 11]
    >>> order_by_points([]) == []
    """
```

**ZH**

请补全下面的 Python 函数。

```python

def order_by_points(nums):
    """
    编写一个函数，根据数字的各位数字之和，将给定的整数列表按升序排序。
注意：如果有多个数字的各位数字之和相似，则按照它们在原始列表中的索引排序。

    例如：
    
    >>> order_by_points([1, 11, -1, -11, -12]) == [-1, -11, 1, -12, 11]
    >>> order_by_points([]) == []
    """
```

---

### algo_16 · HumanEval-XL (python) · python/68

**EN**

Complete the following Python function.

```python

def specialFilter(nums):
    """Write a function that takes an array of numbers as input and returns 
    the number of elements in the array that are greater than 10 and both 
    first and last digits of a number are odd (1, 3, 5, 7, 9).
    For example:
    specialFilter([15, -73, 14, -15]) => 1 
    specialFilter([33, -2, -3, 45, 21, 109]) => 2
    """
```

**ZH**

请补全下面的 Python 函数。

```python

def specialFilter(nums):
    """编写一个函数，它以数字数组作为输入，并返回数组中大于10且数字的第一个和最后一个数字都是奇数（1、3、5、7、9）的元素数量。例如：
    
    specialFilter([15, -73, 14, -15]) => 1 
    specialFilter([33, -2, -3, 45, 21, 109]) => 2
    """
```

---

### algo_17 · HumanEval-XL (python) · python/70

**EN**

Complete the following Python function.

```python

def bf(planet1, planet2):
    '''
    There are eight planets in our solar system: the closerst to the Sun 
    is Mercury, the next one is Venus, then Earth, Mars, Jupiter, Saturn, 
    Uranus, Neptune.
    Write a function that takes two planet names as strings planet1 and planet2. 
    The function should return a tuple containing all planets whose orbits are 
    located between the orbit of planet1 and the orbit of planet2, sorted by 
    the proximity to the sun. 
    The function should return an empty tuple if planet1 or planet2
    are not correct planet names. 
    Examples
    bf("Jupiter", "Neptune") ==> ("Saturn", "Uranus")
    bf("Earth", "Mercury") ==> ("Venus")
    bf("Mercury", "Uranus") ==> ("Venus", "Earth", "Mars", "Jupiter", "Saturn")
    '''
```

**ZH**

请补全下面的 Python 函数。

```python

def bf(planet1, planet2):
    '''
    我们的太阳系中有八颗行星：最靠近太阳的是水星，其次是金星，然后是地球、火星、木星、土星、天王星和海王星。编写一个函数，该函数接受两个行星名称作为字符串planet1和planet2。该函数应返回一个元组，其中包含所有轨道位于planet1和planet2之间的行星，按距离太阳的近度排序。如果planet1或planet2不是正确的行星名称，则函数应返回一个空元组。示例
    
    bf("Jupiter", "Neptune") ==> ("Saturn", "Uranus")
    bf("Earth", "Mercury") ==> ("Venus")
    bf("Mercury", "Uranus") ==> ("Venus", "Earth", "Mars", "Jupiter", "Saturn")
    '''
```

---

### algo_18 · HumanEval-XL (python) · python/72

**EN**

Complete the following Python function.

```python

def double_the_difference(lst):
    '''
    Given a list of numbers, return the sum of squares of the numbers
    in the list that are odd. Ignore numbers that are negative or not integers.
    
    double_the_difference([1, 3, 2, 0]) == 1 + 9 + 0 + 0 = 10
    double_the_difference([-1, -2, 0]) == 0
    double_the_difference([9, -2]) == 81
    double_the_difference([0]) == 0  
   
    If the input list is empty, return 0.
    '''
```

**ZH**

请补全下面的 Python 函数。

```python

def double_the_difference(lst):
    '''
    给定一个数字列表，返回列表中奇数的平方和。忽略负数或非整数。

    double_the_difference([1, 3, 2, 0]) == 1 + 9 + 0 + 0 = 10
double_the_difference([-1, -2, 0]) == 0
double_the_difference([9, -2]) == 81
double_the_difference([0]) == 0

    如果输入列表为空，则返回0。
    
    '''
```

---

### algo_19 · HumanEval-XL (python) · python/74

**EN**

Complete the following Python function.

```python

def cycpattern_check(a , b):
    """You are given 2 words. You need to return True if the second word or any of its rotations is a substring in the first word
    cycpattern_check("abcd","abd") => False
    cycpattern_check("hello","ell") => True
    cycpattern_check("whassup","psus") => False
    cycpattern_check("abab","baa") => True
    cycpattern_check("efef","eeff") => False
    cycpattern_check("himenss","simen") => True

    """
```

**ZH**

请补全下面的 Python 函数。

```python

def cycpattern_check(a , b):
    """给定两个单词。如果第二个单词或其任何旋转是第一个单词的子字符串，则需要返回True。
    
    cycpattern_check("abcd","abd") => False
    cycpattern_check("hello","ell") => True
    cycpattern_check("whassup","psus") => False
    cycpattern_check("abab","baa") => True
    cycpattern_check("efef","eeff") => False
    cycpattern_check("himenss","simen") => True

    """
```

---

### algo_20 · HumanEval-XL (python) · python/76

**EN**

Complete the following Python function.

```python

def right_angle_triangle(a, b, c):
    '''
    Given the lengths of the three sides of a triangle. Return True if the three
    sides form a right-angled triangle, False otherwise.
    A right-angled triangle is a triangle in which one angle is right angle or 
    90 degree.
    Example:
    right_angle_triangle(3, 4, 5) == True
    right_angle_triangle(1, 2, 3) == False
    '''
```

**ZH**

请补全下面的 Python 函数。

```python

def right_angle_triangle(a, b, c):
    '''
    给定三角形的三条边长。如果这三条边可以组成一个直角三角形，则返回True，否则返回False。
    直角三角形是一个其中一个角是直角或90度的三角形。
    例子：
    
    right_angle_triangle(3, 4, 5) == True
    right_angle_triangle(1, 2, 3) == False
    '''
```

---

## B. 基础编程题（MBPP，中文为本实验翻译）

### impl_01 · MBPP (sanitized) · 99

**EN**

Write a function to convert the given decimal number to its binary equivalent, represented as a string with no leading zeros. Your code should pass these tests:

```python
assert decimal_to_binary(8) == '1000'
assert decimal_to_binary(18) == '10010'
assert decimal_to_binary(7) == '111'
```

**ZH**

编写一个函数，把给定的十进制数转换为等价的二进制数，用不含前导零的字符串表示。你的代码应通过以下测试：

```python
assert decimal_to_binary(8) == '1000'
assert decimal_to_binary(18) == '10010'
assert decimal_to_binary(7) == '111'
```

---

### impl_02 · MBPP (sanitized) · 128

**EN**

Write a function to find words that are longer than n characters from a given list of words. Your code should pass these tests:

```python
assert long_words(3,"python is a programming language")==['python','programming','language']
assert long_words(2,"writing a program")==['writing','program']
assert long_words(5,"sorting list")==['sorting']
```

**ZH**

编写一个函数，从给定的单词列表中找出长度超过 n 个字符的单词。你的代码应通过以下测试：

```python
assert long_words(3,"python is a programming language")==['python','programming','language']
assert long_words(2,"writing a program")==['writing','program']
assert long_words(5,"sorting list")==['sorting']
```

---

### impl_03 · MBPP (sanitized) · 171

**EN**

Write a function to find the perimeter of a regular pentagon from the length of its sides. Your code should pass these tests:

```python
assert perimeter_pentagon(5) == 25
assert perimeter_pentagon(10) == 50
assert perimeter_pentagon(15) == 75
```

**ZH**

编写一个函数，根据边长求正五边形的周长。你的代码应通过以下测试：

```python
assert perimeter_pentagon(5) == 25
assert perimeter_pentagon(10) == 50
assert perimeter_pentagon(15) == 75
```

---

### impl_04 · MBPP (sanitized) · 267

**EN**

Write a python function that takes in an integer n and returns the sum of the squares of the first n odd natural numbers. Your code should pass these tests:

```python
assert square_Sum(2) == 10
assert square_Sum(3) == 35
assert square_Sum(4) == 84
```

**ZH**

编写一个 Python 函数，接受一个整数 n，返回前 n 个奇自然数的平方和。你的代码应通过以下测试：

```python
assert square_Sum(2) == 10
assert square_Sum(3) == 35
assert square_Sum(4) == 84
```

---

### impl_05 · MBPP (sanitized) · 398

**EN**

Write a function to compute the sum of digits of each number of a given list. Your code should pass these tests:

```python
assert sum_of_digits([10,2,56])==14
assert sum_of_digits([[10,20,4,5,'b',70,'a']])==19
assert sum_of_digits([10,20,-4,5,-70])==19
```

**ZH**

编写一个函数，计算给定列表中每个数的各位数字之和。你的代码应通过以下测试：

```python
assert sum_of_digits([10,2,56])==14
assert sum_of_digits([[10,20,4,5,'b',70,'a']])==19
assert sum_of_digits([10,20,-4,5,-70])==19
```

---

### impl_06 · MBPP (sanitized) · 406

**EN**

Write a python function to find whether the parity of a given number is odd. Your code should pass these tests:

```python
assert find_Parity(12) == False
assert find_Parity(7) == True
assert find_Parity(10) == False
```

**ZH**

编写一个 Python 函数，判断给定数字的奇偶性是否为奇。你的代码应通过以下测试：

```python
assert find_Parity(12) == False
assert find_Parity(7) == True
assert find_Parity(10) == False
```

---

### impl_07 · MBPP (sanitized) · 426

**EN**

Write a function to filter odd numbers. Your code should pass these tests:

```python
assert filter_oddnumbers([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])==[1,3,5,7,9]
assert filter_oddnumbers([10,20,45,67,84,93])==[45,67,93]
assert filter_oddnumbers([5,7,9,8,6,4,3])==[5,7,9,3]
```

**ZH**

编写一个函数，筛选出奇数。你的代码应通过以下测试：

```python
assert filter_oddnumbers([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])==[1,3,5,7,9]
assert filter_oddnumbers([10,20,45,67,84,93])==[45,67,93]
assert filter_oddnumbers([5,7,9,8,6,4,3])==[5,7,9,3]
```

---

### impl_08 · MBPP (sanitized) · 431

**EN**

Write a function that takes two lists and returns true if they have at least one common element. Your code should pass these tests:

```python
assert common_element([1,2,3,4,5], [5,6,7,8,9])==True
assert common_element([1,2,3,4,5], [6,7,8,9])==None
assert common_element(['a','b','c'], ['d','b','e'])==True
```

**ZH**

编写一个函数，接受两个列表，如果它们至少有一个共同元素则返回 true。你的代码应通过以下测试：

```python
assert common_element([1,2,3,4,5], [5,6,7,8,9])==True
assert common_element([1,2,3,4,5], [6,7,8,9])==None
assert common_element(['a','b','c'], ['d','b','e'])==True
```

---

### impl_09 · MBPP (sanitized) · 447

**EN**

Write a function to find cubes of individual elements in a list. Your code should pass these tests:

```python
assert cube_nums([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])==[1, 8, 27, 64, 125, 216, 343, 512, 729, 1000]
assert cube_nums([10,20,30])==([1000, 8000, 27000])
assert cube_nums([12,15])==([1728, 3375])
```

**ZH**

编写一个函数，求列表中各个元素的立方。你的代码应通过以下测试：

```python
assert cube_nums([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])==[1, 8, 27, 64, 125, 216, 343, 512, 729, 1000]
assert cube_nums([10,20,30])==([1000, 8000, 27000])
assert cube_nums([12,15])==([1728, 3375])
```

---

### impl_10 · MBPP (sanitized) · 452

**EN**

Write a function that gives loss amount on a sale if the given amount has loss else return 0. Your code should pass these tests:

```python
assert loss_amount(1500,1200)==0
assert loss_amount(100,200)==100
assert loss_amount(2000,5000)==3000
```

**ZH**

编写一个函数，如果给定金额的销售有亏损则给出亏损金额，否则返回 0。你的代码应通过以下测试：

```python
assert loss_amount(1500,1200)==0
assert loss_amount(100,200)==100
assert loss_amount(2000,5000)==3000
```

---

### impl_11 · MBPP (sanitized) · 462

**EN**

Write a function to find all possible combinations of the elements of a given list. Your code should pass these tests:

```python
assert combinations_list(['orange', 'red', 'green', 'blue'])==[[], ['orange'], ['red'], ['red', 'orange'], ['green'], ['green', 'orange'], ['green', 'red'], ['green', 'red', 'orange'], ['blue'], ['blue', 'orange'], ['blue', 'red'], ['blue', 'red', 'orange'], ['blue', 'green'], ['blue', 'green', 'orange'], ['blue', 'green', 'red'], ['blue', 'green', 'red', 'orange']]
assert combinations_list(['red', 'green', 'blue', 'white', 'black', 'orange'])==[[], ['red'], ['green'], ['green', 'red'], ['blue'], ['blue', 'red'], ['blue', 'green'], ['blue', 'green', 'red'], ['white'], ['white', 'red'], ['white', 'green'], ['white', 'green', 'red'], ['white', 'blue'], ['white', 'blue', 'red'], ['white', 'blue', 'green'], ['white', 'blue', 'green', 'red'], ['black'], ['black', 'red'], ['black', 'green'], ['black', 'green', 'red'], ['black', 'blue'], ['black', 'blue', 'red'], ['black', 'blue', 'green'], ['black', 'blue', 'green', 'red'], ['black', 'white'], ['black', 'white', 'red'], ['black', 'white', 'green'], ['black', 'white', 'green', 'red'], ['black', 'white', 'blue'], ['black', 'white', 'blue', 'red'], ['black', 'white', 'blue', 'green'], ['black', 'white', 'blue', 'green', 'red'], ['orange'], ['orange', 'red'], ['orange', 'green'], ['orange', 'green', 'red'], ['orange', 'blue'], ['orange', 'blue', 'red'], ['orange', 'blue', 'green'], ['orange', 'blue', 'green', 'red'], ['orange', 'white'], ['orange', 'white', 'red'], ['orange', 'white', 'green'], ['orange', 'white', 'green', 'red'], ['orange', 'white', 'blue'], ['orange', 'white', 'blue', 'red'], ['orange', 'white', 'blue', 'green'], ['orange', 'white', 'blue', 'green', 'red'], ['orange', 'black'], ['orange', 'black', 'red'], ['orange', 'black', 'green'], ['orange', 'black', 'green', 'red'], ['orange', 'black', 'blue'], ['orange', 'black', 'blue', 'red'], ['orange', 'black', 'blue', 'green'], ['orange', 'black', 'blue', 'green', 'red'], ['orange', 'black', 'white'], ['orange', 'black', 'white', 'red'], ['orange', 'black', 'white', 'green'], ['orange', 'black', 'white', 'green', 'red'], ['orange', 'black', 'white', 'blue'], ['orange', 'black', 'white', 'blue', 'red'], ['orange', 'black', 'white', 'blue', 'green'], ['orange', 'black', 'white', 'blue', 'green', 'red']]
assert combinations_list(['red', 'green', 'black', 'orange'])==[[], ['red'], ['green'], ['green', 'red'], ['black'], ['black', 'red'], ['black', 'green'], ['black', 'green', 'red'], ['orange'], ['orange', 'red'], ['orange', 'green'], ['orange', 'green', 'red'], ['orange', 'black'], ['orange', 'black', 'red'], ['orange', 'black', 'green'], ['orange', 'black', 'green', 'red']]
```

**ZH**

编写一个函数，找出给定列表中元素的所有可能组合。你的代码应通过以下测试：

```python
assert combinations_list(['orange', 'red', 'green', 'blue'])==[[], ['orange'], ['red'], ['red', 'orange'], ['green'], ['green', 'orange'], ['green', 'red'], ['green', 'red', 'orange'], ['blue'], ['blue', 'orange'], ['blue', 'red'], ['blue', 'red', 'orange'], ['blue', 'green'], ['blue', 'green', 'orange'], ['blue', 'green', 'red'], ['blue', 'green', 'red', 'orange']]
assert combinations_list(['red', 'green', 'blue', 'white', 'black', 'orange'])==[[], ['red'], ['green'], ['green', 'red'], ['blue'], ['blue', 'red'], ['blue', 'green'], ['blue', 'green', 'red'], ['white'], ['white', 'red'], ['white', 'green'], ['white', 'green', 'red'], ['white', 'blue'], ['white', 'blue', 'red'], ['white', 'blue', 'green'], ['white', 'blue', 'green', 'red'], ['black'], ['black', 'red'], ['black', 'green'], ['black', 'green', 'red'], ['black', 'blue'], ['black', 'blue', 'red'], ['black', 'blue', 'green'], ['black', 'blue', 'green', 'red'], ['black', 'white'], ['black', 'white', 'red'], ['black', 'white', 'green'], ['black', 'white', 'green', 'red'], ['black', 'white', 'blue'], ['black', 'white', 'blue', 'red'], ['black', 'white', 'blue', 'green'], ['black', 'white', 'blue', 'green', 'red'], ['orange'], ['orange', 'red'], ['orange', 'green'], ['orange', 'green', 'red'], ['orange', 'blue'], ['orange', 'blue', 'red'], ['orange', 'blue', 'green'], ['orange', 'blue', 'green', 'red'], ['orange', 'white'], ['orange', 'white', 'red'], ['orange', 'white', 'green'], ['orange', 'white', 'green', 'red'], ['orange', 'white', 'blue'], ['orange', 'white', 'blue', 'red'], ['orange', 'white', 'blue', 'green'], ['orange', 'white', 'blue', 'green', 'red'], ['orange', 'black'], ['orange', 'black', 'red'], ['orange', 'black', 'green'], ['orange', 'black', 'green', 'red'], ['orange', 'black', 'blue'], ['orange', 'black', 'blue', 'red'], ['orange', 'black', 'blue', 'green'], ['orange', 'black', 'blue', 'green', 'red'], ['orange', 'black', 'white'], ['orange', 'black', 'white', 'red'], ['orange', 'black', 'white', 'green'], ['orange', 'black', 'white', 'green', 'red'], ['orange', 'black', 'white', 'blue'], ['orange', 'black', 'white', 'blue', 'red'], ['orange', 'black', 'white', 'blue', 'green'], ['orange', 'black', 'white', 'blue', 'green', 'red']]
assert combinations_list(['red', 'green', 'black', 'orange'])==[[], ['red'], ['green'], ['green', 'red'], ['black'], ['black', 'red'], ['black', 'green'], ['black', 'green', 'red'], ['orange'], ['orange', 'red'], ['orange', 'green'], ['orange', 'green', 'red'], ['orange', 'black'], ['orange', 'black', 'red'], ['orange', 'black', 'green'], ['orange', 'black', 'green', 'red']]
```

---

### impl_12 · MBPP (sanitized) · 470

**EN**

Write a function to find the pairwise addition of the neighboring elements of the given tuple. Your code should pass these tests:

```python
assert add_pairwise((1, 5, 7, 8, 10)) == (6, 12, 15, 18)
assert add_pairwise((2, 6, 8, 9, 11)) == (8, 14, 17, 20)
assert add_pairwise((3, 7, 9, 10, 12)) == (10, 16, 19, 22)
```

**ZH**

编写一个函数，求给定元组中相邻元素两两相加的结果。你的代码应通过以下测试：

```python
assert add_pairwise((1, 5, 7, 8, 10)) == (6, 12, 15, 18)
assert add_pairwise((2, 6, 8, 9, 11)) == (8, 14, 17, 20)
assert add_pairwise((3, 7, 9, 10, 12)) == (10, 16, 19, 22)
```

---

### impl_13 · MBPP (sanitized) · 556

**EN**

Write a python function to count the number of pairs whose xor value is odd. Your code should pass these tests:

```python
assert find_Odd_Pair([5,4,7,2,1],5) == 6
assert find_Odd_Pair([7,2,8,1,0,5,11],7) == 12
assert find_Odd_Pair([1,2,3],3) == 2
```

**ZH**

编写一个 Python 函数，统计异或值为奇数的数对的个数。你的代码应通过以下测试：

```python
assert find_Odd_Pair([5,4,7,2,1],5) == 6
assert find_Odd_Pair([7,2,8,1,0,5,11],7) == 12
assert find_Odd_Pair([1,2,3],3) == 2
```

---

### impl_14 · MBPP (sanitized) · 583

**EN**

Write a function which returns nth catalan number. Your code should pass these tests:

```python
assert catalan_number(10)==16796
assert catalan_number(9)==4862
assert catalan_number(7)==429
```

**ZH**

编写一个函数，返回第 n 个卡塔兰数。你的代码应通过以下测试：

```python
assert catalan_number(10)==16796
assert catalan_number(9)==4862
assert catalan_number(7)==429
```

---

### impl_15 · MBPP (sanitized) · 589

**EN**

Write a function to find perfect squares between two given numbers. Your code should pass these tests:

```python
assert perfect_squares(1,30)==[1, 4, 9, 16, 25]
assert perfect_squares(50,100)==[64, 81, 100]
assert perfect_squares(100,200)==[100, 121, 144, 169, 196]
```

**ZH**

编写一个函数，找出两个给定数字之间的完全平方数。你的代码应通过以下测试：

```python
assert perfect_squares(1,30)==[1, 4, 9, 16, 25]
assert perfect_squares(50,100)==[64, 81, 100]
assert perfect_squares(100,200)==[100, 121, 144, 169, 196]
```

---

### impl_16 · MBPP (sanitized) · 635

**EN**

Write a function to sort the given list. Your code should pass these tests:

```python
assert heap_sort([1, 3, 5, 7, 9, 2, 4, 6, 8, 0])==[0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
assert heap_sort([25, 35, 22, 85, 14, 65, 75, 25, 58])==[14, 22, 25, 25, 35, 58, 65, 75, 85]
assert heap_sort( [7, 1, 9, 5])==[1,5,7,9]
```

**ZH**

编写一个函数，对给定的列表排序。你的代码应通过以下测试：

```python
assert heap_sort([1, 3, 5, 7, 9, 2, 4, 6, 8, 0])==[0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
assert heap_sort([25, 35, 22, 85, 14, 65, 75, 25, 58])==[14, 22, 25, 25, 35, 58, 65, 75, 85]
assert heap_sort( [7, 1, 9, 5])==[1,5,7,9]
```

---

### impl_17 · MBPP (sanitized) · 641

**EN**

Write a function to find the nth nonagonal number. Your code should pass these tests:

```python
assert is_nonagonal(10) == 325
assert is_nonagonal(15) == 750
assert is_nonagonal(18) == 1089
```

**ZH**

编写一个函数，求第 n 个九边形数。你的代码应通过以下测试：

```python
assert is_nonagonal(10) == 325
assert is_nonagonal(15) == 750
assert is_nonagonal(18) == 1089
```

---

### impl_18 · MBPP (sanitized) · 724

**EN**

Write a function that takes base and power as arguments and calculate the sum of all digits of the base to the specified power. Your code should pass these tests:

```python
assert power_base_sum(2,100)==115
assert power_base_sum(8,10)==37
assert power_base_sum(8,15)==62
assert power_base_sum(3,3)==9
```

**ZH**

编写一个函数，接受底数和指数作为参数，计算底数的指定次幂的各位数字之和。你的代码应通过以下测试：

```python
assert power_base_sum(2,100)==115
assert power_base_sum(8,10)==37
assert power_base_sum(8,15)==62
assert power_base_sum(3,3)==9
```

---

### impl_19 · MBPP (sanitized) · 725

**EN**

Write a function to extract values between quotation marks " " of the given string. Your code should pass these tests:

```python
assert extract_quotation('Cortex "A53" Based "multi" tasking "Processor"') == ['A53', 'multi', 'Processor']
assert extract_quotation('Cast your "favorite" entertainment "apps"') == ['favorite', 'apps']
assert extract_quotation('Watch content "4k Ultra HD" resolution with "HDR 10" Support') == ['4k Ultra HD', 'HDR 10']
assert extract_quotation("Watch content '4k Ultra HD' resolution with 'HDR 10' Support") == []
```

**ZH**

编写一个函数，提取给定字符串中引号 " " 之间的值。你的代码应通过以下测试：

```python
assert extract_quotation('Cortex "A53" Based "multi" tasking "Processor"') == ['A53', 'multi', 'Processor']
assert extract_quotation('Cast your "favorite" entertainment "apps"') == ['favorite', 'apps']
assert extract_quotation('Watch content "4k Ultra HD" resolution with "HDR 10" Support') == ['4k Ultra HD', 'HDR 10']
assert extract_quotation("Watch content '4k Ultra HD' resolution with 'HDR 10' Support") == []
```

---

### impl_20 · MBPP (sanitized) · 782

**EN**

Write a python function to find the sum of all odd length subarrays. https://www.geeksforgeeks.org/sum-of-all-odd-length-subarrays/ Your code should pass these tests:

```python
assert odd_length_sum([1,2,4]) == 14
assert odd_length_sum([1,2,1,2]) == 15
assert odd_length_sum([1,7]) == 8
```

**ZH**

编写一个 Python 函数，求所有奇数长度子数组的和。https://www.geeksforgeeks.org/sum-of-all-odd-length-subarrays/你的代码应通过以下测试：

```python
assert odd_length_sum([1,2,4]) == 14
assert odd_length_sum([1,2,1,2]) == 15
assert odd_length_sum([1,7]) == 8
```

---

## C. Bug 修复（QuixBugs，程序原样使用）

### bugfix_01 · QuixBugs (python) · flatten

**EN**

The following Python program contains a bug on a single line. Find and fix the bug, and provide the corrected program.

```python
def flatten(arr):
    for x in arr:
        if isinstance(x, list):
            for y in flatten(x):
                yield y
        else:
            yield flatten(x)



"""
Flatten

Flattens a nested list data structure into a single list.


Input:
    arr: A list

Precondition:
    The input has no list containment cycles

Output:
    A generator for the input's non-list objects

Example:
    >>> list(flatten([[1, [], [2, 3]], [[4]], 5]))
    [1, 2, 3, 4, 5]
"""
```

**ZH**

下面的 Python 程序中有一行存在 bug。请找出并修复这个 bug，并给出修正后的程序。

```python
def flatten(arr):
    for x in arr:
        if isinstance(x, list):
            for y in flatten(x):
                yield y
        else:
            yield flatten(x)



"""
Flatten

Flattens a nested list data structure into a single list.


Input:
    arr: A list

Precondition:
    The input has no list containment cycles

Output:
    A generator for the input's non-list objects

Example:
    >>> list(flatten([[1, [], [2, 3]], [[4]], 5]))
    [1, 2, 3, 4, 5]
"""
```

---

### bugfix_02 · QuixBugs (python) · get_factors

**EN**

The following Python program contains a bug on a single line. Find and fix the bug, and provide the corrected program.

```python

def get_factors(n):
    if n == 1:
        return []

    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return [i] + get_factors(n // i)

    return []


"""
Prime Factorization


Factors an int using naive trial division.

Input:
    n: An int to factor

Output:
    A list of the prime factors of n in sorted order with repetition

Precondition:
    n >= 1

Examples:
    >>> get_factors(1)
    []
    >>> get_factors(100)
    [2, 2, 5, 5]
    >>> get_factors(101)
    [101]
"""
```

**ZH**

下面的 Python 程序中有一行存在 bug。请找出并修复这个 bug，并给出修正后的程序。

```python

def get_factors(n):
    if n == 1:
        return []

    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return [i] + get_factors(n // i)

    return []


"""
Prime Factorization


Factors an int using naive trial division.

Input:
    n: An int to factor

Output:
    A list of the prime factors of n in sorted order with repetition

Precondition:
    n >= 1

Examples:
    >>> get_factors(1)
    []
    >>> get_factors(100)
    [2, 2, 5, 5]
    >>> get_factors(101)
    [101]
"""
```

---

### bugfix_03 · QuixBugs (python) · is_valid_parenthesization

**EN**

The following Python program contains a bug on a single line. Find and fix the bug, and provide the corrected program.

```python

def is_valid_parenthesization(parens):
    depth = 0
    for paren in parens:
        if paren == '(':
            depth += 1
        else:
            depth -= 1
            if depth < 0:
                return False

    return True


"""
Nested Parens
Input:
    parens: A string of parentheses

Precondition:
    all(paren in '()' for paren in parens)

Output:
    Whether the parentheses are properly nested

Examples:
    >>> is_valid_parenthesization('((()()))()')
    True
    >>> is_valid_parenthesization(')()(')
    False
"""
```

**ZH**

下面的 Python 程序中有一行存在 bug。请找出并修复这个 bug，并给出修正后的程序。

```python

def is_valid_parenthesization(parens):
    depth = 0
    for paren in parens:
        if paren == '(':
            depth += 1
        else:
            depth -= 1
            if depth < 0:
                return False

    return True


"""
Nested Parens
Input:
    parens: A string of parentheses

Precondition:
    all(paren in '()' for paren in parens)

Output:
    Whether the parentheses are properly nested

Examples:
    >>> is_valid_parenthesization('((()()))()')
    True
    >>> is_valid_parenthesization(')()(')
    False
"""
```

---

### bugfix_04 · QuixBugs (python) · knapsack

**EN**

The following Python program contains a bug on a single line. Find and fix the bug, and provide the corrected program.

```python

def knapsack(capacity, items):
    from collections import defaultdict
    memo = defaultdict(int)

    for i in range(1, len(items) + 1):
        weight, value = items[i - 1]

        for j in range(1, capacity + 1):
            memo[i, j] = memo[i - 1, j]

            if weight < j:
                memo[i, j] = max(
                    memo[i, j],
                    value + memo[i - 1, j - weight]
                )

    return memo[len(items), capacity]

"""
Knapsack
knapsack

You have a knapsack that can hold a maximum weight. You are given a selection of items, each with a weight and a value. You may
choose to take or leave each item, but you must choose items whose total weight does not exceed the capacity of your knapsack.

Input:
    capacity: Max weight the knapsack can hold, an int
    items: The items to choose from, a list of (weight, value) pairs

Output:
    The maximum total value of any combination of items that the knapsack can hold

Example:
    >>> knapsack(100, [(60, 10), (50, 8), (20, 4), (20, 4), (8, 3), (3, 2)])
    19
"""
```

**ZH**

下面的 Python 程序中有一行存在 bug。请找出并修复这个 bug，并给出修正后的程序。

```python

def knapsack(capacity, items):
    from collections import defaultdict
    memo = defaultdict(int)

    for i in range(1, len(items) + 1):
        weight, value = items[i - 1]

        for j in range(1, capacity + 1):
            memo[i, j] = memo[i - 1, j]

            if weight < j:
                memo[i, j] = max(
                    memo[i, j],
                    value + memo[i - 1, j - weight]
                )

    return memo[len(items), capacity]

"""
Knapsack
knapsack

You have a knapsack that can hold a maximum weight. You are given a selection of items, each with a weight and a value. You may
choose to take or leave each item, but you must choose items whose total weight does not exceed the capacity of your knapsack.

Input:
    capacity: Max weight the knapsack can hold, an int
    items: The items to choose from, a list of (weight, value) pairs

Output:
    The maximum total value of any combination of items that the knapsack can hold

Example:
    >>> knapsack(100, [(60, 10), (50, 8), (20, 4), (20, 4), (8, 3), (3, 2)])
    19
"""
```

---

### bugfix_05 · QuixBugs (python) · levenshtein

**EN**

The following Python program contains a bug on a single line. Find and fix the bug, and provide the corrected program.

```python
def levenshtein(source, target):
    if source == '' or target == '':
        return len(source) or len(target)

    elif source[0] == target[0]:
        return 1 + levenshtein(source[1:], target[1:])

    else:
        return 1 + min(
            levenshtein(source,     target[1:]),
            levenshtein(source[1:], target[1:]),
            levenshtein(source[1:], target)
        )

"""
Levenshtein Distance


Calculates the Levenshtein distance between two strings.  The Levenshtein distance is defined as the minimum amount of single-character edits (either removing a character, adding a character, or changing a character) necessary to transform a source string into a target string.

Input:
    source: The string you begin with.
    target: The string to transform into.

Output:
    The Levenshtein distance between the source and target.

Example:
    electron can be transformed into neutron by removing the e, turning the l into n, and turning the c into u.
    >>> levenshtein(electron, neutron)
    3
"""
```

**ZH**

下面的 Python 程序中有一行存在 bug。请找出并修复这个 bug，并给出修正后的程序。

```python
def levenshtein(source, target):
    if source == '' or target == '':
        return len(source) or len(target)

    elif source[0] == target[0]:
        return 1 + levenshtein(source[1:], target[1:])

    else:
        return 1 + min(
            levenshtein(source,     target[1:]),
            levenshtein(source[1:], target[1:]),
            levenshtein(source[1:], target)
        )

"""
Levenshtein Distance


Calculates the Levenshtein distance between two strings.  The Levenshtein distance is defined as the minimum amount of single-character edits (either removing a character, adding a character, or changing a character) necessary to transform a source string into a target string.

Input:
    source: The string you begin with.
    target: The string to transform into.

Output:
    The Levenshtein distance between the source and target.

Example:
    electron can be transformed into neutron by removing the e, turning the l into n, and turning the c into u.
    >>> levenshtein(electron, neutron)
    3
"""
```

---

### bugfix_06 · QuixBugs (python) · max_sublist_sum

**EN**

The following Python program contains a bug on a single line. Find and fix the bug, and provide the corrected program.

```python

def max_sublist_sum(arr):
    max_ending_here = 0
    max_so_far = 0

    for x in arr:
        max_ending_here = max_ending_here + x
        max_so_far = max(max_so_far, max_ending_here)

    return max_so_far


"""
Max Sublist Sum
max-sublist-sum

Efficient equivalent to max(sum(arr[i:j]) for 0 <= i <= j <= len(arr))

Algorithm source: WordAligned.org by Thomas Guest


Input:
    arr: A list of ints

Output:
    The maximum sublist sum

Example:
    >>> max_sublist_sum([4, -5, 2, 1, -1, 3])
    5
"""
```

**ZH**

下面的 Python 程序中有一行存在 bug。请找出并修复这个 bug，并给出修正后的程序。

```python

def max_sublist_sum(arr):
    max_ending_here = 0
    max_so_far = 0

    for x in arr:
        max_ending_here = max_ending_here + x
        max_so_far = max(max_so_far, max_ending_here)

    return max_so_far


"""
Max Sublist Sum
max-sublist-sum

Efficient equivalent to max(sum(arr[i:j]) for 0 <= i <= j <= len(arr))

Algorithm source: WordAligned.org by Thomas Guest


Input:
    arr: A list of ints

Output:
    The maximum sublist sum

Example:
    >>> max_sublist_sum([4, -5, 2, 1, -1, 3])
    5
"""
```

---

### bugfix_07 · QuixBugs (python) · pascal

**EN**

The following Python program contains a bug on a single line. Find and fix the bug, and provide the corrected program.

```python

def pascal(n):
    rows = [[1]]
    for r in range(1, n):
        row = []
        for c in range(0, r):
            upleft = rows[r - 1][c - 1] if c > 0 else 0
            upright = rows[r - 1][c] if c < r else 0
            row.append(upleft + upright)
        rows.append(row)

    return rows


"""
Pascal's Triangle
pascal



Input:
    n: The number of rows to return

Precondition:
    n >= 1

Output:
    The first n rows of Pascal's triangle as a list of n lists

Example:
    >>> pascal(5)
    [[1], [1, 1], [1, 2, 1], [1, 3, 3, 1], [1, 4, 6, 4, 1]]
"""
```

**ZH**

下面的 Python 程序中有一行存在 bug。请找出并修复这个 bug，并给出修正后的程序。

```python

def pascal(n):
    rows = [[1]]
    for r in range(1, n):
        row = []
        for c in range(0, r):
            upleft = rows[r - 1][c - 1] if c > 0 else 0
            upright = rows[r - 1][c] if c < r else 0
            row.append(upleft + upright)
        rows.append(row)

    return rows


"""
Pascal's Triangle
pascal



Input:
    n: The number of rows to return

Precondition:
    n >= 1

Output:
    The first n rows of Pascal's triangle as a list of n lists

Example:
    >>> pascal(5)
    [[1], [1, 1], [1, 2, 1], [1, 3, 3, 1], [1, 4, 6, 4, 1]]
"""
```

---

### bugfix_08 · QuixBugs (python) · possible_change

**EN**

The following Python program contains a bug on a single line. Find and fix the bug, and provide the corrected program.

```python
# Python 3
def possible_change(coins, total):
    if total == 0:
        return 1
    if total < 0:
        return 0

    first, *rest = coins
    return possible_change(coins, total - first) + possible_change(rest, total)



"""
Making Change
change


Input:
    coins: A list of positive ints representing coin denominations
    total: An int value to make change for

Output:
    The number of distinct ways to make change adding up to total using only coins of the given values.
    For example, there are exactly four distinct ways to make change for the value 11 using coins [1, 5, 10, 25]:
        1. {1: 11, 5: 0, 10: 0, 25: 0}
        2. {1: 6, 5: 1, 10: 0, 25: 0}
        3. {1: 1, 5: 2, 10: 0, 25: 0}
        4. {1: 1, 5: 0, 10: 1, 25: 0}

Example:
    >>> possible_change([1, 5, 10, 25], 11)
    4
"""
```

**ZH**

下面的 Python 程序中有一行存在 bug。请找出并修复这个 bug，并给出修正后的程序。

```python
# Python 3
def possible_change(coins, total):
    if total == 0:
        return 1
    if total < 0:
        return 0

    first, *rest = coins
    return possible_change(coins, total - first) + possible_change(rest, total)



"""
Making Change
change


Input:
    coins: A list of positive ints representing coin denominations
    total: An int value to make change for

Output:
    The number of distinct ways to make change adding up to total using only coins of the given values.
    For example, there are exactly four distinct ways to make change for the value 11 using coins [1, 5, 10, 25]:
        1. {1: 11, 5: 0, 10: 0, 25: 0}
        2. {1: 6, 5: 1, 10: 0, 25: 0}
        3. {1: 1, 5: 2, 10: 0, 25: 0}
        4. {1: 1, 5: 0, 10: 1, 25: 0}

Example:
    >>> possible_change([1, 5, 10, 25], 11)
    4
"""
```

---

### bugfix_09 · QuixBugs (python) · shunting_yard

**EN**

The following Python program contains a bug on a single line. Find and fix the bug, and provide the corrected program.

```python

def shunting_yard(tokens):
    precedence = {
        '+': 1,
        '-': 1,
        '*': 2,
        '/': 2
    }

    rpntokens = []
    opstack = []
    for token in tokens:
        if isinstance(token, int):
            rpntokens.append(token)
        else:
            while opstack and precedence[token] <= precedence[opstack[-1]]:
                rpntokens.append(opstack.pop())

    while opstack:
        rpntokens.append(opstack.pop())

    return rpntokens


"""
Infix to RPN Conversion
shunting-yard


Uses Dijkstra's shunting-yard algorithm to transform infix notation into equivalent Reverse Polish Notation.

Input:
    tokens: A list of tokens in infix notation

Precondition:
    all(isinstance(token, int) or token in '+-*/' for token in tokens)

Output:
    The input tokens reordered into Reverse Polish Notation

Examples:
    >>> shunting_yard([10, '-', 5, '-', 2])
    [10, 5, '-', 2, '-']
    >>> shunting_yard([34, '-', 12, '/', 5])
    [34, 12, 5, '/' ,'-']
    >>> shunting_yard([4, '+', 9, '*', 9, '-', 10, '+', 13])
    [4, 9, 9, '*', '+', 10, '-', 13, '+']
"""
```

**ZH**

下面的 Python 程序中有一行存在 bug。请找出并修复这个 bug，并给出修正后的程序。

```python

def shunting_yard(tokens):
    precedence = {
        '+': 1,
        '-': 1,
        '*': 2,
        '/': 2
    }

    rpntokens = []
    opstack = []
    for token in tokens:
        if isinstance(token, int):
            rpntokens.append(token)
        else:
            while opstack and precedence[token] <= precedence[opstack[-1]]:
                rpntokens.append(opstack.pop())

    while opstack:
        rpntokens.append(opstack.pop())

    return rpntokens


"""
Infix to RPN Conversion
shunting-yard


Uses Dijkstra's shunting-yard algorithm to transform infix notation into equivalent Reverse Polish Notation.

Input:
    tokens: A list of tokens in infix notation

Precondition:
    all(isinstance(token, int) or token in '+-*/' for token in tokens)

Output:
    The input tokens reordered into Reverse Polish Notation

Examples:
    >>> shunting_yard([10, '-', 5, '-', 2])
    [10, 5, '-', 2, '-']
    >>> shunting_yard([34, '-', 12, '/', 5])
    [34, 12, 5, '/' ,'-']
    >>> shunting_yard([4, '+', 9, '*', 9, '-', 10, '+', 13])
    [4, 9, 9, '*', '+', 10, '-', 13, '+']
"""
```

---

### bugfix_10 · QuixBugs (python) · topological_ordering

**EN**

The following Python program contains a bug on a single line. Find and fix the bug, and provide the corrected program.

```python
def topological_ordering(nodes):
    ordered_nodes = [node for node in nodes if not node.incoming_nodes]

    for node in ordered_nodes:
        for nextnode in node.outgoing_nodes:
            if set(ordered_nodes).issuperset(nextnode.outgoing_nodes) and nextnode not in ordered_nodes:
                ordered_nodes.append(nextnode)

    return ordered_nodes

"""
Topological Sort

Input:
    nodes: A list of directed graph nodes

Precondition:
    The input graph is acyclic

Output:
    An OrderedSet containing the elements of nodes in an order that puts each node before all the nodes it has edges to
"""
```

**ZH**

下面的 Python 程序中有一行存在 bug。请找出并修复这个 bug，并给出修正后的程序。

```python
def topological_ordering(nodes):
    ordered_nodes = [node for node in nodes if not node.incoming_nodes]

    for node in ordered_nodes:
        for nextnode in node.outgoing_nodes:
            if set(ordered_nodes).issuperset(nextnode.outgoing_nodes) and nextnode not in ordered_nodes:
                ordered_nodes.append(nextnode)

    return ordered_nodes

"""
Topological Sort

Input:
    nodes: A list of directed graph nodes

Precondition:
    The input graph is acyclic

Output:
    An OrderedSet containing the elements of nodes in an order that puts each node before all the nodes it has edges to
"""
```

---

## D. 代码解释（HumanEval 代码，HumanEvalExplain 任务形式）

### explain_01 · HumanEval (used as in HumanEvalExplain / HumanEvalPack) · HumanEval/29

**EN**

Provide a concise natural language description of the code.

```python
from typing import List


def filter_by_prefix(strings: List[str], prefix: str) -> List[str]:
    return [x for x in strings if x.startswith(prefix)]
```

**ZH**

请用简洁的自然语言描述这段代码。

```python
from typing import List


def filter_by_prefix(strings: List[str], prefix: str) -> List[str]:
    return [x for x in strings if x.startswith(prefix)]
```

---

### explain_02 · HumanEval (used as in HumanEvalExplain / HumanEvalPack) · HumanEval/40

**EN**

Provide a concise natural language description of the code.

```python


def triples_sum_to_zero(l: list):
    for i in range(len(l)):
        for j in range(i + 1, len(l)):
            for k in range(j + 1, len(l)):
                if l[i] + l[j] + l[k] == 0:
                    return True
    return False
```

**ZH**

请用简洁的自然语言描述这段代码。

```python


def triples_sum_to_zero(l: list):
    for i in range(len(l)):
        for j in range(i + 1, len(l)):
            for k in range(j + 1, len(l)):
                if l[i] + l[j] + l[k] == 0:
                    return True
    return False
```

---

### explain_03 · HumanEval (used as in HumanEvalExplain / HumanEvalPack) · HumanEval/46

**EN**

Provide a concise natural language description of the code.

```python


def fib4(n: int):
    results = [0, 0, 2, 0]
    if n < 4:
        return results[n]

    for _ in range(4, n + 1):
        results.append(results[-1] + results[-2] + results[-3] + results[-4])
        results.pop(0)

    return results[-1]
```

**ZH**

请用简洁的自然语言描述这段代码。

```python


def fib4(n: int):
    results = [0, 0, 2, 0]
    if n < 4:
        return results[n]

    for _ in range(4, n + 1):
        results.append(results[-1] + results[-2] + results[-3] + results[-4])
        results.pop(0)

    return results[-1]
```

---

### explain_04 · HumanEval (used as in HumanEvalExplain / HumanEvalPack) · HumanEval/96

**EN**

Provide a concise natural language description of the code.

```python

def count_up_to(n):
    primes = []
    for i in range(2, n):
        is_prime = True
        for j in range(2, i):
            if i % j == 0:
                is_prime = False
                break
        if is_prime:
            primes.append(i)
    return primes
```

**ZH**

请用简洁的自然语言描述这段代码。

```python

def count_up_to(n):
    primes = []
    for i in range(2, n):
        is_prime = True
        for j in range(2, i):
            if i % j == 0:
                is_prime = False
                break
        if is_prime:
            primes.append(i)
    return primes
```

---

### explain_05 · HumanEval (used as in HumanEvalExplain / HumanEvalPack) · HumanEval/98

**EN**

Provide a concise natural language description of the code.

```python

def count_upper(s):
    count = 0
    for i in range(0,len(s),2):
        if s[i] in "AEIOU":
            count += 1
    return count
```

**ZH**

请用简洁的自然语言描述这段代码。

```python

def count_upper(s):
    count = 0
    for i in range(0,len(s),2):
        if s[i] in "AEIOU":
            count += 1
    return count
```

---

### explain_06 · HumanEval (used as in HumanEvalExplain / HumanEvalPack) · HumanEval/121

**EN**

Provide a concise natural language description of the code.

```python

def solution(lst):
    return sum([x for idx, x in enumerate(lst) if idx%2==0 and x%2==1])
```

**ZH**

请用简洁的自然语言描述这段代码。

```python

def solution(lst):
    return sum([x for idx, x in enumerate(lst) if idx%2==0 and x%2==1])
```

---

### explain_07 · HumanEval (used as in HumanEvalExplain / HumanEvalPack) · HumanEval/123

**EN**

Provide a concise natural language description of the code.

```python

def get_odd_collatz(n):
    if n%2==0:
        odd_collatz = [] 
    else:
        odd_collatz = [n]
    while n > 1:
        if n % 2 == 0:
            n = n/2
        else:
            n = n*3 + 1
            
        if n%2 == 1:
            odd_collatz.append(int(n))

    return sorted(odd_collatz)
```

**ZH**

请用简洁的自然语言描述这段代码。

```python

def get_odd_collatz(n):
    if n%2==0:
        odd_collatz = [] 
    else:
        odd_collatz = [n]
    while n > 1:
        if n % 2 == 0:
            n = n/2
        else:
            n = n*3 + 1
            
        if n%2 == 1:
            odd_collatz.append(int(n))

    return sorted(odd_collatz)
```

---

### explain_08 · HumanEval (used as in HumanEvalExplain / HumanEvalPack) · HumanEval/124

**EN**

Provide a concise natural language description of the code.

```python

def valid_date(date):
    try:
        date = date.strip()
        month, day, year = date.split('-')
        month, day, year = int(month), int(day), int(year)
        if month < 1 or month > 12:
            return False
        if month in [1,3,5,7,8,10,12] and day < 1 or day > 31:
            return False
        if month in [4,6,9,11] and day < 1 or day > 30:
            return False
        if month == 2 and day < 1 or day > 29:
            return False
    except:
        return False

    return True
```

**ZH**

请用简洁的自然语言描述这段代码。

```python

def valid_date(date):
    try:
        date = date.strip()
        month, day, year = date.split('-')
        month, day, year = int(month), int(day), int(year)
        if month < 1 or month > 12:
            return False
        if month in [1,3,5,7,8,10,12] and day < 1 or day > 31:
            return False
        if month in [4,6,9,11] and day < 1 or day > 30:
            return False
        if month == 2 and day < 1 or day > 29:
            return False
    except:
        return False

    return True
```

---

### explain_09 · HumanEval (used as in HumanEvalExplain / HumanEvalPack) · HumanEval/142

**EN**

Provide a concise natural language description of the code.

```python



def sum_squares(lst):
    result =[]
    for i in range(len(lst)):
        if i %3 == 0:
            result.append(lst[i]**2)
        elif i % 4 == 0 and i%3 != 0:
            result.append(lst[i]**3)
        else:
            result.append(lst[i])
    return sum(result)
```

**ZH**

请用简洁的自然语言描述这段代码。

```python



def sum_squares(lst):
    result =[]
    for i in range(len(lst)):
        if i %3 == 0:
            result.append(lst[i]**2)
        elif i % 4 == 0 and i%3 != 0:
            result.append(lst[i]**3)
        else:
            result.append(lst[i])
    return sum(result)
```

---

### explain_10 · HumanEval (used as in HumanEvalExplain / HumanEvalPack) · HumanEval/149

**EN**

Provide a concise natural language description of the code.

```python

def sorted_list_sum(lst):
    lst.sort()
    new_lst = []
    for i in lst:
        if len(i)%2 == 0:
            new_lst.append(i)
    return sorted(new_lst, key=len)
```

**ZH**

请用简洁的自然语言描述这段代码。

```python

def sorted_list_sum(lst):
    lst.sort()
    new_lst = []
    for i in lst:
        if len(i)%2 == 0:
            new_lst.append(i)
    return sorted(new_lst, key=len)
```

---

## E. 系统设计（System Design Primer，中文为本实验翻译）

### design_01 · System Design Primer · pastebin

**EN**

# Design Pastebin.com (or Bit.ly)

### Use cases

#### We'll scope the problem to handle only the following use cases

* **User** enters a block of text and gets a randomly generated link
    * Expiration
        * Default setting does not expire
        * Can optionally set a timed expiration
* **User** enters a paste's url and views the contents
* **User** is anonymous
* **Service** tracks analytics of pages
    * Monthly visit stats
* **Service** deletes expired pastes
* **Service** has high availability

#### Out of scope

* **User** registers for an account
    * **User** verifies email
* **User** logs into a registered account
    * **User** edits the document
* **User** can set visibility
* **User** can set the shortlink

### Constraints and assumptions

#### State assumptions

* Traffic is not evenly distributed
* Following a short link should be fast
* Pastes are text only
* Page view analytics do not need to be realtime
* 10 million users
* 10 million paste writes per month
* 100 million paste reads per month
* 10:1 read to write ratio

#### Calculate usage

**Clarify with your interviewer if you should run back-of-the-envelope usage calculations.**

* Size per paste
    * 1 KB content per paste
    * `shortlink` - 7 bytes
    * `expiration_length_in_minutes` - 4 bytes
    * `created_at` - 5 bytes
    * `paste_path` - 255 bytes
    * total = ~1.27 KB
* 12.7 GB of new paste content per month
    * 1.27 KB per paste * 10 million pastes per month
    * ~450 GB of new paste content in 3 years
    * 360 million shortlinks in 3 years
    * Assume most are new pastes instead of updates to existing ones
* 4 paste writes per second on average
* 40 read requests per second on average

Handy conversion guide:

* 2.5 million seconds per month
* 1 request per second = 2.5 million requests per month
* 40 requests per second = 100 million requests per month
* 400 requests per second = 1 billion requests per month


**ZH**

# 设计 Pastebin.com（或 Bit.ly）

### 用例

#### 我们把问题限定在以下用例范围内

* **用户**输入一段文本，得到一个随机生成的链接
    * 过期时间
        * 默认设置为不过期
        * 可以选择设置定时过期
* **用户**输入某条 paste 的 url，查看其内容
* **用户**是匿名的
* **服务**跟踪页面的分析数据
    * 每月访问统计
* **服务**删除已过期的 paste
* **服务**具有高可用性

#### 不在范围内

* **用户**注册账号
    * **用户**验证邮箱
* **用户**登录已注册的账号
    * **用户**编辑文档
* **用户**可以设置可见性
* **用户**可以设置短链接

### 约束与假设

#### 提出假设

* 流量分布不均匀
* 通过短链接跳转应该很快
* paste 只包含文本
* 页面访问分析不需要实时
* 1,000 万用户
* 每月 1,000 万次 paste 写入
* 每月 1 亿次 paste 读取
* 读写比为 10:1

#### 计算用量

**向面试官确认是否需要做粗略的用量估算。**

* 每条 paste 的大小
    * 每条 paste 的内容为 1 KB
    * `shortlink` - 7 字节
    * `expiration_length_in_minutes` - 4 字节
    * `created_at` - 5 字节
    * `paste_path` - 255 字节
    * 合计 = 约 1.27 KB
* 每月新增 12.7 GB 的 paste 内容
    * 每条 paste 1.27 KB * 每月 1,000 万条 paste
    * 3 年新增约 450 GB 的 paste 内容
    * 3 年共 3.6 亿个短链接
    * 假设大多数是新的 paste，而不是对已有 paste 的更新
* 平均每秒 4 次 paste 写入
* 平均每秒 40 次读请求

实用换算参考：

* 每月 250 万秒
* 每秒 1 个请求 = 每月 250 万个请求
* 每秒 40 个请求 = 每月 1 亿个请求
* 每秒 400 个请求 = 每月 10 亿个请求


---

### design_02 · System Design Primer · twitter

**EN**

# Design the Twitter timeline and search

### Use cases

#### We'll scope the problem to handle only the following use cases

* **User** posts a tweet
    * **Service** pushes tweets to followers, sending push notifications and emails
* **User** views the user timeline (activity from the user)
* **User** views the home timeline (activity from people the user is following)
* **User** searches keywords
* **Service** has high availability

#### Out of scope

* **Service** pushes tweets to the Twitter Firehose and other streams
* **Service** strips out tweets based on users' visibility settings
    * Hide @reply if the user is not also following the person being replied to
    * Respect 'hide retweets' setting
* Analytics

### Constraints and assumptions

#### State assumptions

General

* Traffic is not evenly distributed
* Posting a tweet should be fast
    * Fanning out a tweet to all of your followers should be fast, unless you have millions of followers
* 100 million active users
* 500 million tweets per day or 15 billion tweets per month
    * Each tweet averages a fanout of 10 deliveries
    * 5 billion total tweets delivered on fanout per day
    * 150 billion tweets delivered on fanout per month
* 250 billion read requests per month
* 10 billion searches per month

Timeline

* Viewing the timeline should be fast
* Twitter is more read heavy than write heavy
    * Optimize for fast reads of tweets
* Ingesting tweets is write heavy

Search

* Searching should be fast
* Search is read-heavy

#### Calculate usage

**Clarify with your interviewer if you should run back-of-the-envelope usage calculations.**

* Size per tweet:
    * `tweet_id` - 8 bytes
    * `user_id` - 32 bytes
    * `text` - 140 bytes
    * `media` - 10 KB average
    * Total: ~10 KB
* 150 TB of new tweet content per month
    * 10 KB per tweet * 500 million tweets per day * 30 days per month
    * 5.4 PB of new tweet content in 3 years
* 100 thousand read requests per second
    * 250 billion read requests per month * (400 requests per second / 1 billion requests per month)
* 6,000 tweets per second
    * 15 billion tweets per month * (400 requests per second / 1 billion requests per month)
* 60 thousand tweets delivered on fanout per second
    * 150 billion tweets delivered on fanout per month * (400 requests per second / 1 billion requests per month)
* 4,000 search requests per second
    * 10 billion searches per month * (400 requests per second / 1 billion requests per month)

Handy conversion guide:

* 2.5 million seconds per month
* 1 request per second = 2.5 million requests per month
* 40 requests per second = 100 million requests per month
* 400 requests per second = 1 billion requests per month


**ZH**

# 设计 Twitter 的时间线和搜索

### 用例

#### 我们把问题限定在以下用例范围内

* **用户**发布一条推文
    * **服务**把推文推送给关注者，并发送推送通知和电子邮件
* **用户**查看用户时间线（该用户自己的动态）
* **用户**查看主页时间线（该用户所关注的人的动态）
* **用户**搜索关键词
* **服务**具有高可用性

#### 不在范围内

* **服务**把推文推送到 Twitter Firehose 和其他流
* **服务**根据用户的可见性设置过滤推文
    * 如果用户没有同时关注被回复的人，则隐藏 @reply
    * 遵守“隐藏转推”的设置
* 分析统计

### 约束与假设

#### 提出假设

通用

* 流量分布不均匀
* 发布推文应该很快
    * 把一条推文扩散给你的所有关注者应该很快，除非你有数百万关注者
* 1 亿活跃用户
* 每天 5 亿条推文，即每月 150 亿条推文
    * 每条推文平均扩散投递 10 次
    * 每天通过扩散共投递 50 亿条推文
    * 每月通过扩散投递 1,500 亿条推文
* 每月 2,500 亿次读请求
* 每月 100 亿次搜索

时间线

* 查看时间线应该很快
* Twitter 的读负载重于写负载
    * 针对推文的快速读取做优化
* 推文的写入是写密集型的

搜索

* 搜索应该很快
* 搜索是读密集型的

#### 计算用量

**向面试官确认是否需要做粗略的用量估算。**

* 每条推文的大小：
    * `tweet_id` - 8 字节
    * `user_id` - 32 字节
    * `text` - 140 字节
    * `media` - 平均 10 KB
    * 合计：约 10 KB
* 每月新增 150 TB 的推文内容
    * 每条推文 10 KB * 每天 5 亿条推文 * 每月 30 天
    * 3 年新增 5.4 PB 的推文内容
* 每秒 10 万次读请求
    * 每月 2,500 亿次读请求 *（每秒 400 个请求 / 每月 10 亿个请求）
* 每秒 6,000 条推文
    * 每月 150 亿条推文 *（每秒 400 个请求 / 每月 10 亿个请求）
* 每秒通过扩散投递 6 万条推文
    * 每月通过扩散投递 1,500 亿条推文 *（每秒 400 个请求 / 每月 10 亿个请求）
* 每秒 4,000 次搜索请求
    * 每月 100 亿次搜索 *（每秒 400 个请求 / 每月 10 亿个请求）

实用换算参考：

* 每月 250 万秒
* 每秒 1 个请求 = 每月 250 万个请求
* 每秒 40 个请求 = 每月 1 亿个请求
* 每秒 400 个请求 = 每月 10 亿个请求


---

### design_03 · System Design Primer · web_crawler

**EN**

# Design a web crawler

### Use cases

#### We'll scope the problem to handle only the following use cases

* **Service** crawls a list of urls:
    * Generates reverse index of words to pages containing the search terms
    * Generates titles and snippets for pages
        * Title and snippets are static, they do not change based on search query
* **User** inputs a search term and sees a list of relevant pages with titles and snippets  the crawler generated
    * Only sketch high level components and interactions for this use case, no need to go into depth
* **Service** has high availability

#### Out of scope

* Search analytics
* Personalized search results
* Page rank

### Constraints and assumptions

#### State assumptions

* Traffic is not evenly distributed
    * Some searches are very popular, while others are only executed once
* Support only anonymous users
* Generating search results should be fast
* The web crawler should not get stuck in an infinite loop
    * We get stuck in an infinite loop if the graph contains a cycle
* 1 billion links to crawl
    * Pages need to be crawled regularly to ensure freshness
    * Average refresh rate of about once per week, more frequent for popular sites
        * 4 billion links crawled each month
    * Average stored size per web page: 500 KB
        * For simplicity, count changes the same as new pages
* 100 billion searches per month

Exercise the use of more traditional systems - don't use existing systems such as [solr](http://lucene.apache.org/solr/) or [nutch](http://nutch.apache.org/).

#### Calculate usage

**Clarify with your interviewer if you should run back-of-the-envelope usage calculations.**

* 2 PB of stored page content per month
    * 500 KB per page * 4 billion links crawled per month
    * 72 PB of stored page content in 3 years
* 1,600 write requests per second
* 40,000 search requests per second

Handy conversion guide:

* 2.5 million seconds per month
* 1 request per second = 2.5 million requests per month
* 40 requests per second = 100 million requests per month
* 400 requests per second = 1 billion requests per month


**ZH**

# 设计一个网络爬虫

### 用例

#### 我们把问题限定在以下用例范围内

* **服务**爬取一个 url 列表：
    * 生成从单词到包含该搜索词的页面的倒排索引
    * 为页面生成标题和摘要
        * 标题和摘要是静态的，不随搜索查询变化
* **用户**输入一个搜索词，看到一个相关页面的列表，其中带有爬虫生成的标题和摘要
    * 对这个用例只需勾勒高层组件和交互，不需要深入
* **服务**具有高可用性

#### 不在范围内

* 搜索分析
* 个性化搜索结果
* 页面排名

### 约束与假设

#### 提出假设

* 流量分布不均匀
    * 有些搜索非常热门，而另一些只执行一次
* 只支持匿名用户
* 生成搜索结果应该很快
* 网络爬虫不应该陷入无限循环
    * 如果图中包含环，我们就会陷入无限循环
* 需要爬取 10 亿个链接
    * 页面需要定期爬取以保证新鲜度
    * 平均刷新频率约为每周一次，热门网站更频繁
        * 每月爬取 40 亿个链接
    * 每个网页的平均存储大小：500 KB
        * 为简单起见，把变更当作新页面计算
* 每月 1,000 亿次搜索

练习使用更传统的系统——不要使用现成的系统，例如 [solr](http://lucene.apache.org/solr/) 或 [nutch](http://nutch.apache.org/)。

#### 计算用量

**向面试官确认是否需要做粗略的用量估算。**

* 每月存储 2 PB 的页面内容
    * 每个页面 500 KB * 每月爬取 40 亿个链接
    * 3 年存储 72 PB 的页面内容
* 每秒 1,600 次写请求
* 每秒 40,000 次搜索请求

实用换算参考：

* 每月 250 万秒
* 每秒 1 个请求 = 每月 250 万个请求
* 每秒 40 个请求 = 每月 1 亿个请求
* 每秒 400 个请求 = 每月 10 亿个请求


---

### design_04 · System Design Primer · mint

**EN**

# Design Mint.com

### Use cases

#### We'll scope the problem to handle only the following use cases

* **User** connects to a financial account
* **Service** extracts transactions from the account
    * Updates daily
    * Categorizes transactions
        * Allows manual category override by the user
        * No automatic re-categorization
    * Analyzes monthly spending, by category
* **Service** recommends a budget
    * Allows users to manually set a budget
    * Sends notifications when approaching or exceeding budget
* **Service** has high availability

#### Out of scope

* **Service** performs additional logging and analytics

### Constraints and assumptions

#### State assumptions

* Traffic is not evenly distributed
* Automatic daily update of accounts applies only to users active in the past 30 days
* Adding or removing financial accounts is relatively rare
* Budget notifications don't need to be instant
* 10 million users
    * 10 budget categories per user = 100 million budget items
    * Example categories:
        * Housing = $1,000
        * Food = $200
        * Gas = $100
    * Sellers are used to determine transaction category
        * 50,000 sellers
* 30 million financial accounts
* 5 billion transactions per month
* 500 million read requests per month
* 10:1 write to read ratio
    * Write-heavy, users make transactions daily, but few visit the site daily

#### Calculate usage

**Clarify with your interviewer if you should run back-of-the-envelope usage calculations.**

* Size per transaction:
    * `user_id` - 8 bytes
    * `created_at` - 5 bytes
    * `seller` - 32 bytes
    * `amount` - 5 bytes
    * Total: ~50 bytes
* 250 GB of new transaction content per month
    * 50 bytes per transaction * 5 billion transactions per month
    * 9 TB of new transaction content in 3 years
    * Assume most are new transactions instead of updates to existing ones
* 2,000 transactions per second on average
* 200 read requests per second on average

Handy conversion guide:

* 2.5 million seconds per month
* 1 request per second = 2.5 million requests per month
* 40 requests per second = 100 million requests per month
* 400 requests per second = 1 billion requests per month


**ZH**

# 设计 Mint.com

### 用例

#### 我们把问题限定在以下用例范围内

* **用户**关联一个金融账户
* **服务**从该账户提取交易记录
    * 每天更新
    * 对交易分类
        * 允许用户手动覆盖分类
        * 不自动重新分类
    * 按类别分析每月支出
* **服务**推荐预算
    * 允许用户手动设置预算
    * 在接近或超出预算时发送通知
* **服务**具有高可用性

#### 不在范围内

* **服务**执行额外的日志记录和分析

### 约束与假设

#### 提出假设

* 流量分布不均匀
* 账户的每日自动更新只适用于过去 30 天内活跃的用户
* 添加或移除金融账户的情况相对较少
* 预算通知不需要即时送达
* 1,000 万用户
    * 每个用户 10 个预算类别 = 1 亿个预算项
    * 类别示例：
        * 住房 = $1,000
        * 食品 = $200
        * 汽油 = $100
    * 用商家来确定交易类别
        * 50,000 个商家
* 3,000 万个金融账户
* 每月 50 亿笔交易
* 每月 5 亿次读请求
* 写读比为 10:1
    * 写密集型，用户每天都有交易，但很少有人每天访问网站

#### 计算用量

**向面试官确认是否需要做粗略的用量估算。**

* 每笔交易的大小：
    * `user_id` - 8 字节
    * `created_at` - 5 字节
    * `seller` - 32 字节
    * `amount` - 5 字节
    * 合计：约 50 字节
* 每月新增 250 GB 的交易内容
    * 每笔交易 50 字节 * 每月 50 亿笔交易
    * 3 年新增 9 TB 的交易内容
    * 假设大多数是新的交易，而不是对已有交易的更新
* 平均每秒 2,000 笔交易
* 平均每秒 200 次读请求

实用换算参考：

* 每月 250 万秒
* 每秒 1 个请求 = 每月 250 万个请求
* 每秒 40 个请求 = 每月 1 亿个请求
* 每秒 400 个请求 = 每月 10 亿个请求


---

### design_05 · System Design Primer · social_graph

**EN**

# Design the data structures for a social network

### Use cases

#### We'll scope the problem to handle only the following use cases

* **User** searches for someone and sees the shortest path to the searched person
* **Service** has high availability

### Constraints and assumptions

#### State assumptions

* Traffic is not evenly distributed
    * Some searches are more popular than others, while others are only executed once
* Graph data won't fit on a single machine
* Graph edges are unweighted
* 100 million users
* 50 friends per user average
* 1 billion friend searches per month

Exercise the use of more traditional systems - don't use graph-specific solutions such as [GraphQL](http://graphql.org/) or a graph database like [Neo4j](https://neo4j.com/)

#### Calculate usage

**Clarify with your interviewer if you should run back-of-the-envelope usage calculations.**

* 5 billion friend relationships
    * 100 million users * 50 friends per user average
* 400 search requests per second

Handy conversion guide:

* 2.5 million seconds per month
* 1 request per second = 2.5 million requests per month
* 40 requests per second = 100 million requests per month
* 400 requests per second = 1 billion requests per month


**ZH**

# 设计社交网络的数据结构

### 用例

#### 我们把问题限定在以下用例范围内

* **用户**搜索某个人，并看到通往被搜索者的最短路径
* **服务**具有高可用性

### 约束与假设

#### 提出假设

* 流量分布不均匀
    * 有些搜索比其他搜索更热门，而另一些只执行一次
* 图数据无法放在单台机器上
* 图的边没有权重
* 1 亿用户
* 每个用户平均 50 个好友
* 每月 10 亿次好友搜索

练习使用更传统的系统——不要使用图专用的方案，例如 [GraphQL](http://graphql.org/) 或 [Neo4j](https://neo4j.com/) 这样的图数据库

#### 计算用量

**向面试官确认是否需要做粗略的用量估算。**

* 50 亿个好友关系
    * 1 亿用户 * 每个用户平均 50 个好友
* 每秒 400 次搜索请求

实用换算参考：

* 每月 250 万秒
* 每秒 1 个请求 = 每月 250 万个请求
* 每秒 40 个请求 = 每月 1 亿个请求
* 每秒 400 个请求 = 每月 10 亿个请求


---

### design_06 · System Design Primer · query_cache

**EN**

# Design a key-value cache to save the results of the most recent web server queries

### Use cases

#### We'll scope the problem to handle only the following use cases

* **User** sends a search request resulting in a cache hit
* **User** sends a search request resulting in a cache miss
* **Service** has high availability

### Constraints and assumptions

#### State assumptions

* Traffic is not evenly distributed
    * Popular queries should almost always be in the cache
    * Need to determine how to expire/refresh
* Serving from cache requires fast lookups
* Low latency between machines
* Limited memory in cache
    * Need to determine what to keep/remove
    * Need to cache millions of queries
* 10 million users
* 10 billion queries per month

#### Calculate usage

**Clarify with your interviewer if you should run back-of-the-envelope usage calculations.**

* Cache stores ordered list of key: query, value: results
    * `query` - 50 bytes
    * `title` - 20 bytes
    * `snippet` - 200 bytes
    * Total: 270 bytes
* 2.7 TB of cache data per month if all 10 billion queries are unique and all are stored
    * 270 bytes per search * 10 billion searches per month
    * Assumptions state limited memory, need to determine how to expire contents
* 4,000 requests per second

Handy conversion guide:

* 2.5 million seconds per month
* 1 request per second = 2.5 million requests per month
* 40 requests per second = 100 million requests per month
* 400 requests per second = 1 billion requests per month


**ZH**

# 设计一个键值缓存，用来保存最近的 Web 服务器查询结果

### 用例

#### 我们把问题限定在以下用例范围内

* **用户**发送一个搜索请求，结果缓存命中
* **用户**发送一个搜索请求，结果缓存未命中
* **服务**具有高可用性

### 约束与假设

#### 提出假设

* 流量分布不均匀
    * 热门查询应该几乎总是在缓存中
    * 需要确定如何过期和刷新
* 从缓存提供服务需要快速查找
* 机器之间的延迟低
* 缓存的内存有限
    * 需要确定保留什么、移除什么
    * 需要缓存数百万条查询
* 1,000 万用户
* 每月 100 亿次查询

#### 计算用量

**向面试官确认是否需要做粗略的用量估算。**

* 缓存存储一个有序列表，键：查询，值：结果
    * `query` - 50 字节
    * `title` - 20 字节
    * `snippet` - 200 字节
    * 合计：270 字节
* 如果 100 亿次查询全部互不相同并且全部存储，每月有 2.7 TB 的缓存数据
    * 每次搜索 270 字节 * 每月 100 亿次搜索
    * 假设中说明内存有限，需要确定如何让内容过期
* 每秒 4,000 个请求

实用换算参考：

* 每月 250 万秒
* 每秒 1 个请求 = 每月 250 万个请求
* 每秒 40 个请求 = 每月 1 亿个请求
* 每秒 400 个请求 = 每月 10 亿个请求


---

### design_07 · System Design Primer · sales_rank

**EN**

# Design Amazon's sales rank by category feature

### Use cases

#### We'll scope the problem to handle only the following use case

* **Service** calculates the past week's most popular products by category
* **User** views the past week's most popular products by category
* **Service** has high availability

#### Out of scope

* The general e-commerce site
    * Design components only for calculating sales rank

### Constraints and assumptions

#### State assumptions

* Traffic is not evenly distributed
* Items can be in multiple categories
* Items cannot change categories
* There are no subcategories ie `foo/bar/baz`
* Results must be updated hourly
    * More popular products might need to be updated more frequently
* 10 million products
* 1000 categories
* 1 billion transactions per month
* 100 billion read requests per month
* 100:1 read to write ratio

#### Calculate usage

**Clarify with your interviewer if you should run back-of-the-envelope usage calculations.**

* Size per transaction:
    * `created_at` - 5 bytes
    * `product_id` - 8 bytes
    * `category_id` - 4 bytes
    * `seller_id` - 8 bytes
    * `buyer_id` - 8 bytes
    * `quantity` - 4 bytes
    * `total_price` - 5 bytes
    * Total: ~40 bytes
* 40 GB of new transaction content per month
    * 40 bytes per transaction * 1 billion transactions per month
    * 1.44 TB of new transaction content in 3 years
    * Assume most are new transactions instead of updates to existing ones
* 400 transactions per second on average
* 40,000 read requests per second on average

Handy conversion guide:

* 2.5 million seconds per month
* 1 request per second = 2.5 million requests per month
* 40 requests per second = 100 million requests per month
* 400 requests per second = 1 billion requests per month


**ZH**

# 设计 Amazon 的分类销售排行功能

### 用例

#### 我们把问题限定在以下用例范围内

* **服务**按类别计算过去一周最热门的商品
* **用户**按类别查看过去一周最热门的商品
* **服务**具有高可用性

#### 不在范围内

* 通用的电商网站
    * 只设计用于计算销售排行的组件

### 约束与假设

#### 提出假设

* 流量分布不均匀
* 商品可以属于多个类别
* 商品不能更改类别
* 没有子类别，即没有 `foo/bar/baz` 这样的形式
* 结果必须每小时更新
    * 更热门的商品可能需要更频繁地更新
* 1,000 万件商品
* 1000 个类别
* 每月 10 亿笔交易
* 每月 1,000 亿次读请求
* 读写比为 100:1

#### 计算用量

**向面试官确认是否需要做粗略的用量估算。**

* 每笔交易的大小：
    * `created_at` - 5 字节
    * `product_id` - 8 字节
    * `category_id` - 4 字节
    * `seller_id` - 8 字节
    * `buyer_id` - 8 字节
    * `quantity` - 4 字节
    * `total_price` - 5 字节
    * 合计：约 40 字节
* 每月新增 40 GB 的交易内容
    * 每笔交易 40 字节 * 每月 10 亿笔交易
    * 3 年新增 1.44 TB 的交易内容
    * 假设大多数是新的交易，而不是对已有交易的更新
* 平均每秒 400 笔交易
* 平均每秒 40,000 次读请求

实用换算参考：

* 每月 250 万秒
* 每秒 1 个请求 = 每月 250 万个请求
* 每秒 40 个请求 = 每月 1 亿个请求
* 每秒 400 个请求 = 每月 10 亿个请求


---

### design_08 · System Design Primer · scaling_aws

**EN**

# Design a system that scales to millions of users on AWS

### Use cases

Solving this problem takes an iterative approach of: 1) **Benchmark/Load Test**, 2) **Profile** for bottlenecks 3) address bottlenecks while evaluating alternatives and trade-offs, and 4) repeat, which is good pattern for evolving basic designs to scalable designs.

Unless you have a background in AWS or are applying for a position that requires AWS knowledge, AWS-specific details are not a requirement.  However, **much of the principles discussed in this exercise can apply more generally outside of the AWS ecosystem.**

#### We'll scope the problem to handle only the following use cases

* **User** makes a read or write request
    * **Service** does processing, stores user data, then returns the results
* **Service** needs to evolve from serving a small amount of users to millions of users
    * Discuss general scaling patterns as we evolve an architecture to handle a large number of users and requests
* **Service** has high availability

### Constraints and assumptions

#### State assumptions

* Traffic is not evenly distributed
* Need for relational data
* Scale from 1 user to tens of millions of users
    * Denote increase of users as:
        * Users+
        * Users++
        * Users+++
        * ...
    * 10 million users
    * 1 billion writes per month
    * 100 billion reads per month
    * 100:1 read to write ratio
    * 1 KB content per write

#### Calculate usage

**Clarify with your interviewer if you should run back-of-the-envelope usage calculations.**

* 1 TB of new content per month
    * 1 KB per write * 1 billion writes per month
    * 36 TB of new content in 3 years
    * Assume most writes are from new content instead of updates to existing ones
* 400 writes per second on average
* 40,000 reads per second on average

Handy conversion guide:

* 2.5 million seconds per month
* 1 request per second = 2.5 million requests per month
* 40 requests per second = 100 million requests per month
* 400 requests per second = 1 billion requests per month


**ZH**

# 设计一个在 AWS 上可扩展到数百万用户的系统

### 用例

解决这个问题需要采用迭代的方法：1) **基准测试/负载测试**，2) **分析**瓶颈所在，3) 在评估备选方案和权衡取舍的同时解决瓶颈，4) 重复以上步骤。这是把基础设计演进为可扩展设计的一种好模式。

除非你有 AWS 背景，或者申请的职位要求 AWS 知识，否则不要求掌握 AWS 特有的细节。不过，**本练习中讨论的许多原则可以更普遍地应用于 AWS 生态之外。**

#### 我们把问题限定在以下用例范围内

* **用户**发起一个读请求或写请求
    * **服务**进行处理，存储用户数据，然后返回结果
* **服务**需要从服务少量用户演进到服务数百万用户
    * 在我们把架构演进到能处理大量用户和请求的过程中，讨论通用的扩展模式
* **服务**具有高可用性

### 约束与假设

#### 提出假设

* 流量分布不均匀
* 需要关系型数据
* 从 1 个用户扩展到数千万用户
    * 用以下记号表示用户的增长：
        * Users+
        * Users++
        * Users+++
        * ...
    * 1,000 万用户
    * 每月 10 亿次写入
    * 每月 1,000 亿次读取
    * 读写比为 100:1
    * 每次写入 1 KB 的内容

#### 计算用量

**向面试官确认是否需要做粗略的用量估算。**

* 每月新增 1 TB 的内容
    * 每次写入 1 KB * 每月 10 亿次写入
    * 3 年新增 36 TB 的内容
    * 假设大多数写入来自新内容，而不是对已有内容的更新
* 平均每秒 400 次写入
* 平均每秒 40,000 次读取

实用换算参考：

* 每月 250 万秒
* 每秒 1 个请求 = 每月 250 万个请求
* 每秒 40 个请求 = 每月 1 亿个请求
* 每秒 400 个请求 = 每月 10 亿个请求


---
