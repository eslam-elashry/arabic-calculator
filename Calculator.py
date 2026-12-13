def sum_num(*nums):
    return sum(nums)


def sub_num(first=0, *nums):
    return first - sum(nums)


def multiply(*nums):
    if not nums:
        return 0
    result = 1
    for n in nums:
        result *= n
    return result


def div_nums(first, *nums):
    result = first
    for n in nums:
        if n == 0:
            return None
        result /= n
    return result


while True:
    op = input("اختار العملية (+ - * /) أو اكتب exit للخروج: ").strip().lower()

    if op == "exit":
        print("مع السلامة")
        break

    if op not in ["+", "-", "*", "/"]:
        print("عملية غير معروفة")
        continue

    text = input("ادخل الأرقام (مفصولة بمسافة): ")
    if text.strip().lower() == "exit":
        print("مع السلامة")
        break

    try:
        nums = [float(n) for n in text.split()]
    except ValueError:
        print("لازم تدخل أرقام صحيحة")
        continue

    if not nums:
        print("مدخلتش أرقام")
        continue

    if op == "+":
        result = sum_num(*nums)
    elif op == "-":
        result = sub_num(*nums)
    elif op == "*":
        result = multiply(*nums)
    else:
        result = div_nums(*nums)

    if result is None:
        print("مينفعش نقسم على صفر")
        continue

    print("الناتج:", round(result, 10))
