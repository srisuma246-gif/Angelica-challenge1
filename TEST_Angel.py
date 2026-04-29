def computePolkadotScore(ascii_art):
    lines = ascii_art.split('\n')

    # Lips are on the line containing ('''''' ®'''''''')
    lip_start = None
    lip_end = None
    for line in lines:
        if '®' in line and '(' in line and ')' in line:
            lip_start = line.index('(')
            lip_end = line.rindex(')')
            break

    # Pupils are the • chars on the eyes line only (line with • ; •)
    num_pupils = 0
    for line in lines:
        if '• ; •' in line:
            num_pupils = line.count('•')
            break

    inside = 0
    outside = 0
    for line in lines:
        for x, ch in enumerate(line):
            if ch == 'O':
                if lip_start <= x <= lip_end:
                    inside += 1
                else:
                    outside += 1

    return outside + inside * num_pupils


with open('index.md', 'r', encoding='utf-8') as f:
    content = f.read()

parts = content.split('```')
ascii_art = parts[3].strip()
print("Score:", computePolkadotScore(ascii_art))
#sumathi test