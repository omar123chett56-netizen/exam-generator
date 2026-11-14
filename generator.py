# -*- coding: utf-8 -*-
import os, random, sys
from fpdf import FPDF

FONT = "/data/data/com.termux/files/home/fonts/Amiri-1.000/Amiri-Regular.ttf"

SUBJECTS = {
"اللغة العربية": [
("الماء نعمة عظيمة من نعم الله. علينا أن نحافظ عليه ولا نضيعه.",
["ما النعمة العظيمة؟","كيف نحافظ على الماء؟","اكتب فقرة عن الماء."]),
],
"الرياضيات": [
("اشترى أحمد 12 تفاحة ووزعها على 4 أصدقاء بالتساوي.",
["كم تفاحة لكل صديق؟","اكتب العملية.","إذا كان 24 تفاحة فكم لكل صديق؟"]),
],
"التربية الإسلامية": [
("الصدقة تُطفئ الخطيئة وتزيد البركة.",
["ما فضل الصدقة؟","اذكر طريقة لمساعدة المحتاجين.","اكتب فقرة عن الصدقة."]),
],
"التاريخ": [
("حصلت الجزائر على استقلالها سنة 1962.",
["متى استقلت الجزائر؟","من قاد الثورة؟","اكتب فقرة عن ثورة نوفمبر."]),
],
"الجغرافيا": [
("الجزائر دولة عربية إسلامية في شمال إفريقيا.",
["أين تقع الجزائر؟","ما عاصمتها؟","اذكر ثلاثة أقاليم."]),
],
"التربية العلمية والتكنولوجية": [
("الماء ضروري للحياة.",
["مم يتكون الماء؟","لماذا الماء ضروري؟","ارسم دائرة الماء."]),
],
"التربية المدنية": [
("النظافة واجب على كل مواطن.",
["ما واجب المواطن؟","كيف نحافظ على نظافة المدرسة؟","اكتب فقرة عن النظافة."]),
],
}

def build(subject, i):
    sand, qs = random.choice(SUBJECTS[subject])
    t = []
    t.append("امتحان تقييم المكتسبات")
    t.append("المادة: " + subject)
    t.append("المستوى: السنة الخامسة ابتدائي")
    t.append("المدة: ساعة ونصف")
    t.append("")
    t.append("السند:")
    t.append(sand)
    t.append("")
    t.append("المطالب:")
    t.append("- يقرأ أو يفهم المعطيات.")
    t.append("- يجيب عن الأسئلة.")
    t.append("- يطبق المكتسبات.")
    t.append("")
    t.append("الأسئلة:")
    for n, q in enumerate(qs, 1):
        t.append(f"{n}. {q}")
    t.append("")
    t.append("شبكة التقويم:")
    t.append("- الفهم: 4 نقاط")
    t.append("- التطبيق: 4 نقاط")
    t.append("- التحليل: 4 نقاط")
    t.append("- الإنتاج: 4 نقاط")
    t.append("- المجموع: 16 نقطة")
    t.append("")
    t.append("التصحيح النموذجي:")
    t.append("تقبل كل إجابة صحيحة.")
    return "\n".join(t)

def save_pdf(text, path):
    pdf = FPDF()
    pdf.add_page()
    pdf.add_font("arabic", "", FONT)
    pdf.set_font("arabic", size=14)
    for line in text.split("\n"):
        pdf.cell(0, 8, line, new_x="LMARGIN", new_y="NEXT", align="R")
    pdf.output(path)

def main(n=10):
    os.makedirs("output", exist_ok=True)
    for s in SUBJECTS:
        for i in range(1, n+1):
            txt = build(s, i)
            base = f"امتحان_تقييم_المكتسبات_{s}_نموذج_{i}"
            open(f"output/{base}.txt", "w", encoding="utf-8").write(txt)
            try:
                save_pdf(txt, f"output/{base}.pdf")
            except Exception as e:
                print("خطأ في PDF:", e)
    print("تم إنشاء النماذج")

if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    main(n)
