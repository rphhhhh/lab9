# Лабораторная работа №9, вариант 8. Часть 2: Text_6 «Статист текста»
import re  # для разбиения текста на слова
from collections import Counter  # для подсчёта слов


class TextProcessor:  # класс для обработки текста
    def __init__(self, text: str, name: str = "Text"):  # конструктор
        self.text: str = text  # сам текст
        self.name: str = name  # имя текста

    def __len__(self) -> int:  # длина текста
        return len(self.text)

    def __str__(self) -> str:  # первые 50 символов + «...»
        return self.text[:50] + "..." if len(self.text) > 50 else self.text

    def __getitem__(self, index: int | slice) -> str:  # доступ по индексу
        return self.text[index]

    def __add__(self, other: "TextProcessor") -> "TextProcessor":  # конкатенация двух текстов
        if not isinstance(other, TextProcessor):
            return NotImplemented
        return self.__class__(self.text + other.text, f"{self.name}+{other.name}")  # новый объект

    # ---------- альтернативные конструкторы ----------
    @classmethod
    def from_file(cls, filename: str, encoding: str = "utf-8") -> "TextProcessor":  # из файла
        try:
            with open(filename, "r", encoding=encoding) as f:
                return cls(f.read(), name=filename)  # cls(...), а не имя класса
        except FileNotFoundError:  # если файла нет
            raise FileNotFoundError(f"Файл '{filename}' не найден")

    @classmethod
    def from_string(cls, text: str) -> "TextProcessor":  # из строки
        return cls(text, name="String")

    @classmethod
    def from_words(cls, words: list[str]) -> "TextProcessor":  # из списка слов (для варианта)
        return cls(" ".join(words), name="Words")

    # ---------- методы обработки ----------
    def _words(self) -> list[str]:  # слова в нижнем регистре без знаков препинания
        return re.findall(r"\w+", self.text.lower())

    def word_frequency(self) -> dict[str, int]:  # частотность слов
        return dict(Counter(self._words()))

    def most_common(self, n: int) -> list[tuple[str, int]]:  # n самых частых слов
        return Counter(self._words()).most_common(n)

    def unique_words(self) -> list[str]:  # уникальные слова, порядок сохраняется
        return list(dict.fromkeys(self._words()))

    # ---------- сохранение ----------
    def to_file(self, filename: str, encoding: str = "utf-8", mode: str = "w") -> None:  # запись в файл
        try:
            with open(filename, mode, encoding=encoding) as f:
                f.write(self.text)
        except OSError as e:  # сюда попадает и PermissionError (нет прав на запись)
            print(f"Ошибка при записи в файл '{filename}': {e}")


if __name__ == "__main__":
    with open("input.txt", "w", encoding="utf-8") as f:  # создаём input.txt (5 строк)
        f.write("Привет мир и привет Python.\nМир большой, а Python простой.\n"
                "Привет всем, кто учит Python!\nКаждый день мир становится лучше.\n"
                "Учить Python весело, привет программистам.\n")

    text = TextProcessor.from_file("input.txt")  # загружаем через from_file
    print("Загружен текст:", text, "| длина:", len(text))

    results = {  # подпись -> результат каждого метода
        "Частотность слов": text.word_frequency(),
        "3 самых частых слова": text.most_common(3),
        "Уникальные слова": text.unique_words(),
    }
    for i, (label, value) in enumerate(results.items()):  # выводим и сохраняем каждый результат
        print(f"{label}: {value}")
        TextProcessor.from_string(f"{label}: {value}\n").to_file("output.txt", mode="w" if i == 0 else "a")  # первый с перезаписью
    print("\nРезультаты сохранены в файл output.txt")
