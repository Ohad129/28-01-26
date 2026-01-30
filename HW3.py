'''
המטרה: לקלוט גילאים של 10 שחקני חטיבת ביניים לקבוצת כדורסל

כללים:

בצע לולאה כדי לנסות לקלוט 10 גילאים
אם הגיל קטן מ־12 – התעלם ממנו (לא סופר כשחקן תקין) והמשך ללולאה
אם הגיל גדול מ־18 – צא מהלולאה עם break (זה "מבוגר מדי" לקבוצת נוער) מכיוון שעלולים לפסול את הקבוצה
אחרת – הגיל תקין וספור אותו כשחקן תקין
אחרי הלולאה, הדפס כמה שחקנים תקינים הצלחת לאסוף. וכמה שחקנים מעל גיל 16 ספרת
'''
valid: int = 0
over16: int = 0
for _ in range(1, 10 +1):
    age: int = int(input('enter players age: '))
    if age > 18:
        print('too old')
        break
    if age < 12:
        continue
    valid += 1
    if age > 16:
        over16 += 1
print('number of valid players is: ', valid)
print('number of players over 16 is: ', over16)