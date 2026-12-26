def funNcR(n, r):
    res = 1
    for i in range(r):
        res = res * (n - i)
        res = res // (i + 1)  # Use // for integer division in Python
    return res

def generate_pascal_brute(N):
    triangle = []
    
    # Loop through each row (1-based)
    for row in range(1, N + 1):
        temp_row = []
        # Loop through each column in that row (1-based)
        for col in range(1, row + 1):
            temp_row.append(funNcR(row - 1, col - 1))
        triangle.append(temp_row)
        
    return triangle

# Example for N = 5
print(generate_pascal_brute(10))


