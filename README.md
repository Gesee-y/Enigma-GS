# Enigma-GS

An Enigma clone able to encrypt and decrypt enigma messages.
This is mostly a simplification of the original engine logic using **[Caesar cipher](https://en.wikipedia.org/wiki/Caesar_cipher)** for rotors instead of a real pseudo random monoalphabetic substitution.

## How does it works ?

The enigma machine is composer of 3 main part which ae:

- **The plugboard**: The part that first permute the user entry with another one, those permutation a done among groups of 6 letters. In our machine the plugboard is supposed to be the identity permutation.

- **The rotors**: These are the core of Enigma. A rotor is a litte cylinder of 10cm diameter that does a monoalphabetique substitution of an entry signal using circuit. Enigma mostly had 3 which 26 circuit. each time the first rotor receive a signal it rotate by 1 position, once it did a revolution (or like military model reached a certain letter) the next rotor rotate by one position. Here we use caesar cypher for each rotor, way less robust but illustrate this.

- **Reflector**: This is the piece that allow enigma to encrypt and decrypt in the same way. The reflector is the part that link 2 letter. For example if E and R are linked then the input E give R and R gives E. Here we used the [Rot13](https://fr.wikipedia.org/wiki/ROT13) encryption as a reflector

## Note

This enigma machine is mostly simple and will not crypt messages like in WW2 but illustrate the main functioning of the machine at a simpler scale. Of course you can always complexify this

## License

This is licensed under the MIT license. Feel free to do whethever you want with this thing.