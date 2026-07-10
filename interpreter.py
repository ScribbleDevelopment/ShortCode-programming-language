import re, sys
memory = {}
print("--- CHAT TERMINAL ---")
while True:
    try: line = input("chat> ").strip()
    except EOFError: break
    if not line: continue
    if not line.endswith("gg"): print(f"LMAO WRONG SYNTX: ({line}) u forgot 'gg'!"); continue
    line = line[:-2].strip()
    if line == "ragequit": print("\n😡 [RAGEQUIT] 😡"); sys.exit(0)
    v_match = re.match(r'^brb (\w+) (.+)$', line)
    if v_match:
        name, expr = v_match.groups()
        if expr == "yessirr": memory[name] = True
        elif expr == "fastest capper": memory[name] = False
        elif " w/ " in expr: p1, p2 = expr.split(" w/ "); memory[name] = memory.get(p1, int(p1) if p1.isdigit() else p1) + memory.get(p2, int(p2) if p2.isdigit() else p2)
        elif " w/o " in expr: p1, p2 = expr.split(" w/o "); memory[name] = memory.get(p1, int(p1) if p1.isdigit() else p1) - memory.get(p2, int(p2) if p2.isdigit() else p2)
        elif " big " in expr: p1, p2 = expr.split(" big "); memory[name] = memory.get(p1, int(p1) if p1.isdigit() else p1) * memory.get(p2, int(p2) if p2.isdigit() else p2)
        elif " lil " in expr: p1, p2 = expr.split(" lil "); memory[name] = int(memory.get(p1, int(p1) if p1.isdigit() else p1) / memory.get(p2, int(p2) if p2.isdigit() else p2))
        else: memory[name] = int(expr) if expr.isdigit() else expr.strip('"')
        continue
    p_match = re.match(r'^btw\("(.+)"\)$', line)
    if p_match:
        c = p_match.group(1)
        val = memory.get(c, c)
        print("yessirr" if val is True else "fastest capper" if val is False else val)
        continue
    l_match = re.match(r'^alwys (\d+) btw\("(.+)"\) gtg$', line)
    if l_match:
        t, c = l_match.groups()
        for _ in range(int(t)): print(memory.get(c, c))
        continue
    print(f"LMAO WRONG SYNTX: ({line} gg)")
