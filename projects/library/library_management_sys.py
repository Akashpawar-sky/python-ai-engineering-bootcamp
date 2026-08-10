'''
Author : Akash Pawar
Sprint:07
Mini Project:Library management system
desc:using List,tuples,function,loops operation perform

'''




from re import IGNORECASE


books_store=[]

def show_books():
  for i in books_store :
       print(i)
   

def remove_book(book_name):
    books_store.remove(book_name)
    print("book removed successfully")

def search_book(book_name):
 for book in books_store :
     if book==book_name :
         print(book_name," is present")
     else :
         print(book_name, "is Not present")   

def add_book(book_name):
 books_store.append(book_name)
 print("Book Added to library.")
    

while True :
    chioce_of_action = int(input("Enter Your Choice's number of Action:\n1.Add Book\n2.Remove Book\n3.Show Books\n4.Search Books\n5.Exit\n"))
    if chioce_of_action==1 :
          add_book(input("Enter Book Name to Add: "))

    elif chioce_of_action==2 :    
         remove_book(input("Enter Book Name to remove :"))

    elif  chioce_of_action==3:
         show_books()
    elif chioce_of_action ==4:
         search_book(input("Enter the book Name for search : "))
    elif chioce_of_action==5:
         break     
    else :
         print("Invalid Option !!")

         
                 