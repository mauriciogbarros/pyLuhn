def verify_card_number(digits):
	if not isinstance(digits, str):
		return "INVALID!"

	digits = digits.replace("-", "")
	digits = digits.replace(" ", "")
	card_number = []
	for i in range(len(digits)):
		if digits[i] in ("0", "1", "2", "3", "4", "5", "6", "7", "8", "9"):
			card_number.append(int(digits[i]))
		else:
			return "INVALID!"

	for i in range(len(card_number) - 2, -1, -2):
		card_number[i] *= 2
		if card_number[i] >= 10:
			card_number[i] = 1 + (card_number[i] - 10)

	if sum(card_number) % 10 == 0:
		return "VALID!"
	else:
		return "INVALID!"

print(verify_card_number("453914889"))
print(verify_card_number("4111-1111-1111-1111"))
print(verify_card_number("1234 5678 9012 3456"))