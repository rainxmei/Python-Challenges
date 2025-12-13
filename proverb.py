myin = ["nail", "shoe", "horse", "rider", "message", "battle", "kingdom"]

def proverb(items,qualifier=None):
    hasil = []
    for i in range(len(items)-1):
        line = f"For want of a {items[i]} the {items[i+1]} was a lost"  
        hasil.append(line)

    if qualifier:
        last_line = f"And all for the want of a {qualifier} {items[0]}"
    else:
        last_line = f"And all for the want of a {items[0]}"

    hasil.append(last_line)

    return "\n".join(hasil)

print(proverb(myin,"hehe"))

