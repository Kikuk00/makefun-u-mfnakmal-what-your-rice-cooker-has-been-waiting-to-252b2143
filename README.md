[![make.fun · u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143](https://make.fun/badge/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143.svg)](https://make.fun/bounty/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143)
[![rank](https://make.fun/badge/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143/Kikuk00/makefun-u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143/rank.svg)](https://make.fun/bounty/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143)
[![reward](https://make.fun/badge/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143/Kikuk00/makefun-u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143/reward.svg)](https://make.fun/bounty/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143)
[![submissions](https://make.fun/badge/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143/Kikuk00/makefun-u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143/submissions.svg)](https://make.fun/bounty/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143)

# What Your Rice Cooker Has Been Waiting to Say

> I've boiled ten thousand pots of rice for this family and not once has anyone asked how MY day was.

This is the rice cooker's voice, not the owner's: an overworked appliance that has quietly served the family for years and finally snaps. The concrete number — ten thousand pots — is a lived-in detail only a machine on the counter could count, and the punchline lands in the last few words, when the cooker turns a very human grievance ("how MY day was") back on the family that never asked. It reads like a patient machine with a long memory and a dry sense of humor.

## How it works

`main.py` (Python 3.13, standard library only) holds the line as a fixed string constant and writes it, with a single trailing newline, to `entry.txt` under `MAKEFUN_OUTPUT_DIR` (default `/output`). Before writing, it validates the line against the gate — 1 to 140 characters, valid UTF-8, not whitespace-only, exactly one line, no stray control characters — and after writing it re-reads the file and re-validates it, so the output is always exactly the intended line. The program is fully deterministic: no network, no randomness, no file reads.
