"""from pathlib import Path

practice_file = Path(__file__).resolve().parent.parent / 'practice.text'

with open(practice_file, 'r') as f:
    data = f.read()
    
newdata = data.replace('Java', 'Python')
print(newdata)
with open(practice_file, 'w') as f:
    f.write(newdata)
with open('practice.text','r') as f :
    data = f.read()
    data.find('learning')
    if(   data.find('learning') != 1 ):
        print('its present')

    else :
        print('not present')
        """
 #chatgot
 #Write a function that searches a file for a word 
 #  and returns the first matching line number, counting from 1.
 #  Return `-1` if the word is not found.
with open('/Users/izaninamdar/language/python/numbers.text','r') as f :
    data = f.read()
    count = data.count('mub')
    if (count == 0 ):
        print('-1')
    else :
        print(count)