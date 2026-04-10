from librarydb import create_book, add_borrowed, get_books


while True:
    print("""\033[32m
=============================================================

        Serviço de Gerenciamento de Biblioteca Python

=============================================================
    \033[0m""".strip())

    esc = int(input("Digite 1 para criar um livro, digite 2 para marcar um livro como emprestado, digite 3 para consultar os livros disponiveis ou digite 4 para sair\n"))

    if esc == 1:
        book_id = create_book(str(input("Digite o nome do livro:   ")))
        print("Book created. Id:", book_id)
    elif esc == 2:
        book_id = int(input("Escolha o id do livro."))
        add_borrowed(book_id, True)
        print("Livro emprestado!")
    elif esc == 3:
        books = get_books()
        print("\n=== BOOK LIST ===\n")
        for book in books:
            print(f"[{book[0]}] {book[1]}")
        print("\n=================\n")
    elif esc == 4:
        quit()