import time

print("Use this to crash your device!")

word = input("Desired words: ")

while True:
	amount = int(input("\nHow many time [Multiplier]: "))
	result = " ".join(word) * amount
	print("IF IT DOES NOT CRASH YOU. ADJUST AMOUNT")
	print("SPAM STARTING IN 4 SEONDS")
	time.sleep(4); print(result)

