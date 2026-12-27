from count_data import countries as ct

def sort_countries(list):
    def sort_name():
        d1=[]
        for country in list:
            d1.append(country['name'])
        s= sorted(d1)
        return s
    def sort_pop(list):
        d1=[]
        for country in list:
            d1.append((country['name'],country['population']))
        s= sorted(d1, key=lambda x:x[1])
        return s
    def sort_capital():
        d1=[]
        for country in list:
            d1.append((country['name'],country['capital']))
            s= sorted(d1, key=lambda x:x[1])
        return s

    return f'name: {sort_name()}\n\n\nCapital: {sort_capital()}\n\n\nPopulation: {sort_pop()}'

# print(sort_countries(ct))# print(sort_countries(ct))

def top_10_languages(list):
    l1=[]
    lang_count={}
    for country in list:
        for lang in country['languages']:
            if lang in l1:
                continue
            else:
                l1.append(lang)

    for country in list:
        for lang in country['languages']:
            if lang in lang_count:
                lang_count[lang]+=1
            else:
                lang_count[lang]=1

    s= sorted(lang_count.items(), key=lambda x: x[1], reverse=True)
    return s[:10]

# print(top_10_languages(ct))

def top_10_populated(list):
    pop_count={}
    for count in list:
        pop_count[count['name']]=count['population']

    s=sorted(pop_count.items(), key=lambda x: x[1], reverse=True)
    return s[:10]

print(top_10_populated(ct))



