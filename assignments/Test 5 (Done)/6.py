text=input("Enter some text: ")
new_text=[]
m=ord("a")
n=ord("z")
M=ord("A")
N=ord("Z")

for s in text:
    k=ord(s)
    if (m<=k<n) or (M<=k<N):
        s=chr(k+1)
    elif k==n:
        s=chr(m)
    elif k==N:
        s=chr(M)
    new_text.append(s)
result = "".join(new_text)
print(result)

new_text=[]
for s in result:
    k=ord(s)
    if (m<k<=n) or (M<k<=N):
        s=chr(k-1)
    elif k==m:
        s=chr(n)
    elif k==M:
        s=chr(N)
    new_text.append(s)
result = "".join(new_text); del new_text
print(result)