#def greetname(name):
from modules import add

print(add(1,5))
    #return name

#result = greetname("MANISH")
#print(result)

#class greeter:
  #  def greet(self, name):
   #     return name
    
#g = greeter()

#print(g.greet("Hello manish"))

def dividebynumber(num1,num2):
    try:
        return{"success": true, "result":num1/num2}
    except ZerodivisionError:
        