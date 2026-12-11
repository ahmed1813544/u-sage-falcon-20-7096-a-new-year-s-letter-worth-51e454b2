"""Write a New Year letter from a student to a teacher."""

from pathlib import Path

LETTER = """Dear Ms. Rahman,

Happy New Year. I nearly did not write this, it sounds a bit formal, but I wanted to say thank you properly, not while rushing out with my bag half open.

I still remember the fractions lesson where I kept adding the bottom numbers and got more confused each time. You did not make a big thing of it. You took the paper plate from your desk, cut it up with the blue scissors, and let me move the pieces until three quarters stopped feeling like a trick. I got the next question right and you just nodded, like it was normal. That helped more than praise in front of everyone would have.

This year I hope I stop pretending I understand when I do not. I hope our class plant survives too — I am on the Friday rota.

Thank you for being patient with me. I hope your new year starts quietly and the first week back is kind to you.

From,
Bilal, 7B
"""


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LETTER, encoding="utf-8")


if __name__ == "__main__":
    main()
