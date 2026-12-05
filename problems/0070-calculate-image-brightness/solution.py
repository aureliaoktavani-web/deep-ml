def calculate_brightness(img):
    if not img or len(img[0]) == 0:
        return -1 

    panjang_baris = len(img[0])
    total = 0
    jumlah = 0

    for baris in img:
        if len(baris) != panjang_baris:
            return -1

        for nilai in baris:
            if nilai < 0 or nilai > 255:
                return -1

            total += nilai
            jumlah += 1
    
    return total / jumlah