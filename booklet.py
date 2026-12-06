n = int(input('Booklet pages? ')); pages = [*range(1, n+1), *['–']*(-n%4)]; print(*('%s %s | %s %s' % (pages[~i], pages[i], pages[i+1], pages[~(i+1)]) for i in range(0, len(pages)//2, 2)), sep='\n')
