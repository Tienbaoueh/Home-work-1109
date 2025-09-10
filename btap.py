# 1.Write a Python function to find the maximum of three numbers.
def find_max(a, b, c):
  return max(a, b, c)
num1 = 15
num2 = 27
num3 = 12
print(f"Số lớn nhất trong {num1}, {num2}, và {num3} là: {find_max(num1, num2, num3)}")
def find_max_basic(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c
print(f"Dùng cách cơ bản: {find_max_basic(15, 27, 12)}")
# 2.Write a Python function to sum all the numbers in a list.
def sum_list_numbers(numbers):
  return sum(numbers)
my_list = [8, 2, 3, 0, 7]
print(f"Tổng của các số trong danh sách {my_list} là: {sum_list_numbers(my_list)}")
# 3.Write a Python program to reverse a string.
def reverse_string(s):
  return s[::-1]
original_string = "hello world"
print(f'Chuỗi "{original_string}" sau khi đảo ngược là: "{reverse_string(original_string)}"')
# 4.Write a Python function to calculate the factorial of a number (a non-negative integer). The function accepts the number as an argument.
def factorial(n):
  if n == 0:
    return 1
  elif n < 0:
    return
  else:
    result = 1
    for i in range(1, n + 1):
      result = result * i
    return result
number = 5
print(f"Giai thừa của {number} là: {factorial(number)}")
# 5.Write a Python function that takes a number as a parameter and checks whether the number is prime or not.
def is_prime(num):
  if num <= 1:
    return False
  for i in range(2, int(num**0.5) + 1):
    if num % i == 0:
      return False
  return True
print(f"Số 11 có phải số nguyên tố không? {is_prime(11)}")
print(f"Số 10 có phải số nguyên tố không? {is_prime(10)}")
# 6.Write a Python function to print
# 1.all prime numbers that less than a number (enter prompt keyboard).
# Hỏi người dùng nhập số giới hạn
gioi_han = int(input("Tìm số nguyên tố nhỏ hơn số: "))
print(f"Các số nguyên tố nhỏ hơn {gioi_han} là:")
for so_can_kiem_tra in range(2, gioi_han):
    la_so_nguyen_to = True
    for so_chia in range(2, so_can_kiem_tra):
        if so_can_kiem_tra % so_chia == 0:

            la_so_nguyen_to = False
            break
    if la_so_nguyen_to:
        print(so_can_kiem_tra, end=" ")
# 2.the first N prime numbers
so_luong_can_tim = int(input("Bạn muốn tìm bao nhiêu số nguyên tố đầu tiên: "))
danh_sach_ket_qua = []
so_hien_tai = 2
while len(danh_sach_ket_qua) < so_luong_can_tim:
    la_so_nguyen_to = True
    for so_chia in range(2, so_hien_tai):
        if so_hien_tai % so_chia == 0:
            la_so_nguyen_to = False
            break
    if la_so_nguyen_to:
        danh_sach_ket_qua.append(so_hien_tai)
    so_hien_tai = so_hien_tai + 1
print(f"{so_luong_can_tim} số nguyên tố đầu tiên là:")
print(danh_sach_ket_qua)
# 7.Write a Python function to check whether a number is "Perfect" or not. Then print all perfect number that less than 1000.
def is_perfect(num):
    if num <= 0:
        return False
    sum_of_divisors = 0
    for i in range(1, num):
        if num % i == 0:
            sum_of_divisors += i
    return sum_of_divisors == num
print(f"Số 6 có phải số hoàn hảo không? {is_perfect(6)}")
print(f"Số 28 có phải số hoàn hảo không? {is_perfect(28)}")
print(f"Số 12 có phải số hoàn hảo không? {is_perfect(12)}")
print("\nTìm tất cả các số hoàn hảo nhỏ hơn 1000:")
for i in range(1, 1000):
    if is_perfect(i):
        print(i, end=" ")
# 8.Write a Python function to check whether a string is a pangram or not.
# (Note : Pangrams are words or sentences containing every letter of the alphabet at least once. For example : "The quick brown fox jumps over the lazy dog"
import string
def is_pangram(sentence):
    alphabet = set(string.ascii_lowercase)
    sentence_letters = set(sentence.lower())
    return alphabet.issubset(sentence_letters)
pangram_sentence = "The quick brown fox jumps over the lazy dog"
not_pangram_sentence = "Hello world"
print(f'"{pangram_sentence}" có phải pangram không? {is_pangram(pangram_sentence)}')
print(f'"{not_pangram_sentence}" có phải pangram không? {is_pangram(not_pangram_sentence)}')

