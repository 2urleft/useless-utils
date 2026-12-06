# longest common subsequence
def lcs(s1:str, s2:str, i:int, j:int) -> str:
    res = []
    if i == 0 or j == 0: res = "" # because of this check (basically python uses 0-indexing
    # so this condition didn't check for if s1 or s2 empty)
    # i had to decrease every string indexing and slicing by 1
    else:
        if s1[i-1] == s2[j-1]: res = [*lcs(s1[:i-1], s2[:j-1], i-1, j-1), s1[i-1]]
        else: res = max(
            lcs(s1[:i-1], s2, i-1, j),
            lcs(s1, s2[:j-1], i, j-1)
        )
    # print(f"lcs({s1}, {s2}) = {res}")
    return res

if __name__ == "__main__":
    s1 = []
    s2 = []
    with open("new.txt", "r", encoding="utf-8") as f:
        s2 = list(map(str.strip, f.readlines()))
        with open("old.txt", "r", encoding="utf-8") as f:
            s1 = list(map(str.strip, f.readlines()))
            print(s1, s2)
            print(lcs(s1, s2, len(s1), len(s2)))