#in the before we are importing mulitple times but loaded only once to over take use reloadfunction() from imp
import imp
imp.reload(module1)
#example2
import module1
import module1
from imp import reload
reloaded(module1)
reloaded(module1)
reloaded(module1)
print("This is from test module")
#example3
import time
from imp import reload
import module1
print("entering into the sleeping state")
time.sleep(30)
reload(module1)
print("program entering again into the sleeping state")
reload(module1)
print("This is th elast line")

