class DynArray:
    def __init__(self, *kwargs):
        if len(kwargs) == 0:
            self.arr = [None]*2
            self.last_index = 0
        else:
            kwargs = list(kwargs)
            self.arr = kwargs + len(kwargs)*[None]
            self.last_index = len(kwargs)

    def check_capacity(self):
        if self.last_index >= len(self.arr):
            self.arr += len(self.arr)*[None]
    
    def validate_value(self, value):
        return type(value) == type(self.arr[self.last_index-1])

    def append(self, value):
        if self.validate_value(value):
            self.check_capacity()
            self.arr[self.last_index] = value
            self.last_index += 1
        else:
            print('Value type doesnt validate array type')

    def get(self, index):
        if index < self.last_index:
            return self.arr[index]
        else:
            print('Index is out of range')

    def set(self, index, value):
        if self.validate_value(value):
            if index < self.last_index:
                self.arr[index] = value
            else:
                print('Index is out of range')
        else:
            print('Value type doesnt validate array type')

    def insert(self, index, value):
        if self.validate_value(value):
            if index < self.last_index:
                self.check_capacity()
                for x in range(self.last_index, index, -1):
                    self.arr[x] = self.arr[x-1]
                self.arr[index] = value
                self.last_index += 1
            else:
                print('Index is out of range')
        else:
            print('Value type doesnt validate array type')

    def remove_at(self, index):
        if index < self.last_index:
            self.check_capacity()
            for i in range(index, len(self.arr)-1):
                self.arr[i] = self.arr[i+1]
            self.last_index -= 1
        else:
            print('Index is out of range')

    def size(self):
        return self.last_index

    def capacity(self):
        return len(self.arr)
    
    def __str__(self):
        return f'{self.arr}'

# Dinar = DynArray(1,2,2,3,4)
# print(type(Dinar.elems))

# Стратегия: 