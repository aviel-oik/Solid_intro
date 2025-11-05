class Save_To_File:

    @staticmethod
    def save_content(book):
        file = open('book.txt', 'w')
        file.write(book.content)
        file.close()

