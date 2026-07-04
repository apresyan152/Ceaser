# alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

# def ceaser(start_text, shift_amount, chiper_direction):
#   end_text = ""
#   if chiper_direction == "decode":
#     shift_amount *= -1
#   for i in start_text:
#     if i in alphabet:
#       pasition = alphabet.index(i)
#       new_pasition = pasition + shift_amount
#       end_text += alphabet[new_pasition]
#     else:
#       end_text += i
#   print(f"Here's the {chiper_direction} result: {end_text}")


# of = False
# while not of:
#   direction = input()
#   text = input()
#   shift = int(input())

#   shift = shift % 26

#   ceaser(start_text = text, shift_amount = shift, chiper_direction = direction)

#   result = input("ayo or voch: ")
#   if result == "voch":
#     of = True
#     print("Goodbye")