#dictionaries of dictionaries 
europe={'spain':{'capital':'madrid','population':46.77},
        'france':{'capital':'paris','population':66.03},
        'germany':{'capital':'berlin','population':80.82},
        'norway':{'capital':'oslo','population':5.084}}
#print out the capital of france
print(europe['france']['capital'])
#creat sub directory data
data={'capital':'rome','population':59.83}
#add data to europe under key italy
europe['italy']=data
#print europe
print(europe)