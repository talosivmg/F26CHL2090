class Item:
    def __init__(self, object=None):
        self._object = object
        self._next = None
        self._prev = None

    def object(self):
        return self._object

    def next(self):
        if self._next != None:
            return self._next
        return self

    def prev(self):
        if self._prev != None:
            return self._prev
        return self

    def first(self):
        iter = self
        while True:
            if iter._prev == None:
                break
            iter = iter._prev
        return iter

    def last(self):
        iter = self
        while True:
            if iter._next == None:
                break
            iter = iter._next
        return iter

    def append(self, object):
        if self._object == None:
            self._object = object
            newItem = self
        else:
            last = self.last()
            newItem = Item(object)
            newItem._prev = last
            last._next = newItem
        return newItem

    def prepend(self, object):
        if self._object == None:
            self._object = object
            newItem = self
        else:
            first = self.first()
            newItem = Item(object)
            newItem._next = first
            first._prev = newItem
        return newItem

    def insertAfter(self, object):
        if self._object == None:
            self._object = object
            newItem = self
        else:
            newItem = Item(object)
            if self._next != None:
                newItem._prev = self
                newItem._next = self._next
                self._next._prev = newItem
                self._next = newItem
            else:
                newItem._prev = self
                self._next = newItem
        return newItem

    def insertBefore(self, object):
        if self._object == None:
            self._object = object
            newItem = self
        else:
            newItem = Item(object)
            if self._prev != None:
                newItem._next = self
                newItem._prev = self._prev
                self._prev._next = newItem
                self._prev = newItem
            else:
                newItem._next = self
                self._prev = newItem
        return newItem

    def extract(self):
        rest = None
        if self._prev == None and self._next == None:
            rest = Item()
        else:
            if self._prev == None:
                self._next._prev = None
                rest = self._next
            else:
                if self._next == None:
                    self._prev._next = None
                    rest = self._prev
                else:
                    self._prev._next = self._next
                    self._next._prev = self._prev
                    rest = self._prev
        self._prev = None
        self._next = None
        return rest