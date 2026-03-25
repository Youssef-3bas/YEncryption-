from Crypto import Random 
from Crypto.Cipher import AES
from Crypto.Util import Counter

import os 
import os.path

counter = Counter.new(128) ## 128 bit == 16 byte ---> blocksize = 16 byter


# key = Random.new().read(16)
# print (key)
key = b'X\xda\xeb\xae},\xa5\x17\x04\x87;\xf8d\xbf\x19\x17'

crypto = AES.new(key,AES.MODE_CTR,counter=counter)


word = "hello body !"
# encrypted = crypto.encrypt(word.encode('ascii'))


# decrypt 

cipher = b'X\xda\xeb\xae},\xa5\x17\x04\x87;\xf8d\xbf\x19\x17'
decrypt = crypto.decrypt(cipher)
print (decrypt)







