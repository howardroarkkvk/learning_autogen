import datetime

x=datetime.datetime.now()
t=datetime.datetime.strftime(x,"%d/%m/%Y,%H:%M:%S")
k=datetime.datetime.strptime(t,"%d/%m/%Y,%H:%M:%S")
print(x)
print(t)
print(k)