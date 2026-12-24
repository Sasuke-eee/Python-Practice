from functools import reduce
import countries_data1 as CD
countries = ['Estonia', 'Finland', 'Sweden', 'Denmark', 'Norway', 'Iceland']
names = ['Asabeneh', 'Lidiya', 'Ermias', 'Abraham']
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
L1=[1,'hk',2,'ds','v',31,'rt','q',5,4,'d','a',1,9]

def upper_case(x):
    return x.upper()

def sq(x):
    return x**2

def land_filter(x):
    if 'land' in x:
        return True
    else:
        return False
    
def char_filter(x):
    if len(x)==6:
        return True
    else:
        return 
    
def char_filter2(x):
    if x[0]=='E':
        return True
    else:
        return False

def get_string_list(list):
    L=[]
    for data in list:
        if type(data)== str:
            L.append(data)
        else:
            continue
    return L

def categorize_country(list):
    land=[]
    island=[]
    stan=[]
    ia=[]
    for country in list:
        if country.endswith('land'):
            land.append(country)
        if country.endswith('island'):
            island.append(country)
        if country.endswith('stan'):
            stan.append(country)
        if country.endswith('ia'):
            ia.append(country)
        else:
            continue
    return f'land: {land} \nIsland: {island} \nStan: {stan} \nIa: {ia}'

def count_dic(list):
    dict={}
    for country in list:
        dict[country[0]]= 0

    for country in list:
        dict[country[0]]+=1
    
    return dict
    
def country_list(list):
    def get_first_ten_countries():
        l1=[]
        for i in range(10):
            l1.append(list[i])

        return l1
    def get_last_ten_countries():
        l1=[]
        for i in range(10):
            l1.append(list[-i])

        return l1

    return f'First ten: {get_first_ten_countries()}\nLast Ten: {get_last_ten_countries()}'
    


        
    



upper_map= map(upper_case,countries)
upper_map2= map(upper_case,names)
upper_map3= map(sq,numbers)
# print(list(upper_map))
# print(list(upper_map2))
# print(list(upper_map3))

filter_land= filter(land_filter,countries)
filter_land2= filter(char_filter,countries)
filter_land3= filter(char_filter2,countries)
# print(list(filter_land))
# print(list(filter_land2))
# print(list(filter_land3))

chain_iterator=list(map(upper_case,filter(land_filter,countries)))
# print(chain_iterator)

# print(get_string_list(L1))

sum_list=reduce(lambda x,y: x+y,numbers)
# cou_list= reduce(lambda x,y: ", ".join((x,y)),countries[:-1])
# print(sum_list)
# print(f'{cou_list} and {countries[-1]} are north European countries')

# print(categorize_country(CD.countries))
# print(count_dic(CD.countries))
print(country_list(CD.countries))


