def greedy_coins(amount, coins):
    # Urutkan koin dari besar ke kecil
    coins.sort(reverse=True)
    result = {}
    total_coin = 0

    for coin in coins:
        if amount >= coin:
            count = amount // coin
            result[coin] = count
            amount -= coin * count
            total_coin += count

    return result, total_coin


# Input dari user
amount = int(input("Masukkan jumlah uang: "))
coins = list(map(int, input("Masukkan daftar koin (pisahkan dengan spasi): ").split()))

result, total = greedy_coins(amount, coins)

print("\nKombinasi koin yang digunakan:")
for coin in result:
    print(f"Koin {coin} = {result[coin]} buah")

print("Total jumlah koin:", total)