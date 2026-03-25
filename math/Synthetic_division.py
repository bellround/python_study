phe = list(map(int, input('예시) 2 3 0 -5 : ').split())) #나누어 지는수
ghe = list(map(int, input('예시) 1 2 : ').split())) #나누는 수
ghe[1] /= ghe[0] * -1 # x를 1로 바꾸고 부호바꾸기 
print(phe[0] / ghe[0],'x^',len(phe)-2,end=' + ') # 가장높은 차수 그대로 출력
a = [phe[0]]
for i in range(1,len(phe)-1):
    a.append((a[i-1]) * ghe[1] + phe[i]) #전에 계수를 나누는 수의 계수를 곱하고 더하기
    print(a[i] / ghe[0],'x^',len(phe)-i-2,end=' + ')
a.append((a[-1]) * ghe[1] + phe[-1]) #나머지 구하기
print(a[-1]);