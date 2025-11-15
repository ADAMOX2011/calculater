#!/usr/bin/env python3
# -*- coding: utf-8 -*-

def prompt(lang, ar_text, en_text):
    return ar_text if lang == "1" else en_text

def get_language():
    while True:
        choice = input("اختر اللغة / Choose language — العربية[1] or English[2]: ").strip()
        if choice in ("1", "2"):
            return choice
        print("مدخل غير صالح — الرجاء اختيار 1 أو 2.\nInvalid input — choose 1 or 2.")

def get_int_in_range(prompt_text, min_v, max_v):
    while True:
        val = input(prompt_text).strip()
        try:
            n = int(val)
        except ValueError:
            print("المرجو إدخال عدد صحيح. / Please enter an integer.")
            continue
        if min_v <= n <= max_v:
            return n
        print(f"العدد يجب أن يكون بين {min_v} و {max_v}. / Number must be between {min_v} and {max_v}.")

def get_number(prompt_text):
    while True:
        val = input(prompt_text).strip()
        try:
            # نسمحو بالأرقام العشرية كذلك
            return float(val)
        except ValueError:
            print("المرجو إدخال رقم صالح. / Please enter a valid number.")

def get_numbers(lang, count):
    nums = []
    for i in range(count):
        p = prompt(
            lang,
            f"أدخل الرقم {i+1}: ",
            f"Enter number {i+1}: "
        )
        nums.append(get_number(p))
    return nums

def choose_operation(lang):
    p = prompt(
        lang,
        "أدخل نوع العملية (الجمع(1)، الضرب(2)، الطرح(3)، القسمة(4)): ",
        "Enter the operation (Addition(1), Multiplication(2), Subtraction(3), Division(4)): "
    )
    return get_int_in_range(p, 1, 4)

def calculate(nums, op):
    if op == 1:          # addition
        return sum(nums)
    if op == 2:          # multiplication
        result = 1
        for n in nums:
            result *= n
        return result
    if op == 3:          # subtraction (left to right)
        result = nums[0]
        for n in nums[1:]:
            result -= n
        return result
    if op == 4:          # division (left to right)
        result = nums[0]
        for n in nums[1:]:
            if n == 0:
                # نرد خطأ خاص بالقسمة على صفر
                raise ZeroDivisionError("division by zero")
            result /= n
        return result

def main():
    lang = get_language()

    welcome = prompt(lang,
                     "----- آلة حاسبة متعددة الأرقام -----",
                     "----- Multi-number calculator -----")
    print(welcome)

    while True:
        num_prompt = prompt(
            lang,
            "كم عدد الأرقام الموجودة في معاملتك؟ (بين 2 و 5): ",
            "How many numbers are in your transaction? (between 2 and 5): "
        )
        num_transaction = get_int_in_range(num_prompt, 2, 5)

        numbers = get_numbers(lang, num_transaction)
        operation = choose_operation(lang)

        try:
            result = calculate(numbers, operation)
        except ZeroDivisionError:
            print(prompt(lang,
                         "خطأ: محاولة قسمة على صفر! العملية مرفوضة.",
                         "Error: division by zero attempted! Operation aborted."))
        else:
            msg = prompt(lang, "النتيجة هي: ", "The result is: ")
            # إذا كان الناتج عدد صحيح فعلاً، نعرضو كـ int بلا فاصلة
            if isinstance(result, float) and result.is_integer():
                result = int(result)
            print(msg, result)

        again = input(prompt(lang,
                             "بغيت تدير عملية أخرى؟ (y/n): ",
                             "Do another calculation? (y/n): ")).strip().lower()
        if again not in ("y", "نعم", "yes", "yep", "o"):
            goodbye = prompt(lang, "بالتوفيق! 👋", "Goodbye! 👋")
            print(goodbye)
            break

if __name__ == "__main__":
    main()
