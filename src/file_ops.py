def even_lines(filepath):
    evenlines=[]

    with open(filepath,"r")as file:
        lines=file.readlines()

    for i,line in  enumerate(lines,start=1):
        if i%2 == 0:
            evenlines.append(line.strip())
            print (i,line)
    return evenlines

def even_word(filepath):
    result=[]

    with open (filepath,"r")as file:
        lines=file.readlines()[:5]

    for line in lines:
        words=line.strip().split()
        even_words=[words[i] for i in range(1,len(words),2)]
        result.append(even_words)
        print(even_words)
    return result