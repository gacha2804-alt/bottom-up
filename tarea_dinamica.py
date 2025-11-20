
def formasEscaleraTab(n):
    if n == 0:
        return [[]]  

    dp = [[] for _ in range(n + 1)]

    # Casos base
    dp[0] = [[]]             
    if n >= 1:
        dp[1] = [[1]]         
    if n >= 2:
        dp[2] = [[1,1], [2]]  

    for i in range(3, n + 1):
        
        for camino in dp[i - 1]:
            dp[i].append(camino + [1])

       
        for camino in dp[i - 2]:
            dp[i].append(camino + [2])

       
        for camino in dp[i - 3]:
            dp[i].append(camino + [3])

    return dp[n]

N = int(input("Ingresa el número de escalones: "))

formas = formasEscaleraTab(N)

print(f"\n Todas las formas de llegar al escalón {N}:")
for f in formas:
    print(f)

print(f"\n Total de formas: {len(formas)}")
