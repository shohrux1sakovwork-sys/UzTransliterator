# from .Data import Mapping   # use on pypi upload publishing   .Data version
# from src.src.Data import Mapping    # use on local running
import re

class _CharMapping:
    cyr_lat = {}  # Mapping dictionary for Cyrillic to Latin
    cyr_nlt = {}  # Mapping dictionary for Cyrillic to New Latin
    lat_cyr = {}  # Mapping dictionary for Latin to Cyrillic
    lat_nlt = {}  # Mapping dictionary for Latin to New Latin
    nlt_cyr = {}  # Mapping dictionary for New Latin to Cyrillic
    nlt_lat = {}  # Mapping dictionary for New Latin Latin
    cyr_vowel = []  # Cyrillic vowels list
    lat_vowel = []  # Latin vowels list
    nlt_vowel = []  # NewLatin vowels list

    def __init__(self):
        self.__initial_data()

    def __initial_data(self):
        self.cyr_vowel = ["а", "и", "э", "у", "ў", "о", "е", "ё", "ю", "я", "А", "И", "Э", "У", "Ў", "О", "Е", "Ё", "Ю", "Я"]
        self.lat_vowel = ["a", "i", "e", "u", "o‘", "o", "A", "I", "E", "U", "O‘", "O"]
        self.nlt_vowel = ["a", "i", "e", "u", "ō", "o", "A", "I", "E", "U", "Ō" "O"]

        self.cyr_lat = {
            '«': '“',
            '»': '”',
            'А': 'A',
            'Б': 'B',
            'Д': 'D',
            'Э': 'E',
            'Ф': 'F',
            'Г': 'G',
            'Ҳ': 'H',
            'И': 'I',
            'Ж': 'J',
            'К': 'K',
            'Л': 'L',
            'М': 'M',
            'Н': 'N',
            'О': 'O',
            'П': 'P',
            'Қ': 'Q',
            'Р': 'R',
            'С': 'S',
            'Т': 'T',
            'У': 'U',
            'В': 'V',
            'Х': 'X',
            'Й': 'Y',
            'З': 'Z',
            'Ў': 'O‘',
            'Ғ': 'G‘',
            'Ш': 'Sh',
            'Ч': 'Ch',
            'Нг': 'Ng',
            'НГ': 'NG',

            'ЙЮ': 'YYU',
            'Йю': 'Yyu',
            'ЙЁ': 'YYO',
            'Йё': 'Yyo',

            # Uzbek tildia ish yuritish 47-bet
            # 'Ё': 'Yo',
            # 'Ю': 'Yu',
            # 'Я': 'Ya',

            'а': 'a',
            'б': 'b',
            'д': 'd',
            'э': 'e',
            'ф': 'f',
            'г': 'g',
            'ҳ': 'h',
            'и': 'i',
            'ж': 'j',
            'к': 'k',
            'л': 'l',
            'м': 'm',
            'н': 'n',
            'о': 'o',
            'п': 'p',
            'қ': 'q',
            'р': 'r',
            'с': 's',
            'т': 't',
            'у': 'u',
            'в': 'v',
            'х': 'x',
            'й': 'y',
            'з': 'z',
            'ў': 'o‘',
            'ғ': 'g‘',
            'ш': 'sh',
            'ч': 'ch',
            'нг': 'ng',
            'ъ': '’',
            'Ъ': '’',

            'йю': 'yyu',
            'йё': 'yyo',

            # Uzbek tildia ish yuritish 47-bet
            # 'ё': 'yo',
            # 'ю': 'yu',
            # 'я': 'ya',
            'ь': '',  # independent of upper/lower case
            'Ь': '',

            # rule объект [Kitob: o'zbek adabiy tili ish yuritish daftari 43,47-bet]
            'ЪЕ': 'YE',
            'ЪЁ': 'YO',
            'ЪЯ': 'YA',
            'ЪЮ': 'YU',
            'ЬЕ': 'YE',
            'ЬЁ': 'YO',
            'ЬЯ': 'YA',
            'ЬЮ': 'YU',
            'ъе': 'ye',
            'ъё': 'yo',
            'ъя': 'ya',
            'ъю': 'yu',
            'ье': 'ye',
            'ьё': 'yo',
            'ья': 'ya',
            'ью': 'yu',

            # 'Е': 'E, Ye', cyr_rule1 qoidasi asosida 47-bet
            # 'е': 'e, ye', cyr_rule1 qoidasi asosida 47-bet

            # 'Ц': 'S, TS', cyr_rule2 qoidasi asosida 48-bet
            # 'ц': 's, ts', cyr_rule2 qoidasi asosida 48-bet
        }

        self.cyr_nlt = {
            'А': 'A',
            'Б': 'B',
            'Д': 'D',
            'Э': 'E',
            'Ф': 'F',
            'Г': 'G',
            'Ҳ': 'H',
            'И': 'I',
            'Ж': 'J',
            'К': 'K',
            'Л': 'L',
            'М': 'M',
            'Н': 'N',
            'О': 'O',
            'П': 'P',
            'Қ': 'Q',
            'Р': 'R',
            'С': 'S',
            'Т': 'T',
            'У': 'U',
            'В': 'V',
            'Х': 'X',
            'Й': 'Y',
            'З': 'Z',
            'Ў': 'Ō',
            'Ғ': 'Ḡ',
            'Ш': 'Ş',
            'Ч': 'Ç',
            # 'Нг': 'Ng',

            'ЙЮ': 'YYU',
            'Йю': 'Yyu',
            'ЙЁ': 'YYO',
            'Йё': 'Yyo',

            # Uzbek tildia ish yuritish 47-bet
            # 'Ё': 'Yo',
            # 'Ю': 'Yu',
            # 'Я': 'Ya',

            'а': 'a',
            'б': 'b',
            'д': 'd',
            'э': 'e',
            'ф': 'f',
            'г': 'g',
            'ҳ': 'h',
            'и': 'i',
            'ж': 'j',
            'к': 'k',
            'л': 'l',
            'м': 'm',
            'н': 'n',
            'о': 'o',
            'п': 'p',
            'қ': 'q',
            'р': 'r',
            'с': 's',
            'т': 't',
            'у': 'u',
            'в': 'v',
            'х': 'x',
            'й': 'y',
            'з': 'z',
            'ў': 'ō',
            'ғ': 'ḡ',
            'ш': 'ş',
            'ч': 'ç',
            # 'нг': 'ng',
            'ъ': '’',
            'Ъ': '’',
            'йю': 'yyu',
            'йё': 'yyo',

            # Uzbek tildia ish yuritish 47-bet
            # 'ё': 'yo',
            # 'ю': 'yu',
            # 'я': 'ya',
            'ь': '',  # independent of upper/lower case
            'Ь': '',

            # rule объект [Kitob: o'zbek adabiy tili ish yuritish daftari 43,47-bet]
            'ЪЕ': 'YE',
            'ЪЁ': 'YO',
            'ЪЯ': 'YA',
            'ЪЮ': 'YU',
            'ЬЕ': 'YE',
            'ЬЁ': 'YO',
            'ЬЯ': 'YA',
            'ЬЮ': 'YU',
            'ъе': 'ye',
            'ъё': 'yo',
            'ъя': 'ya',
            'ъю': 'yu',
            'ье': 'ye',
            'ьё': 'yo',
            'ья': 'ya',
            'ью': 'yu',

            # 'Е': 'E, Ye', cyr_rule1 qoidasi asosida 47-bet
            # 'е': 'e, ye', cyr_rule1 qoidasi asosida 47-bet

            # 'Ц': 'S, TS', cyr_rule2 qoidasi asosida 48-bet
            # 'ц': 's, ts', cyr_rule2 qoidasi asosida 48-bet
        }

        self.lat_cyr = {
            'A': 'А',
            'B': 'Б',
            'D': 'Д',
            'F': 'Ф',
            'G': 'Г',
            'H': 'Ҳ',
            'I': 'И',
            'J': 'Ж',
            'K': 'К',
            'L': 'Л',
            'M': 'М',
            'N': 'Н',
            'O': 'О',
            'P': 'П',
            'Q': 'Қ',
            'R': 'Р',
            'S': 'С',
            'T': 'Т',
            'U': 'У',
            'V': 'В',
            'X': 'Х',
            'Y': 'Й',
            'Z': 'З',
            'O‘': 'Ў',
            'G‘': 'Ғ',
            'SH': 'Ш',
            'Sh': 'Ш',
            'CH': 'Ч',
            'Ch': 'Ч',
            'NG': 'НГ',
            'Ng': 'Нг',
            'NG‘': 'НҒ',
            'Ng‘': 'Нғ',
            # 47-bet qodiasi
            'YE': 'Е',
            'YO': 'Ё',
            'YU': 'Ю',
            'YA': 'Я',
            'YO‘': 'ЙЎ',
            'Ye': 'Е',
            'Yo': 'Ё',
            'Yu': 'Ю',
            'Ya': 'Я',
            'Yo‘': 'Йў',

            'a': 'а',
            'b': 'б',
            'd': 'д',
            'f': 'ф',
            'g': 'г',
            'h': 'ҳ',
            'i': 'и',
            'j': 'ж',
            'k': 'к',
            'l': 'л',
            'm': 'м',
            'n': 'н',
            'o': 'о',
            'p': 'п',
            'q': 'қ',
            'r': 'р',
            's': 'с',
            't': 'т',
            'u': 'у',
            'v': 'в',
            'x': 'х',
            'y': 'й',
            'z': 'з',
            'o‘': 'ў',
            'g‘': 'ғ',
            'sh': 'ш',
            'ch': 'ч',
            'ng': 'нг',
            'ng‘': 'нғ',
            '’': 'ъ',
            # 47-bet qoidasi
            'ye': 'е',
            'yo': 'ё',
            'yu': 'ю',
            'ya': 'я',
            'yo‘': 'йў',

            # 'E': 'Э', # lat_rule1 qoidasi asosida 47-bet
            # 'e': 'э', # lat_rule1 qoidasi asosida 47-bet
        }

        self.lat_nlt = {
            'A': 'A',
            'B': 'B',
            'D': 'D',
            'F': 'F',
            'G': 'G',
            'H': 'H',
            'I': 'I',
            'J': 'J',
            'K': 'K',
            'L': 'L',
            'M': 'M',
            'N': 'N',
            'O': 'O',
            'P': 'P',
            'Q': 'Q',
            'R': 'R',
            'S': 'S',
            'T': 'T',
            'U': 'U',
            'V': 'V',
            'X': 'X',
            'Y': 'Y',
            'Z': 'Z',
            'O‘': 'Ō',
            'G‘': 'Ḡ',
            'SH': 'Ş',
            'Sh': 'Ş',
            'CH': 'Ç',
            'Ch': 'Ç',

            'E': 'E',

            # 'Ng': 'Нг',
            # 47-bet qodiasi
            # 'Ye': 'Е',
            # 'Yo': 'Ё',
            # 'Yu': 'Ю',
            # 'Ya': 'Я',
            # 'Yo‘': 'Йў',
            # 'YO‘': 'ЙЎ',

            'a': 'a',
            'b': 'b',
            'd': 'd',
            'f': 'f',
            'g': 'g',
            'h': 'h',
            'i': 'i',
            'j': 'j',
            'k': 'k',
            'l': 'l',
            'm': 'm',
            'n': 'n',
            'o': 'o',
            'p': 'p',
            'q': 'q',
            'r': 'r',
            's': 's',
            't': 't',
            'u': 'u',
            'v': 'v',
            'x': 'x',
            'y': 'y',
            'z': 'z',
            'o‘': 'ō',
            'g‘': 'ḡ',
            'sh': 'ş',
            'ch': 'ç',
            'e': 'e',

            # 'ng': 'нг',
            # 'ʼ': 'ъ',
            # 47-bet qoidasi
            # 'ye': 'е',
            # 'yo': 'ё',
            # 'yu': 'ю',
            # 'ya': 'я',
            # 'yoʻ': 'йў',
            # 'E': 'Э', # lat_rule1 qoidasi asosida 47-bet
            # 'e': 'э', # lat_rule1 qoidasi asosida 47-bet
        }

        self.nlt_cyr = {
            'A': 'А',
            'B': 'Б',
            'D': 'Д',
            'F': 'Ф',
            'G': 'Г',
            'H': 'Ҳ',
            'I': 'И',
            'J': 'Ж',
            'K': 'К',
            'L': 'Л',
            'M': 'М',
            'N': 'Н',
            'O': 'О',
            'P': 'П',
            'Q': 'Қ',
            'R': 'Р',
            'S': 'С',
            'T': 'Т',
            'U': 'У',
            'V': 'В',
            'X': 'Х',
            'Y': 'Й',
            'Z': 'З',
            'Ō': 'Ў',
            'Ḡ': 'Ғ',
            'Ş': 'Ш',
            'Ç': 'Ч',
            # 'Ng': 'Нг',
            # 47-bet qodiasi
            'YE': 'Е',
            'YO': 'Ё',
            'YU': 'Ю',
            'YA': 'Я',
            'YŌ': 'ЙЎ',

            'Ye': 'Е',
            'Yo': 'Ё',
            'Yu': 'Ю',
            'Ya': 'Я',
            'Yō': 'Йў',

            'a': 'а',
            'b': 'б',
            'd': 'д',
            'f': 'ф',
            'g': 'г',
            'h': 'ҳ',
            'i': 'и',
            'j': 'ж',
            'k': 'к',
            'l': 'л',
            'm': 'м',
            'n': 'н',
            'o': 'о',
            'p': 'п',
            'q': 'қ',
            'r': 'р',
            's': 'с',
            't': 'т',
            'u': 'у',
            'v': 'в',
            'x': 'х',
            'y': 'й',
            'z': 'з',
            'ō': 'ў',
            'ḡ': 'ғ',
            'ş': 'ш',
            'ç': 'ч',
            # 'ng': 'нг',
            '’': 'ъ',
            # 47-bet qoidasi
            'ye': 'е',
            'yo': 'ё',
            'yu': 'ю',
            'ya': 'я',
            'yō': 'йў',

            # 'E': 'Э', # lat_rule1 qoidasi asosida 47-bet
            # 'e': 'э', # lat_rule1 qoidasi asosida 47-bet
        }

        self.nlt_lat = {
            'A': 'A',
            'B': 'B',
            'D': 'D',
            'F': 'F',
            'G': 'G',
            'H': 'H',
            'I': 'I',
            'J': 'J',
            'K': 'K',
            'L': 'L',
            'M': 'M',
            'N': 'N',
            'O': 'O',
            'P': 'P',
            'Q': 'Q',
            'R': 'R',
            'S': 'S',
            'T': 'T',
            'U': 'U',
            'V': 'V',
            'X': 'X',
            'Y': 'Y',
            'Z': 'Z',
            'Ō': 'O‘',
            'Ḡ': 'G‘',
            'Ş': 'Sh',
            'Ç': 'Ch',
            # 'Ng': 'Нг',
            # 47-bet qodiasi
            # 'Ye': 'Е',
            # 'Yo': 'Ё',
            # 'Yu': 'Ю',
            # 'Ya': 'Я',
            # 'Yoʻ': 'Йў',
            # 'YOʻ': 'ЙЎ',

            'a': 'a',
            'b': 'b',
            'd': 'd',
            'f': 'f',
            'g': 'g',
            'h': 'h',
            'i': 'i',
            'j': 'j',
            'k': 'k',
            'l': 'l',
            'm': 'm',
            'n': 'n',
            'o': 'o',
            'p': 'p',
            'q': 'q',
            'r': 'r',
            's': 's',
            't': 't',
            'u': 'u',
            'v': 'v',
            'x': 'x',
            'y': 'y',
            'z': 'z',
            'ō': 'o‘',
            'ḡ': 'g‘',
            'ş': 'sh',
            'ç': 'ch',
            # 'ng': 'нг',
            # 'ʼ': 'ъ',
            # 47-bet qoidasi
            # 'ye': 'е',
            # 'yo': 'ё',
            # 'yu': 'ю',
            # 'ya': 'я',
            # 'yoʻ': 'йў',
            # 'E': 'Э', # lat_rule1 qoidasi asosida 47-bet
            # 'e': 'э', # lat_rule1 qoidasi asosida 47-bet
        }

import os

class UzTransliterator:
    __cmap = {}
    __cyr_vowel = []
    __lat_vowel = []
    __nlt_vowel = []
    __cyr_exwords = {}  # Dict from cyr_exwords.csv  for cyrillic exception words
    __lat_exwords = {}  # Dict from lat_exwords.csv  for latin exception words

    def __init__(self):
        __data = _CharMapping()  # create object from char_mapping class
        self.__cmap['cyr_lat'] = __data.cyr_lat
        self.__cmap['cyr_nlt'] = __data.cyr_nlt
        self.__cmap['lat_cyr'] = __data.lat_cyr
        self.__cmap['lat_nlt'] = __data.lat_nlt
        self.__cmap['nlt_cyr'] = __data.nlt_cyr
        self.__cmap['nlt_lat'] = __data.nlt_lat
        self.__cyr_vowel = __data.cyr_vowel
        self.__lat_vowel = __data.lat_vowel
        self.__nlt_vowel = __data.nlt_vowel

        dirname = os.path.dirname(__file__) + "/"
        cyr_exword_file = os.path.join(dirname + "cyr_exwords.csv")
        lat_exword_file = os.path.join(dirname + "lat_exwords.csv")
        # cyr_exword_file = cyr_exword_file.replace("//", "/")
        # lat_exword_file = lat_exword_file.replace("//", "/")

        # get cyrillic ex words as a dict
        with open(cyr_exword_file, encoding="utf8") as file:
            for line in file:
                x = line.rstrip().split(",", 1)
                self.__cyr_exwords[x[0]] = x[1]
        # get latin ex words as a dict
        with open(lat_exword_file, encoding="utf8") as file:
            for line in file:
                x = line.rstrip().split(",", 1)
                self.__lat_exwords[x[0]] = x[1]

    def __cyr_rule1(self, word: str, i: int):  # 2ta undosh orasida kelgan е harfi e harfi shaklida buladi
        word, i = self.__remove_symbols_starting(word, i)

        e_map1 = {'е': 'e', 'Е': 'E'}
        e_map2 = {'е': 'ye', 'Е': 'Ye'}
        if i == len(word) - 1:  # last char alifbe
            return e_map1[word[i]]

        if i - 1 >= 0 and i + 1 < len(word):
            if word[i - 1] not in self.__cyr_vowel and word[i + 1] not in self.__cyr_vowel and \
                    word[i - 1] not in ['(', '"', '-', '-', '.', ',', '?', '!']:
                return e_map1[word[i]]

        if i - 1 >= 0:  # археолог->arxyeolog xatoni yuqatish uchun
            if word[i - 1] not in self.__cyr_vowel and word[i - 1] not in ['(', '"', '-', '-', '.', ',', '?', '!']:
                return e_map1[word[i]]

        return e_map2[word[i]]

    def __cyr_rule2(self, word: str, i: int):  # 2ta unli orasida kelgan ц harfi ts harfi shaklida o'giriladi
        word, i = self.__remove_symbols_starting(word, i)

        s_map1 = {'ц': 'ts', 'Ц': 'TS' if word[i + 1:i + 2].isupper() else 'Ts'}  # Авто-Цех -> Avto-Tsex
        s_map2 = {'ц': 's', 'Ц': 'S'}
        if word[i + 1:i + 3].lower() == "ех":  # цех is tsex anywhere: йиғув-цехи -> yig‘uv-tsexi
            return s_map1[word[i]]
        if i - 1 >= 0 and i + 1 < len(word):
            if word[i - 1] in self.__cyr_vowel and word[i + 1] in self.__cyr_vowel:
                return s_map1[word[i]]
        return s_map2[word[i]]

    def __cyr_rule3(self, word: str, i: int):  # [е,ё,ю,я] harflari undosh tovushlardan keyin kelganda [e,o,u,a] shaklida o'giriladi, masalan sentabr, istisno holatlar mavjud:samalyot
        word, i = self.__remove_symbols_starting(word, i)

        # surnames keep the y: Авазяров -> Avazyarov, Муҳаммадёрова -> Muhammadyorova
        # also АВАЗЯРОВ, Авазяровлар, Авазяровдай, Авазяров-Каримов: any ending after -ов
        surname = word[:1].isupper() and re.search(r"\w[оеё]в[а-яёўқғҳ]*(?=-|$)", re.sub(r"[^\w-]", "", word).lower())

        y_map1 = {
            'е': 'е', 'Е': 'E',
            'ё': 'o', 'Ё': 'O',
            'ю': 'u', 'Ю': 'U',
            'я': 'a', 'Я': 'A',
        }
        y_map2 = {
            'е': 'yе', 'Е': 'Ye',
            'ё': 'yo', 'Ё': 'Yo',
            'ю': 'yu', 'Ю': 'Yu',
            'я': 'ya', 'Я': 'Ya',
        }

        if i == len(word) - 1:  # last char alifbe->алифбэ->алифбе
            return y_map2[word[i]]

        if i - 1 >= 0 and i != len(word) - 1:
            # print("--",word, i)
            if word[i] in ['ю', 'Ю', 'я', 'Я'] and word[i - 1] in ['л', 'Л', 'н', 'Н']:
                return y_map2[word[i]]
            if word[i] in ['ё', 'Ё'] and word[i - 1] in ['н', 'Н']:
                return y_map2[word[i]]
            if word[i - 1] not in self.__cyr_vowel and not surname:  # bulardan oldingi harf undosh bulsa # word[i - 1] not in ['(', '"', '-', '-', '.', ',', '?', '!']
                return y_map1[word[i]]
        return y_map2[word[i]]

    def __lat_rule1(self, word: str, i: int):  # latin -> kiril # 2ta undosh orasida kelgan е harfi e harfi shaklida buladi
        word, i = self.__remove_symbols_starting(word, i)

        e_map1 = {'e': 'е', 'E': 'Е'}  # latin -> kiril
        e_map2 = {'e': 'э', 'E': 'Э'}  # latin -> kiril

        if i == 0:  # endi -> энди, and the word e alone -> э
            return e_map2[word[i]]
        if i - 1 >= 0 and i + 1 < len(word):
            if not word[i - 1].isalpha(): # endi-endi, bunda 2-endi dan oldin belgi kelgan, энди-енди xatolikda chiqyapti, shuni yuqotish uchun bu kod line
                return e_map2[word[i]]
            if word[i - 1] not in self.__lat_vowel and word[i + 1] not in self.__lat_vowel:
                return e_map1[word[i]]
            if word[i + 1] in self.__lat_vowel:  # arxeolog(lat)->архэолог(cyr)->археолог(cyr)
                return e_map1[word[i]]
        if i == len(word) - 1:  # if e stands in the last character then
            return e_map1[word[i]]

        return e_map2[word[i]]

    def __check_change_date_to_lat(self, cnv_words: list):  # kirill->latin da date larga chiziqcha quyish
        dates = ('yil', 'asr', 'yanvar', 'fevral', 'mart', 'aprel', 'may', 'iyun', 'iyul', 'avgust', 'sentabr', 'oktabr', 'noyabr', 'dekabr') # 'yil'
        for i in range(1, len(cnv_words)):
            if cnv_words[i].lower().startswith(dates) and cnv_words[i - 1].isdigit():
                cnv_words[i] = "\*-" + cnv_words[i]  # "\*-" quyib keyin " \*" ni o'chirib tashaymiz
        # return cnv_words       #list is a mutable object, so it is sent as a refrence to the object

    def __check_change_date_to_cyr(self, cnv_words: list):  # latin->cyril da date larga chiziqcni quymaslik
        dates = ('йил', 'аср', 'январ', 'феврал', 'март', 'апрел', 'май', 'июн', 'июл', 'август', 'сентябр', 'октябр', 'ноябр', 'декабр')

        for i in range(len(cnv_words)):
            if "-" in cnv_words[i]:
                # remove starting symbols
                ni = cnv_words[i].find("-")
                if ni > 0 and ni + 1 < len(cnv_words[i]):
                    if cnv_words[i][ni - 1].isdigit():
                        if cnv_words[i].lower().startswith(dates, ni + 1):
                            cnv_words[i] = cnv_words[i][:ni] + " " + cnv_words[i][ni + 1:]  # chiziqchani uchirbaramiz
        # return cnv_words       #list is a mutable object, so it is sent as a refrence to the object

    def __check_change_second_uppercase(self, cnv_words: list):  # AQSh->AQSH,  (SHamol ->Shamol)
        # twoletters = {'SH': 'Sh', 'CH': 'Ch', 'YE': 'Ye', 'YO': 'Yo', 'YU': 'Yu', 'YA': 'Ya'}
        twoletters_m = {'Sh': 'SH', 'Ch': 'CH', 'Ye': 'YE', 'Yo': 'YO', 'Yu': 'YU', 'Ya': 'YA'}

        for i in range(0, len(cnv_words)):
            for d in twoletters_m:  # key
                if d in cnv_words[i]:
                    ind = cnv_words[i].find(d)
                    # SHamol - > Shamol
                    # cnv_words[i] = cnv_words[i][:ind] + twoletters[cnv_words[i][ind:ind + 2]] + cnv_words[i][ind + 2:]  # SHamol ->Shamol

                    # AQSh -> AQSH
                    # if (ind>0 and cnv_words[i][:ind].isupper()) or (ind<len(cnv_words[i])-1 and cnv_words[i][ind+2:].isupper()):
                    #     cnv_words[i] = cnv_words[i][:ind] + twoletters_m[cnv_words[i][ind:ind + 2]] + cnv_words[i][ind + 2:]

            # ind = 0
            # while ind < len(cnv_words[i]):
            #     print("--", cnv_words[i], cnv_words[i][ind].isalpha())
            #     if not cnv_words[i][ind].isalpha():
            #         ind += 1
            #     else:
            #         break
            #
            # if cnv_words[i][ind:ind + 2] in twoletters and cnv_words[i][ind + 2:].islower():
            #     print("true")
            #     cnv_words[i] = cnv_words[i][:ind] + twoletters[cnv_words[i][ind:ind + 2]] + cnv_words[i][ind + 2:]  # SHamol ->Shamol
        # return cnv_words

    def __remove_symbols_starting(self, word: str, i: int):  # delete starting symbols to correctly convert of (endi  -> (энди
        ni = i  # temp variable
        wordCopy = word # temp variable

        for ind in range(ni):
            if not wordCopy[ind].isalpha():
                i -= 1
                word = word[1:]
            else:
                break
        
        wordCopy = word
        for ind in range(len(wordCopy)-1, i,  -1):
            if not wordCopy[ind].isalpha():
                word = word[:-1]
            else:
                break

        return word, i
        # edn of deleting symbols from start of the word

    @staticmethod
    def __cyr_quotes(text: str):  # "Siti"da -> «Siti»da
        # a quote opens when it stands at the start (also after a BOM), after a space or after ( [ { « — – - : № / = … , ; ",
        # and either no quote is open or a space or bracket is before it and a letter after (a nested or missed one: "MChJ "Sharq"");
        # any other quote closes. "Diqqat:", dedi -> «Diqqat:», dedi; kettim", dedi. "Yana -> kettim», dedi. «Yana
        out, depth = [], 0  # quotes open now
        odd = text.count('"') % 2
        for k, part in enumerate(text.split('"')):
            if k:
                prev = out[-1][-1:]  # '' at the start or right after another quote
                after_open = len(out) > 1 and out[-2] == "«" and not out[-1] and part[:1].isalnum()  # ""Sharq" nashriyoti" -> «Шарқ» нашриёти»
                opens = (prev.isspace() or prev in '([{«—–-:№/=…,;\ufeff') and (not depth or (prev.isspace() or prev in "([{") and part[:1].isalnum() or after_open)
                # with an odd number of quotes one closing quote is missed, so a sign glued before a letter opens: a/"b",
                # but "-"belgisi and "lex.uz/"ga close
                opens = opens or odd and prev in '([{/=' and prev and part[:1].isalnum() and " " in out[-1]
                opens = opens and not (prev.strip() and re.match(r"[\s,;]", part))  # Bilmadim…" dedi -> Билмадим…» деди
                if prev.isdigit() and not depth:  # an inch mark, not a quote: 5" quvur
                    out.append('"')
                else:
                    depth = depth + 1 if opens else max(depth - 1, 0)
                    out.append("«" if opens else "»")
            out.append(part)
            depth = max(depth + part.count("«") - part.count("»"), 0)  # typed «» count too: «Model 5" -> «Модель 5»
        return "".join(out)

    def __check_global_rules(self, word: str):
        # global rule 1: whether Roman number
        w = word.replace('-', '', 1) # XV-XVI -> XVXVI
        if w.isupper():  # check whether token is Roman number {I, V, X, L, C, D, M}
            if 0 not in [c in {'I', 'V', 'X', 'L', 'C', 'D', 'M'} for c in w]:
                return True

        # global rule 2: whether url

        # if word.lower().startswith(("http", "www")):
        #     return True
        url = ('.org', '.com', '.net', 'http', 'www')
        if any(ext in word.lower() for ext in url):
            return True

        return False

    def transliterate(self, text, from_: str = 'cyr', to: str = 'lat'):
        # kirildan lotinga o'tilganda cyr_exwords.csv dagi bazadan foydalanamiz, chunki qoidalarga buysunmaydigan joylari bor
        # lotindan kirilga o'tilganda cyr_exwords.csv dagi bazadan foydalanamiz, chunki bularni qoida bilan chiqarib bo'lmaydi, ц,ь,ъ,я belgilarini qo'yishni iloji yuq

        sc_map = self.__cmap[from_ + '_' + to]  # selected script mapping

        if from_ == "lat":  # latinchadagi o' va g' ni ustilarini bir xilga keltirish
            text = re.sub(r"(?<=[^\W\d_])[`ʻ‘](?=[^\W\d_])", "’", text)  # san`at, sanʻat -> san’at
            if to == "cyr":  # "Siti"da -> «Siti»da, ("Siti") -> («Siti»)
                text = self.__cyr_quotes(text)
            text = text.replace("g'", "g‘")
            text = text.replace("o'", "o‘")
            text = text.replace("g`", "g‘")
            text = text.replace("o`", "o‘")
            text = text.replace("g’", "g‘")
            text = text.replace("o’", "o‘")
            text = text.replace("gʻ", "g‘")
            text = text.replace("oʻ", "o‘")

            text = text.replace("G'", "G‘")
            text = text.replace("O'", "O‘")
            text = text.replace("G`", "G‘")
            text = text.replace("O`", "O‘")
            text = text.replace("G’", "G‘")
            text = text.replace("O’", "O‘")
            text = text.replace("Gʻ", "G‘")
            text = text.replace("Oʻ", "O‘")

            text = text.replace("'", "’")  # boshqa belgilarni ъ ni kodiga utirish
            text = text.replace("ʼ", "’")  # boshqa belgilarni ъ ni kodiga utirish
            # text = text.replace("’", "’")  # boshqa belgilarni ъ ni kodiga utirish

        if from_ == "cyr":
            text = text.replace("«", '"').replace("»", '"')  # «Сити»да -> "Siti"da

        if from_ == "nlt":
            text = text.replace("'", "’")  # boshqa belgilarni ъ ni kodiga utirish
            text = text.replace("ʼ", "’")  # boshqa belgilarni ъ ni kodiga utirish
            # text = text.replace("’", "’")  # boshqa belgilarni ъ ni kodiga utirish

        # tokens = text.split()  # list of words from text
        # tokens = re.split('; |, |\*|\n |-|!|', text) # list of words from text
        tokens = re.findall(r'\S+|\n|\t', text)
        # print(tokens)
        cnv_words = []  # list of converted words
        for word in tokens:
            cnv_word = ""  # converted version of the current word

            if self.__check_global_rules(word):
                cnv_words.append(word)  # add itself to converted words list
                continue  # skip converted process if current word is Roman number

            i = 0
            wl = len(word)
            # found = False
            # search_ex = True
            while i < wl and not word[i].isalpha():  # check token is start by symbols, add it to converted string
                cnv_word += word[i]
                i += 1

            if i < wl:  # a one-letter word like "u" or "(a" is converted too
                for j in range(wl, 2, -1):  # search starting chunk of the string from exword
                    chunk = word[i:j]   # word[i:i+j]
                    # print(i, j, "chunk=", chunk)

                    # latin->kirilda character_mapping qilmasdan oldin, ushbu suzni exwords dan qidirib, topilsa shunga o'giramiz
                    if to == "cyr":  # i==0 bu suzni boshidagi qismini csv dan qidirish
                        if chunk.lower() in self.__cyr_exwords:
                            res = self.__cyr_exwords[chunk.lower()]
                            if chunk != chunk.lower():
                                cnv_word += res.capitalize()
                            else:
                                cnv_word += res
                            # print("cnv="+cnv_word)
                            found = True
                            i = j

                            break
                        # if chunk[0].isalpha() and chunk[-1].isalpha():
                        #     search_ex = False

                    if to in ["lat", "nlt"]:  # i==0 bu suzni boshidagi qismini csv dan qidirish
                        if chunk.lower() in self.__lat_exwords:
                            res = self.__lat_exwords[chunk.lower()]
                            if chunk != chunk.lower():
                                cnv_word += res.capitalize()
                            else:
                                cnv_word += res
                            found = True
                            i = j
                            break
                        # if chunk[0].isalpha() and chunk[-1].isalpha():
                        #     search_ex = False

                while i < wl:
                    found = False
                    # for j in range(wl - i, 0, -1):
                    for j in range(3, 0, -1):   # chunk made from 3 character
                        chunk = word[i:i+j]
                        # print(i, j, "chunk1=", chunk)

                        if chunk in sc_map:
                            cnv_word += sc_map[chunk]
                            # print("cnv2="+cnv_word)
                            found = True
                            i += j
                            break

                    if not found:
                        catch_in_rule = False
                        if from_ == "cyr":
                            if word[i] in ['е', 'Е']:  # cyr_rule1
                                cnv_word += self.__cyr_rule1(word, i)
                                catch_in_rule = True
                            if word[i] in ['ц', 'Ц']:  # cyr_rule2
                                cnv_word += self.__cyr_rule2(word, i)
                                catch_in_rule = True
                            if word[i] in ['Ё', 'Ю', 'Я', 'ё', 'ю', 'я']:  # cyr_rule3 //'Е', 'е',
                                cnv_word += self.__cyr_rule3(word, i)
                                catch_in_rule = True
                        if from_ in ["lat", "nlt"] and to == "cyr":
                            if word[i] in ['e', 'E']:  # lat_rule1
                                cnv_word += self.__lat_rule1(word, i)
                                catch_in_rule = True

                        if not catch_in_rule:
                            cnv_word += word[i]

                        i += 1
            if word.isupper() and re.search(r"[^\W\d_]{2}", word):  # not initials like Ш.А.
                cnv_word = cnv_word.upper()  # ШАРТНОМА -> SHARTNOMA, SAN’AT -> САНЪАТ
            cnv_words.append(cnv_word)

        # a one-letter word is in capitals when up to two words on each side, within its sentence and line, are:
        # МЕН ВА Я -> MEN VA YA, КЕЛ Ё КЕТ -> KEL YO KET, but МЧЖ Ш. Алиев -> MCHJ Sh. Aliyev, Я МЧЖ директориман -> Ya
        def near(k, step):
            found = []
            j = k + step
            while 0 <= j < len(tokens) and len(found) < 2 and tokens[j] != "\n":
                initial = sum(c.isalpha() for c in tokens[j]) == 1  # Б. in Ш. Б. АЛИЕВ does not end a sentence
                if step < 0 and tokens[j][-1] in ".!?" and not initial:  # end of the sentence before
                    break
                if any(c.isalpha() for c in tokens[j]):  # skip — and other signs
                    found.append(tokens[j])
                if step > 0 and tokens[j][-1] in ".!?" and not initial:
                    break
                j += step
            return found
        for k, word in enumerate(tokens):
            if sum(c.isalpha() for c in word) == 1 and word.isupper():
                if re.fullmatch(r"\W*[^\W\d_аеёиоуэюяўАЕЁИОУЭЮЯЎaeiouAEIOU]\.\W*", word):  # a consonant is an initial, its surname decides: Ш. АЛИЕВ, МЧЖ Ш. Алиев, АЛИЕВ Ш.
                    j = k - 1
                    while j >= 0 and re.fullmatch(r"\W*[^\W\d_]\.", tokens[j]):  # skip the other initials: АЛИЕВ Ш. Ч.
                        j -= 1
                    surname_next = k + 1 < len(tokens) and re.fullmatch(r"[А-ЯЁЎҚҒҲ][а-яёўқғҳ]*([оеё]ва?|зода)\W*", tokens[k + 1])  # ТАНЛОВ Ш. Алиев
                    after_surname = j >= 0 and not surname_next and re.search(r"([ОЕЁ]ВА?|ЗОДА)$", tokens[j])  # АЛИЕВ Ш. Мажлис тугади -> ALIYEV SH.
                    around = near(k, 1) if word[-1] == "." and not after_surname else []
                    around = around or near(k, -1)
                else:
                    around = near(k, -1) + (near(k, 1) if word[-1] not in ".!?" else [])
                if around and all(w.isupper() for w in around) and any(re.search(r"[^\W\d_]{2}", w) for w in around):
                    cnv_words[k] = cnv_words[k].upper()

        if to in ["cyr"]:
            self.__check_change_date_to_cyr(cnv_words)  # latin->cyrill o'girilganda sanalar oldiga chiziq o'chiriladi: 2021-yil 10-mart -> 2021 йил 10 март

        if from_ == "cyr" and to in ["lat", "nlt"]:
            self.__check_change_date_to_lat(cnv_words)  # kiril->latin o'girilganda sanalar oldiga chiziqcha qo'yiladi: 2021 йил 10 март -> 2021-yil 10-mart
            self.__check_change_second_uppercase(cnv_words)  # latin va newLatinda Birinchidagi harf katta bulsa SHamol shaklida qaytganda Shamol qilib yuborish uchun

        text = ' '.join(cnv_words)  # return as a list // return cnv_words

        if from_ == "cyr" and to in ["lat", "nlt"]:
            text = text.replace(" \*-", "-")  # date dagi uzgarihslar uchun

        if to == "cyr":
            # a lone apostrophe has no letter to convert it with; next to a number it is a mark: 5 ' 30
            text = re.sub(r"(?<!\d\s)(?<!\S)['`ʻʼ‘’](?!\S)(?!\s\d)", "ъ", text)
            text = re.sub(r"[тТ][сС](?=[еЕ][хХ])", lambda m: "Ц" if m[0][0].isupper() else "ц", text)  # avtotsex -> автоцех

        return text
