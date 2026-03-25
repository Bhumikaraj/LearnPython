""" sum = 0
for j in range(1,11):
    sum += j
print(sum)
 """


if __name__ == '__main__':
    records =[]
    s = set()
    n=int(input())
    for i in range(n):
        name = input()
        score = float(input())
        
        records.append([name,score])
        s.add(score)
        
        
    second_lowest = sorted(s)[1]
    second_lowest_name = []
    
    for name,score in records:
        if score == second_lowest:
            second_lowest_name.append(name)
            
        
    for name in sorted(second_lowest_name):
        print(name)
        