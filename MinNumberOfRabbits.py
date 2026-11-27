def min_num_of_rabbits(answer,N):
    Map = {}

    for a in range(N):
        if answer[a] in Map:
            Map[answer[a]] += 1
        else:
            Map[answer[a]] = 1

    count = 0

    for a in Map:
        x = a
        y = Map[a]

        if (y % (x+1)) == 0:
            count = count + ((y // (x+1))*(x+1))
        else:
            count = count +((y // (x+1) + 1)*(x+1))
    return count

arr = [2,2,0,0]
N = len(arr)
print(min_num_of_rabbits(arr,N))