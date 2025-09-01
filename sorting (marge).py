try:
    left=[]
    batas=int(input('Apakah anda bersedia untuk membuat list manual? jika bersedia\nMasukan panjang array : '))
    for i in range(batas):
        left.append(int(input(f'Masukan angka di index ke {i} ')))
except ValueError:
    left=[12,7,3,0,-1,-2,12,-32,4,-9,2,23,-143,0,23,43,-12]
    pass
e=1
index=[]
memory=[]
batas=[]
code='green'
# menghitung batas
tes=list(left)
while len(tes)>=2:
    if len(tes)%2==0:
        mid=len(tes)//2
    else:
        mid=len(tes)//2+1
    tes=tes[mid:]
    batas.append(1)
batas.pop(-1)

while len(left)>=2:
    if len(left)%2==0:
        mid=len(left)//2
    else:
        mid=len(left)//2+1
    right=left[mid:]
    left=left[:mid]
    temp=[left,right]
    for j in range(len(index)):
        temp2=array
        i=-1
        for i in range(len(index)-(j+1)):
            temp2=temp2[index[i]]
        temp2[index[i+1]]=temp
        temp=temp2
    if len(index)==0:
        array=[left,right]
        temp=array
    else:
        array=temp2

# output array ketika split
    print(array)
    print()
    
    
    idx=0
    count=1
    tempsave=temp
    kondisi=0
    if code=='reder':
        break
    while type(left)==int or len(left)<2:
        kondisi=1
        indexcopy=list(index)
        while indexcopy in memory:
            indexcopy=list(index)
            for i in range(count):
                indexcopy.pop(-1)
            indexcopy.append(1)
            temp=tempsave
            for i in (indexcopy):
                temp=temp[i]
            left=temp
            idx=1
            count+=1
            if indexcopy==batas:
                code='red'
                break
        if code=='red':
            break
    if code=='red':
        code='reder'
    index.append(idx)
    if kondisi==1:
        index=indexcopy
    memoryidx=list(index)
    memory.append(memoryidx)

count=0
for i in (array):
    count+=1
    if len(i)>2:
        left=i
        break

for j in memory:
    for i in range (1,len(memory)):
        if len(memory[i-1])>len(memory[i]):
            arytemp=list(memory[i-1])
            memory[i-1]=list(memory[i])
            memory[i]=arytemp

# untuk marge
print(memory)
print()
print(array)
print()
for j in range(len(memory)-1,-2,-1):
    temp=array
    if j!=-1:
        try:
            for i in (memory[j]):
                temp=temp[i]
        except TypeError:
            temp=[array]
            pass
    temporary=[]
    
    if type(temp[1])==list and type(temp[0])==list:
        lentemp1=len(list(temp[1]))
        lentemp0=len(list(temp[0]))
        for i in range(lentemp0+lentemp1):
            if len(temp[1])==0 or len(temp[0])==0 :
                if len(temp[0])!=0:
                    pilih=temp[0][0]
                    temp[0].pop(0)
                    
                if len(temp[1])!=0:
                    pilih=temp[1][0]
                    temp[1].pop(0)
            else:
                pilih=temp[0][0]
                if temp[0][0]>temp[1][0]:
                    pilih=temp[1][0]
                    temp[1].pop(0)
                else:
                    temp[0].pop(0)
            temporary.append(pilih)
    temp=list(temporary)
    print(temp)
    try:
        for k in range(len(memory[j])):
            temp2=array
            i=-1
            for i in range(len(memory[j])-(k+1)):
                temp2=temp2[memory[j][i]]
            temp2[memory[j][i+1]]=temp
            temp=temp2
        array=temp
        print(array)
    except IndexError:
        pass
    if len(array)==1:
        break
input ('Tekan enter untuk exit -->')