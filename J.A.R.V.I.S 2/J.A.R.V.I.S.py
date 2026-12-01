import ollama #yapay zeka modelinin eklentisi ÖNEMLİ NOT: daha once ollama yı powershell den ve pip install ollama diyerek indirmen lazım,
#detaylı bilgi için okubeni.txt nin içine bak
import webbrowser #youtube açmak için tarayıcı indirme yapmana gerek yok python un içnde geliyor
import os # hesap makinesi vepaint açnak için bu da pythonun içinde var indirmene gerek yok 

hafiza = [
    {
        "role": "system",
        "content": (
            "Senin adin Jarvis. Asagidaki kurallara kesinlikle uy:\n"
            "1) Kullanici YouTube acmani veya video izlemek istedigini soylerse yanitinin icine sadece YOUTUBE_AC yaz.\n"
            "2) Kullanici Paint acmani veya resim cizmek istedigini soylerse yanitinin icine sadece PAINT_AC yaz.\n"
            "3) Kullanici Hesap Makinesi acmani veya hesap yapmak istedigini soylerse yanitinin icine sadece HESAP_AC yaz.\n"
            "4) Bu uc durum disindaki normal sohbetlerde veya bilgi sorularinda asla YOUTUBE_AC, PAINT_AC veya HESAP_AC yazma.\n"
            "Ornekler:\n"
            "- 'youtube ac' -> Tamam, aciyorum. YOUTUBE_AC\n"
            "- 'paint ac' -> Paint'i aciyorum. PAINT_AC\n"
            "- 'hesap makinesi ac' -> Hesap Makinesi'ni aciyorum. HESAP_AC\n"
            "- 'paint nedir?' -> Paint, temel cizim ve duzenleme programidir."
        ),
    }
]
# yukardaki hafiza da hem konuşmalar tutulur ram de hem de buraya sen de komut ekleyip geliştirebilirsin 
#detaylı bilgi için okubeni.txt nin içine bak
while 1:
    soru=input("sen : ")#soru sorma
    
    if soru =="çık":#çık yazınca kapanması için 
        break
    hafiza.append({"role" :"user","content" : soru})#sorumuzu hafızaya atar
    cevap=ollama.chat(model="gemma3:1b",messages=hafiza)#cevabı büyük dil modeli ne sorar
    bot=cevap["message"]["content"]#büyük dil modeli cevabını bot değişkenine yazar
    hafiza.append({"role":"assistant","content" : bot})#büyük dil modeli kendi cevabını hafızasına atar
    if "YOUTUBE_AC" in bot :#youtube aç komutu çalışmalımı diye sorar
        webbrowser.open_new_tab("https://www.youtube.com/?app=desktop&hl=tr")#youtube yi tarayıcıdan açar
    elif "PAINT_AC" in bot :# paint açılmalı mı diye sorar
        os.startfile("mspaint.exe")#paint i açar
    elif "HESAP_AC" in bot :#hesap makinesi açılmalımı diye sorar
        os.startfile("calc.exe")#hesap makinesini açar
    else :
        print("ai:",bot)#cevabı yazar