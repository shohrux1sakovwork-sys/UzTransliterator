"""Rule checks for transliterate. Run: python3 test/test_rules.py (or pytest)."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from UzTransliterator.UzTransliterator import UzTransliterator  # noqa: E402

CASES = [
    # one-letter words are kept
    ("u keldi, a men (u)", "lat", "cyr", "у келди, а мен (у)"),
    ("у келди, а мен (у)", "cyr", "lat", "u keldi, a men (u)"),
    ("E, voh", "lat", "cyr", "Э, воҳ"),
    # glottal stop
    ("San'at san`at sanʻat san’at", "lat", "cyr", "Санъат санъат санъат санъат"),
    ("SAN'AT SAN`AT MANBA’", "lat", "cyr", "САНЪАТ САНЪАТ МАНБАЪ"),
    ("shchng ’", "lat", "cyr", "шчнг ъ"),
    ("5 ' 30", "lat", "cyr", "5 ’ 30"),
    ("ЪЬ", "cyr", "lat", "’"),
    # цех is written tsex, both ways
    ("цех цехда ЦЕХ", "cyr", "lat", "tsex tsexda TSEX"),
    ("tsex sex", "lat", "cyr", "цех цех"),
    ("йиғув-цехи автоцех Йиғув-Цехи Авто-Цех", "cyr", "lat", "yig‘uv-tsexi avtotsex Yig‘uv-Tsexi Avto-Tsex"),
    ("yig‘uv-tsexi avtotsex TSEX Yig‘uv-Tsexi", "lat", "cyr", "йиғув-цехи автоцех ЦЕХ Йиғув-Цехи"),
    # quotes
    ('"Siti"da yutdi', "lat", "cyr", "«Сити»да ютди"),
    ('("Siti") —"Ha"', "lat", "cyr", "(«Сити») —«Ҳа»"),
    ('"Siti"', "lat", "nlt", '"Siti"'),
    ('"kel-" dedi, "1990" yil', "lat", "cyr", "«кел-» деди, «1990» йил"),
    ('Nomi:"Siti" №"A"', "lat", "cyr", "Номи:«Сити» №«А»"),
    ('"Ketdim", dedi. "Yana"', "lat", "cyr", "«Кетдим», деди. «Яна»"),
    ('"Ha!"da', "lat", "cyr", "«Ҳа!»да"),
    ('"Tog‘", "50%"li', "lat", "cyr", "«Тоғ», «50%»ли"),
    ('"Diqqat:", dedi. -"Ha" " Siti "', "lat", "cyr", "«Диққат:», деди. -«Ҳа» « Сити »"),
    ('"Siti, dedi. "Ha"', "lat", "cyr", "«Сити, деди. «Ҳа»"),
    ('"a"/"b" "a","b"', "lat", "cyr", "«а»/«б» «а»,«б»"),
    # an inch mark after a number stays; a sign glued before a letter opens after a missed closing quote
    ('5" quvur, "1990" yil, 2"', "lat", "cyr", '5" қувур, «1990» йил, 2"'),
    ('"kel dedi. Keyin a/"b" yozdi', "lat", "cyr", "«кел деди. Кейин а/«б» ёзди"),
    ('"-"belgisi "Tel:"ga "Siti-"da', "lat", "cyr", "«-»белгиси «Тел:»га «Сити-»да"),
    ('"Yangi Siti-"da "Umumiy Tel:"ga', "lat", "cyr", "«Янги Сити-»да «Умумий Тел:»га"),
    ('"Shartnoma №"ni', "lat", "cyr", "«Шартнома №»ни"),
    ('"Manzil: lex.uz/"ga, "Formula x ="ni', "lat", "cyr", "«Манзил: лех.уз/»га, «Формула х =»ни"),
    ('«Model 5" 5" quvur', "lat", "cyr", '«Модель 5» 5" қувур'),
    # a consonant initial is decided by its surname
    ("МЕН КЕЛДИМ. Ш. АЛИЕВ КЕТДИ", "cyr", "lat", "MEN KELDIM. SH. ALIYEV KETDI"),
    ("МЧЖ Ш. Алиев", "cyr", "lat", "MCHJ Sh. Aliyev"),
    ("ТАНЛОВ Ш. Алиев", "cyr", "lat", "TANLOV Sh. Aliyev"),
    ("АЛИЕВ Ш., ВАЛИЕВ Ч.", "cyr", "lat", "ALIYEV SH., VALIYEV CH."),
    ("МЧЖ Ш. Б. АЛИЕВ", "cyr", "lat", "MCHJ SH. B. ALIYEV"),
    ("АЛИЕВ Ш. Мажлис тугади.", "cyr", "lat", "ALIYEV SH. Majlis tugadi."),
    ("АЛИЕВ Ш. Ч. Мажлис. РАҲИМЗОДА Ш. Мажлис.", "cyr", "lat", "ALIYEV SH. CH. Majlis. RAHIMZODA SH. Majlis."),
    ('""Sharq" nashriyoti"', "lat", "cyr", "««Шарқ» нашриёти»"),
    ('"Kompaniya ("Sharq") haqida"', "lat", "cyr", "«Компания («Шарқ») ҳақида»"),
    ('"" \ufeff"Ha"', "lat", "cyr", "«» \ufeff«Ҳа»"),
    ('Bilmadim…" dedi u. dedi…"Yana"', "lat", "cyr", "Билмадим…» деди у. деди…«Яна»"),
    ('"MChJ "Sharq"" va "Siti"', "lat", "cyr", "«МЧЖ «Шарқ»» ва «Сити»"),
    ("«Сити»да ютди", "cyr", "lat", '"Siti"da yutdi'),
    # surnames and names keep the y
    ("Авазяров Муҳаммадёрова Каримовна", "cyr", "lat", "Avazyarov Muhammadyorova Karimovna"),
    ("АВАЗЯРОВ Авазяровлар Авазяров-Каримов", "cyr", "lat", "AVAZYAROV Avazyarovlar Avazyarov-Karimov"),
    ("«Авазяров»га", "cyr", "lat", '"Avazyarov"ga'),
    ("Авазяровдир Авазяровми Авазяровларнинг Авазяровдай", "cyr", "lat", "Avazyarovdir Avazyarovmi Avazyarovlarning Avazyarovday"),
    ("«Дилёра» (Ортиқёр), (самолёт)", "cyr", "lat", '"Dilyora" (Ortiqyor), (samolyot)'),
    ("сентябр бюджет", "cyr", "lat", "sentabr budjet"),
    # capitals
    ("ЯНВАРЬ ШАРТНОМА МЧЖ", "cyr", "lat", "YANVAR SHARTNOMA MCHJ"),
    ("Ш.А. Каримов Шамол", "cyr", "lat", "Sh.A. Karimov Shamol"),
    ("МЕН ВА Я, КЕЛ Ё КЕТ", "cyr", "lat", "MEN VA YA, KEL YO KET"),
    ("МЕН ВА Я — БИЗ", "cyr", "lat", "MEN VA YA — BIZ"),
    ("Я МЧЖ директориман. Я КЕЛДИМ", "cyr", "lat", "Ya MCHJ direktoriman. YA KELDIM"),
    ("МЕН ВА Я.", "cyr", "lat", "MEN VA YA."),
    ("Я келдим", "cyr", "lat", "Ya keldim"),
    ("Директор МЧЖ Ш. Алиев", "cyr", "lat", "Direktor MCHJ Sh. Aliyev"),
]


def test_rules():
    t = UzTransliterator()
    bad = [(s, a, b, e, t.transliterate(s, from_=a, to=b)) for s, a, b, e in CASES]
    bad = [x for x in bad if x[3] != x[4]]
    assert not bad, "\n".join(f"{s!r} {a}->{b}: expected {e!r}, got {g!r}" for s, a, b, e, g in bad)


if __name__ == "__main__":
    test_rules()
    print(f"{len(CASES)} cases OK")
