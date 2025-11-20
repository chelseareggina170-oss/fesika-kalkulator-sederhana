import random
import operator
import time

# Daftar operasi yang tersedia
ops = {
    "+": operator.add,
    "-": operator.sub,
    "*": operator.mul,
    "/": operator.floordiv  # pembagian bilangan bulat
}

print("=== GAME KALKULATOR ===")
print("Jawab sebanyak mungkin dalam 30 detik!")
print("--------------------------------------")

score = 0
start_time = time.time()

while True:
    # Cek waktu
    if time.time() - start_time > 30:
        break

    # generate soal
    op_symbol = random.choice(list(ops.keys()))
    a = random.randint(1, 20)
    b = random.randint(1, 20)

    # Hindari pembagian nol
    if op_symbol == "/" and b == 0:
        b = 1

    correct_answer = ops[op_symbol](a, b)

    try:
        user_answer = int(input(f"{a} {op_symbol} {b} = "))
        if user_answer == correct_answer:
            print("Benar!\n")
            score += 1
        else:
            print(f"Salah! Jawaban benar adalah {correct_answer}\n")
    except:
        print("Input tidak valid!\n")

print("Waktu habis!")
print(f"Skor Anda: {score}")