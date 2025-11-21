def count_set_bits(num):
    """Count the number of set bits (1s) in binary representation of num"""
    count = 0
    while num:
        count += num & 1
        num >>= 1
    return count

def count_numbers_with_k_set_bits(n, k):
    """Count numbers less than n having exactly k set bits"""
    count = 0
    for i in range(n):
        if count_set_bits(i) == k:
            count += 1
    return count

def solve():
    """Main function to solve the problem"""
    n, k = map(int, input().split())
    result = count_numbers_with_k_set_bits(n, k)
    print(result)

if __name__ == "__main__":
    solve()