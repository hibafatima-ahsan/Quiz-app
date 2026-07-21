 # ==========================================
# File: quiz_data.py
# Description:
# Contains all quiz questions organized
# by categories.
# ==========================================

from question import Question

quiz_sections = {

    "Python Basics": [

        Question(
            "1. Who developed Python?",
            [
                "Dennis Ritchie",
                "James Gosling",
                "Guido van Rossum",
                "Bjarne Stroustrup"
            ],
            "C",
            "Python was created by Guido van Rossum and first released in 1991."
        ),

        Question(
            "2. Which keyword is used to define a function in Python?",
            [
                "func",
                "define",
                "def",
                "function"
            ],
            "C",
            "The 'def' keyword is used to create functions."
        ),

        Question(
            "3. Which symbol is used for comments in Python?",
            [
                "//",
                "/* */",
                "#",
                "--"
            ],
            "C",
            "Python uses the '#' symbol for single-line comments."
        ),

        Question(
            "4. Which of the following is a mutable data type?",
            [
                "Tuple",
                "String",
                "List",
                "Integer"
            ],
            "C",
            "Lists are mutable, meaning their contents can be changed."
        ),

        Question(
            "5. What is the output of print(type(5))?",
            [
                "<class 'str'>",
                "<class 'int'>",
                "<class 'float'>",
                "<class 'bool'>"
            ],
            "B",
            "The number 5 is an integer."
        ),

        Question(
            "6. Which operator is used for exponentiation?",
            [
                "^",
                "**",
                "//",
                "%"
            ],
            "B",
            "The '**' operator raises a number to a power."
        ),

        Question(
            "7. Which function is used to take input from the user?",
            [
                "print()",
                "scan()",
                "input()",
                "read()"
            ],
            "C",
            "The input() function reads input from the keyboard."
        ),

        Question(
            "8. What is the output of len('Python')?",
            [
                "5",
                "6",
                "7",
                "8"
            ],
            "B",
            "The word 'Python' contains 6 characters."
        ),

        Question(
            "9. Which loop is used when the number of iterations is known?",
            [
                "while",
                "repeat",
                "for",
                "do-while"
            ],
            "C",
            "The for loop is commonly used when the number of iterations is known."
        ),

        Question(
            "10. Which data type stores True or False values?",
            [
                "String",
                "Integer",
                "Boolean",
                "Float"
            ],
            "C",
            "Boolean values are either True or False."
        )

      ],

    "OOP": [

        Question(
            "11. What is Object-Oriented Programming (OOP)?",
            [
                "A programming paradigm based on objects and classes",
                "A database management system",
                "A web development framework",
                "An operating system"
            ],
            "A",
            "OOP organizes programs using classes and objects."
        ),

        Question(
            "12. What is a class?",
            [
                "An object",
                "A blueprint for creating objects",
                "A function",
                "A variable"
            ],
            "B",
            "A class defines the properties and behaviors of objects."
        ),

        Question(
            "13. What is an object?",
            [
                "A function",
                "A variable",
                "An instance of a class",
                "A loop"
            ],
            "C",
            "An object is created from a class."
        ),

        Question(
            "14. Which method is automatically called when an object is created?",
            [
                "__main__()",
                "__init__()",
                "__start__()",
                "__create__()"
            ],
            "B",
            "The constructor __init__() initializes object attributes."
        ),

        Question(
            "15. What does the 'self' keyword represent?",
            [
                "The class itself",
                "The current object",
                "A global variable",
                "The parent class"
            ],
            "B",
            "The self parameter refers to the current object instance."
        ),

        Question(
            "16. Which OOP concept allows one class to inherit properties from another?",
            [
                "Encapsulation",
                "Inheritance",
                "Polymorphism",
                "Abstraction"
            ],
            "B",
            "Inheritance promotes code reuse by extending existing classes."
        ),

        Question(
            "17. Which OOP principle hides internal implementation details?",
            [
                "Inheritance",
                "Polymorphism",
                "Abstraction",
                "Recursion"
            ],
            "C",
            "Abstraction hides unnecessary implementation details from the user."
        ),

        Question(
            "18. Which OOP concept binds data and methods together?",
            [
                "Encapsulation",
                "Inheritance",
                "Recursion",
                "Iteration"
            ],
            "A",
            "Encapsulation combines data and methods into a single unit."
        ),

        Question(
            "19. What is polymorphism?",
            [
                "Using one interface with different implementations",
                "Creating multiple variables",
                "Writing nested loops",
                "Creating multiple files"
            ],
            "A",
            "Polymorphism allows the same method name to behave differently."
        ),

        Question(
            "20. Which keyword is used to create a class in Python?",
            [
                "object",
                "class",
                "define",
                "struct"
            ],
            "B",
            "The 'class' keyword defines a new class."
        )

    ],

    "Data Structures": [

        Question(
            "21. Which data structure follows the LIFO principle?",
            [
                "Queue",
                "Stack",
                "Linked List",
                "Tree"
            ],
            "B",
            "A Stack follows Last In, First Out (LIFO)."
        ),

        Question(
            "22. Which data structure follows the FIFO principle?",
            [
                "Stack",
                "Queue",
                "Tree",
                "Graph"
            ],
            "B",
            "A Queue follows First In, First Out (FIFO)."
        ),

        Question(
            "23. Which data structure stores data in key-value pairs?",
            [
                "List",
                "Tuple",
                "Dictionary",
                "Set"
            ],
            "C",
            "A Dictionary stores data as key-value pairs."
        ),

        Question(
            "24. Which data structure does NOT allow duplicate values?",
            [
                "List",
                "Dictionary",
                "Tuple",
                "Set"
            ],
            "D",
            "A Set stores only unique elements."
        ),

        Question(
            "25. Which operation adds an element to the top of a stack?",
            [
                "Pop",
                "Push",
                "Insert",
                "Append"
            ],
            "B",
            "Push adds an element to the top of the stack."
        ),

        Question(
            "26. Which operation removes an element from a stack?",
            [
                "Delete",
                "Remove",
                "Pop",
                "Shift"
            ],
            "C",
            "Pop removes the top element from the stack."
        ),

        Question(
            "27. Which data structure is best for hierarchical data?",
            [
                "Tree",
                "Queue",
                "Stack",
                "Array"
            ],
            "A",
            "Trees represent hierarchical relationships."
        ),

        Question(
            "28. Which data structure is used to represent networks like social media?",
            [
                "Stack",
                "Queue",
                "Graph",
                "Tuple"
            ],
            "C",
            "Graphs represent relationships between connected nodes."
        ),

        Question(
            "29. Which data structure allows fast lookup using keys?",
            [
                "Dictionary",
                "Array",
                "Stack",
                "Queue"
            ],
            "A",
            "Dictionaries provide efficient key-based lookup."
        ),

        Question(
            "30. Which data structure can grow and shrink dynamically in Python?",
            [
                "List",
                "Tuple",
                "Integer",
                "Float"
            ],
            "A",
            "Lists are mutable and can change size dynamically."
        )

    ]
}