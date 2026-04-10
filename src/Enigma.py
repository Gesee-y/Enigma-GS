from typing import Final

LETTER_COUNT: Final = 25
ORD_START: Final = ord('a')

class Rotor:
    """
        Rotor: Encrypt unit of the enigma machine
    """
    def __init__(self, base: int):
        self.base = base
        self.count = 0
        self.changed = 0

    def encrypt(self, c: int) -> int:
        return (c+self.base) % (LETTER_COUNT+1)

    def reverse_encrypt(self, c: int) -> int:
        return (c-self.base+self.changed) % (LETTER_COUNT+1)

class RotorSequence:
    """
        RotorSequence: Chain of rotors to make a more powerful encryption
    """
    def __init__(self, b1, b2, b3: int):
        r1 = Rotor(b1)
        r2 = Rotor(b2)
        r3 = Rotor(b3)

        self.rotors = [r3, r2, r1]

    def encrypt(self, c:int) -> int:
        result = c

        result = self.rotors[0].encrypt(result)
        self.rotors[0].base += 1
        self.rotors[0].count += 1
        self.rotors[0].changed = 1

        if self.rotors[0].count > LETTER_COUNT:
            self.rotors[0].count = 0
            self.rotors[1].base += 1
        
        result = self.rotors[1].encrypt(result)
        if self.rotors[1].base > LETTER_COUNT:
            self.rotors[1].base = 0
            self.rotors[2].base += 1

        result = self.rotors[2].encrypt(result)
        if self.rotors[2].base > LETTER_COUNT:
            self.rotors[2].base = 0
            self.rotors[1].base += 1
        return result
    
    def reverse_encrypt(self, c:int) -> int:
        result = c
        result = self.rotors[2].reverse_encrypt(result)
        result = self.rotors[1].reverse_encrypt(result)
        result = self.rotors[0].reverse_encrypt(result)
        return result

class EnigmaMachine:
    """
        Enigma simulator class
    """
    def __init__(self, b1, b2, b3: str):
        seq = RotorSequence(ord(b1)-ORD_START, ord(b2)-ORD_START, ord(b3)-ORD_START)
        reflector = Rotor(13)

        self.rotors = seq
        self.reflector = reflector

    def encrypt(self, c: str) -> str:
        res = self.rotors.encrypt(ord(c)-ORD_START)
        res = self.reflector.encrypt(res)
        res = self.rotors.reverse_encrypt(res)
        return chr(ORD_START+res)


e = EnigmaMachine('b', 'g', 'z')
r1 = (e.encrypt('y'))
r2 = (e.encrypt('o'))
r3 = (e.encrypt('o'))
r4 = (e.encrypt('d'))
r5 = (e.encrypt('e'))
r6 = (e.encrypt('l'))

print(r1)
print(r2)
print(r3)
print(r4)
print(r5)
print(r6)
print()
e = EnigmaMachine('b', 'g', 'z')
print(e.encrypt(r1))
print(e.encrypt(r2))
print(e.encrypt(r3))
print(e.encrypt(r4))
print(e.encrypt(r5))
print(e.encrypt(r6))
