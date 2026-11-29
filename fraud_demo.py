# عرض عملي مبسط: نموذج تعلم آلة صغير يكشف العمليات المشبوهة
# بيانات تجريبية مولّدة عشوائيا (مش بيانات بنك حقيقية). مفيش مكتبات خارجية.
import random
random.seed(7)

def make(n):
    rows = []
    for _ in range(n):
        if random.random() < 0.15:   # عملية مشبوهة
            rows.append(((random.gauss(900, 250), random.gauss(2.0, 1.0), random.choice([0, 1, 1])), 1))
        else:                        # عملية عادية
            rows.append(((random.gauss(150, 90), random.gauss(13, 4), random.choice([0, 0, 0, 1])), 0))
    return rows  # (المبلغ، الساعة من اخر عملية، خارج البلد؟)

train, test = make(600), make(200)

# تعلم: نحسب متوسط كل فئة (نموذج أقرب مركز)
def centroid(label):
    pts = [x for x, y in train if y == label]
    return [sum(p[i] for p in pts) / len(pts) for i in range(3)]
c0, c1 = centroid(0), centroid(1)
scale = [400, 8, 1]

def dist(x, c):
    return sum(((x[i] - c[i]) / scale[i]) ** 2 for i in range(3))

def predict(x):
    return 1 if dist(x, c1) < dist(x, c0) else 0

ok = sum(predict(x) == y for x, y in test)
caught = sum(predict(x) == 1 and y == 1 for x, y in test)
total_f = sum(y for _, y in test)
print(f"الدقة على بيانات الاختبار: {ok / len(test):.0%}")
print(f"عمليات مشبوهة اكتشفها النموذج: {caught} من {total_f}")
print("مثال: عملية 1200 جنيه، بعد ساعتين من اخر عملية، خارج البلد ->",
      "مشبوهة" if predict((1200, 2, 1)) else "عادية")
print("مثال: عملية 90 جنيه، بعد 14 ساعة، داخل البلد ->",
      "مشبوهة" if predict((90, 14, 0)) else "عادية")
