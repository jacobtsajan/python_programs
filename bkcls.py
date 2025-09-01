class Book:
    def __init__(self,title = 'none', author = 'none'):
        self.title = title
        self.author = author

    def __str__(self):
        if hasattr (self,'publisher'):
            return f'{self.title} is written by {self.author} and pulished by {self.publisher}'

        else :
            return f'{self.title} is written by {self.author} and has an unknown publisher'

b = Book("the alchemist","paul cole")
print(b)

b.publisher = "harper  collins"
print(b)
