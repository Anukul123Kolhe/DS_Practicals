n = int(input("Enter number of locations: "))

graph = []

for i in range(n):
    row = []
    for j in range(n):
        x = int(input("Enter time from " + str(i) + " to " + str(j) + " (0 if no connection): "))
        row.append(x)
    graph.append(row)

start = int(input("Enter starting location: "))

dist = [999] * n
visited = [0] * n

dist[start] = 0

for i in range(n):
    min = 999
    u = -1

    for j in range(n):
        if visited[j] == 0 and dist[j] < min:
            min = dist[j]
            u = j

    if u == -1:
        break

    visited[u] = 1

    for v in range(n):
        if graph[u][v] > 0 and visited[v] == 0:
            new = dist[u] + graph[u][v]

            if new < dist[v]:
                dist[v] = new

print("Minimum delivery times:")

for i in range(n):
    if dist[i] == 999:
        print("Location", i, ": Not reachable")
    else:
        print("Location", i, ":", dist[i])