from itertools import groupby
import os

_IN = "/input"
_OUT = "/output"
_SMALL = tuple(str(i) for i in range(1025))
_TBL = {chr(c): tuple(chr(c) + s for s in _SMALL[:33]) for c in range(97, 123)}


def encode(s: str) -> str:
    n = len(s)
    if n == 1:
        return s + "1"
    c0 = s[0]
    if s.count(c0) == n:
        return c0 + str(n)

    out = []
    append = out.append
    _len = len
    _list = list
    _str = str
    small = _SMALL
    tbl = _TBL

    for k, g in groupby(s):
        cnt = _len(_list(g))
        if cnt < 33:
            append(tbl[k][cnt])
        elif cnt <= 1024:
            append(k)
            append(small[cnt])
        else:
            append(k)
            append(_str(cnt))

    return "".join(out)


def main() -> None:
    name = os.listdir(_IN)[0]
    with open(os.path.join(_IN, name), "rb") as f:
        data = f.read().rstrip(b"\r\n")
    s = data.decode("ascii")
    out_id = name[:-3] if name.endswith(".in") else name
    with open(os.path.join(_OUT, out_id + ".out"), "wb") as f:
        f.write(encode(s).encode("ascii"))


if __name__ == "__main__":
    main()
