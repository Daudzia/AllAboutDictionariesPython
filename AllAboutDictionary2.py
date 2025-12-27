Dict = {'Name':'Daud', 'Age':14, 'Coding':2, 'Is':2, 'Fun':2}
k=2
res=0
for key in Dict:
    if Dict[key] == k:
        res = res+1
print("Frequency of K is : "+ str(res))