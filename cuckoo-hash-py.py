#!/usr/bin/env python3
"""Cuckoo hashing."""
import sys
class CuckooHash:
    def __init__(self,size=16):self.size=size;self.t1=[None]*size;self.t2=[None]*size;self.count=0
    def _h1(self,key):return hash(key)%self.size
    def _h2(self,key):return(hash(key)//self.size)%self.size
    def insert(self,key,val):
        for _ in range(self.size):
            i=self._h1(key)
            if self.t1[i] is None or self.t1[i][0]==key:
                self.t1[i]=(key,val);self.count+=1;return True
            key,val,self.t1[i]=(self.t1[i][0],self.t1[i][1],(key,val))
            i=self._h2(key)
            if self.t2[i] is None or self.t2[i][0]==key:
                self.t2[i]=(key,val);self.count+=1;return True
            key,val,self.t2[i]=(self.t2[i][0],self.t2[i][1],(key,val))
        return False
    def get(self,key):
        i=self._h1(key)
        if self.t1[i] and self.t1[i][0]==key:return self.t1[i][1]
        i=self._h2(key)
        if self.t2[i] and self.t2[i][0]==key:return self.t2[i][1]
        return None
    def delete(self,key):
        i=self._h1(key)
        if self.t1[i] and self.t1[i][0]==key:self.t1[i]=None;return True
        i=self._h2(key)
        if self.t2[i] and self.t2[i][0]==key:self.t2[i]=None;return True
        return False
def main():
    if len(sys.argv)>1 and sys.argv[1]=='--test':
        ch=CuckooHash(32)
        for i in range(20):ch.insert(f'k{i}',i)
        assert ch.get('k5')==5 and ch.get('k19')==19 and ch.get('missing') is None
        ch.delete('k5');assert ch.get('k5') is None
        print('All tests passed!')
    else:ch=CuckooHash();ch.insert('a',1);print(ch.get('a'))
if __name__=='__main__':main()
