matrix1=[[1,6,3],
        [4,9,6],
        [7,5,2]]

matrix2=[[1,2,3],
        [3,4,5],
        [6,7,8]]

result=[[0,0,0],
        [0,0,0],
        [0,0,0]]

for r in range(3):
    for c in range(3):
        result[r][c]=matrix1[r][c]+matrix2[r][c]
for i in result:
    print(i) 




    

