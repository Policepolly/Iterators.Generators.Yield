class FlatIterator:

    def __init__(self, list_of_list):
        self.list_of_list = list_of_list

    def __iter__(self):
        self.cursor = 0       # Индекс текущего вложенного списка
        self.total = -1       # Индекс элемента внутри текущего списка (начинаем с -1, как в лекции)
        return self

    def __next__(self):
        self.total += 1
        while self.cursor < len(self.list_of_list) and self.total >= len(self.list_of_list[self.cursor]):
            self.cursor += 1
            self.total = 0

        if self.cursor >= len(self.list_of_list):
            raise StopIteration

        return self.list_of_list[self.cursor][self.total]


def test_1():

    list_of_lists_1 = [
        ['a', 'b', 'c'],
        ['d', 'e', 'f', 'h', False],
        [1, 2, None]
    ]

    for flat_iterator_item, check_item in zip(
            FlatIterator(list_of_lists_1),
            ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]
    ):

        assert flat_iterator_item == check_item

    assert list(FlatIterator(list_of_lists_1)) == ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]


if __name__ == '__main__':
    test_1()