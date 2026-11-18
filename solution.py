import bisect

def solve(value):
    return (lambda i: i if i < len(value["items"]) and value["items"][i] == value["target"] else -1)(bisect.bisect_left(value["items"], value["target"]))
