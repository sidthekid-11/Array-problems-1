scores = [1,2,3,4,5]
start = 0
end = len(scores) - 1
while start < end:
    scores[start] , scores[end] =  scores[end] , scores[start]
    start += 1
    end -= 1
print("reversed order:",scores)

score = [1,2,3,6,5,4,9,8,7]
n = 3
i = 0
while i < len(score):
    start = i
    end = min(i + n - 1, len(score) - 1)
    while start < end:
        score[start] , score[end] =  score[end] , score[start]
        start += 1
        end -= 1
    i+=n
print("reversed order in grps of 3:",score)

scor = [1,2,3,4,5,6,7]
for _ in range(2):
    temp = scor[0]
    for i in range(1,len(scor)):
         scor[i - 1] = scor[i]
    scor[-1] = temp
print("Rotated left:",scor)

sco = [1,11,4,5,4,21,8,65,7]
mr = sco[-1]
leaders = [mr]
for i in range(len(sco) - 2,-1,-1):
    if sco[i]>mr:
        mr = sco[i]
        leaders.append(sco[i])
leaders.reverse()
print("Scores:",sco)
print("Leaders:",leaders)