class FlatIterator:
    def __init__(self, list_of_list):
        self.list_of_list = list_of_list
        self.current_list_idx = 0
        self.current_item_idx = 0

    def __iter__(self):
        return self

    def __next__(self):
        while self.current_list_idx < len(self.list_of_list):
            if self.current_item_idx < len(self.list_of_list[self.current_list_idx]):
                item = self.list_of_list[self.current_list_idx][self.current_item_idx]
                self.current_item_idx += 1
                return item
            self.current_list_idx += 1
            self.current_item_idx = 0
        raise StopIteration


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

    result = list(FlatIterator(list_of_lists_1))
    print(result)
    assert result == ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]


if __name__ == '__main__':
    test_1()
