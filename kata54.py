import math


class PaginationHelper:

    def __init__(self, collection, items_per_page):
        self.collection = collection
        self.items_per_page = items_per_page
        self.pages = []

    def item_count(self):
        return len(self.collection)

    def page_count(self):
        count = 0
        for x in range(1, len(self.collection) + 1):
            count += 1
            if count == self.items_per_page:
                self.pages.append(count)
                count = 0
            if count < self.items_per_page and x == len(self.collection) and count != 0:
                self.pages.append(count)
        return len(self.pages)

    def page_item_count(self, page_index):
        try:
            return self.pages[page_index]
        except IndexError:
            return -1

    def page_index(self, item_index):
        t = 0
        for x in range(len(self.pages)):
            t += self.pages[x]
            if item_index <= t:
                return x
        else:
            return -1


helper = PaginationHelper(['a', 'b', 'c', 'd', 'e', 'f'], 4)
print(helper.item_count())
print(helper.page_count())
print(helper.page_item_count(2))
print(helper.page_index(2))
