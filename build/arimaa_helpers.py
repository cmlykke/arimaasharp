# arimaa_helpers.py  ←  FINAL WORKING VERSION (2025)

################################## example start ###########################

#PS C:\Users\hjlyk\CLionProjects\arimaasharp\build> python arimaa_helpers.py
#→ aei
#ENG: protocol-version 1
#ENG: id name sharp
#ENG: id author lightvector
#ENG: id version 2015 (no_git_revision_recorded)
#ENG: aeiok
#→ isready
#ENG: readyok
#→ setoption name depth value 6
#→ newgame
#→ setposition g "rrrrrrrrhdcemcdh                                HDCMECDHRRRRRRRR"
#→ isready
#ENG: log Max depth set to 6
#ENG: log Started new game
#ENG: log Position set
#ENG: readyok
#→ go
#ENG: log PerMove 15 (max 2.592e+06) Reserve current 60 Already used 0
#ENG: log Depth 7 Eval 211 Time 0.031 Seed 17354eef452913a5
#ENG: bestmove Db2n Ee2n Hh2n Hh3w
#Done!
#PS C:\Users\hjlyk\CLionProjects\arimaasharp\build>

################################## example end #############################



import subprocess
import sys

def board_to_aei(board, side="g"):
    flat = "".join(row.replace(".", " ") for row in board)
    return f'setposition {side} "{flat}"'

# Start Sharp with real pipes (this bypasses the GUI-subsystem problem)
engine = subprocess.Popen(
    ["sharp2015.exe", "aei"],
    stdin=subprocess.PIPE,
    stdout=subprocess.PIPE,
    stderr=subprocess.STDOUT,
    text=True,
    bufsize=1,                 # line buffered
    universal_newlines=True
)

def send(cmd: str):
    print("→", cmd)
    engine.stdin.write(cmd + "\n")
    engine.stdin.flush()

def read_until(expected: str = None):
    """Read lines until we see 'expected' (or read everything if expected is None)"""
    while True:
        line = engine.stdout.readline()
        if not line:                              # engine died
            print("ENGINE DIED / EOF")
            sys.exit(1)
        line = line.rstrip("\r\n")
        if line:
            print("ENG:", line)
        if expected and line == expected:
            return

# ————————————————————————
# Actual AEI conversation
# ————————————————————————

send("aei")
read_until("aeiok")          # Sharp always answers with aeiok first

send("isready")
read_until("readyok")

send("setoption name depth value 6")
send("newgame")

board = [
    "rrrrrrrr",
    "hdcemcdh",
    "........",
    "........",
    "........",
    "........",
    "HDCMECDH",
    "RRRRRRRR"
]

send(board_to_aei(board, "g"))

send("isready")
read_until("readyok")

send("go")

# Wait for the bestmove (Sharp also sends info lines while thinking)
while True:
    line = engine.stdout.readline().rstrip("\r\n")
    if line:
        print("ENG:", line)
    if line.startswith("bestmove"):
        break

# Clean shutdown
engine.stdin.close()
engine.wait(timeout=5)
print("Done!")