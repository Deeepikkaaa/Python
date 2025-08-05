populn=[30.55,2.77,3.21]
countries=["Afghanistan","Albania","Algeria"]
ind_afg=countries.index("Afghanistan")
print(populn[ind_afg])
ind_alb=countries.index("Albania")
print(populn[ind_alb])


#Form a dictionary called europe
europe={'spain':'madrid','france':'paris','germany':'berlin','norway':'oslo'}
#print out the keys in europe
print(europe.keys())
#print out the value that belongs to key norway
print(europe['norway'])
#add new key value to europe
europe['iceland']='reykjavik'
europe['italy']='rome'
print(europe)
#deleting from dicionary
del(europe['italy'])
print(europe)
