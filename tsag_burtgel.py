
#### Ажилтны нэрс
##---------------------------------------------------------------------------------

file = "ajiltan.txt"
torguuli=200
burtgel=[]

def ajiltan_unshih(file):
    hariu = []
    with open(file,"r", encoding="utf-8") as f:
        for mur in f:
            mur = mur.strip()
            if mur == "":
                continue
            heseg = mur.split(",")
            hariu.append({
                "овог": heseg[0],
                "нэр": heseg[1],
                "албан_тушаал": heseg[2],
                "эхлэх_цаг": heseg[3],
                "анхааруулга":int(heseg[4]),
                "цалин": int(heseg[5])

            })
    return hariu
def minutad_shiljuuleh(tsag):
    tsag_min = tsag.split(":")
    return int(tsag_min[0])*60 + int(tsag_min[1])


### Хоцролт тооцох

def hotsrolt_tootsoh(ehleh_tsag, irsen_tsag):
    ehleh_min=minutad_shiljuuleh(ehleh_tsag)
    irsen_min=minutad_shiljuuleh(irsen_tsag)
    if irsen_min>ehleh_min:
        hotsrolt=irsen_min-ehleh_min
        return hotsrolt
    else:
        return 0
def ajiltan_haih(ajiltnuud,ovog, ner):
   
    for a in ajiltnuud:
        if a["овог"]==ovog and a["нэр"]==ner:
            return a
    return None


### цаг бүртгэх
def irsen_burtgeh(ajiltnuud, burtgel, ovog, ner, ognoo, irsen_tsag):
    ajiltan = ajiltan_haih(ajiltnuud, ovog, ner)
    if ajiltan == None:
        return None
    hotsorson_minut=hotsrolt_tootsoh(ajiltan["эхлэх_цаг"], irsen_tsag)
    torguuli_dun=hotsorson_minut*torguuli
    burtgel.append({
        "огноо": ognoo,
        "овог": ovog,
        "нэр":ner,
        "төлөв": "ирсэн",
        "ирсэн": irsen_tsag,
        "хоцорсон_минут": hotsorson_minut,
        "торгууль": torguuli_dun
    })
    return burtgel[-1]


### Бүртгэл хадгалах

def burtgel_hadgalah(b, fail):
    with open(fail, "a", encoding="utf-8") as f:
        f.write(f"{b['огноо']},{b['овог']},{b['нэр']},{b['төлөв']},{b['ирсэн']},{b['хоцорсон_минут']},{b['торгууль']}\n")


### Цэс

def ajilluulah():
    ajiltnuud = ajiltan_unshih(file)

    while True:
        print()
        print("===== ЦАГ БҮРТГЭЛ =====")
        print("1 - Ажилтнууд харах")
        print("2 - Ирсэн цаг бүртгэх")
        print("3 - Бүртгэл харах")
        print("0 - Гарах")
        songolt = input("Сонголт: ").strip()

        if songolt == "1":
            for ajiltan in ajiltnuud:
                print(f"{ajiltan['овог']} {ajiltan['нэр']}, {ajiltan['албан_тушаал']}, эхлэх цаг: {ajiltan['эхлэх_цаг']}")

        elif songolt == "2":
            ovog = input("Овог: ").strip()
            ner = input("Нэр: ").strip()
            ognoo = input("Огноо (жишээ: 2026-12-08): ").strip()
            irsen_tsag = input("Ирсэн цаг (жишээ: 09:12): ").strip()

            b = irsen_burtgeh(ajiltnuud, burtgel, ovog, ner, ognoo, irsen_tsag)
            if b == None:
                print("Ийм ажилтан бүртгэлгүй байна.")
            else:
                burtgel_hadgalah(b, "burtgel.txt")
                if b["хоцорсон_минут"] > 0:
                    print(f"Та {b['хоцорсон_минут']} минут хоцорсон байна. Торгууль: {b['торгууль']}₮. Өнөөдөртөө төлнө үү.")
                else:
                    print("Ажилд амжилт хүсье!")

        elif songolt == "3":
            with open("burtgel.txt", "a", encoding="utf-8") as f:
                pass
            with open("burtgel.txt", "r", encoding="utf-8") as f:
                for mur in f:
                    print(mur.strip())

        elif songolt == "0":
            print("Баяртай!")
            break

        else:
            print("Буруу сонголт.")


ajilluulah()
