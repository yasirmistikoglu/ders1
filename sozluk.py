meme_dict = {
            "CRINGE": "Garip ya da utandırıcı bir şey",
            "LOL": "Komik bir şeye verilen cevap",
            "ROFL" : "bir şakaya karşılık cevap",
            "SHEESH" : "onaylamamak",
            "CREEPY" : "korkunç"
            }
word = input("Anlamadığınız bir kelime yazın (hepsini büyük harflerle yazın!): ")
if word in meme_dict.keys():
    # Kelime eşleşiyorsa ne yapmalıyız?word
    print(meme_dict[word])
else:
    print ("aradığınız sözcük henüz sözlüğümüzde bulunmuyor.")
