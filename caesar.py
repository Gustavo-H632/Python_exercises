def caesar(text, desl): # Declaring the function to encrypt the code
    result = "" # Null initial result
    for char in text: # Loop for the encryption
        if char.isalpha(): # If char is alphanumeric
            transpo = ord('a') if char.islower() else ord("A") #char to number
            ctt = chr((ord(char) - transpo + desl) % 26 + transpo) #Number to char
            result += ctt  #Concatenation in the result
        else:
            result += char #Concatenation in the result
    return result #return the result
key = "1" #key to decryption/encryption
while (key != 0): #Loop for continuous encryptions, that ends when key is 0
    msg = input("Insert message: ") #The user inserts the message to
    key = int(input("Insert the key to encryption: ")) #Key to encryption
    print("Result:", caesar(msg, key)) #Result