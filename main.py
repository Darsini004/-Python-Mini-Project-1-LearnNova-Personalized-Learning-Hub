from PIL import Image
import webbrowser
import random
import json
import os
courses_list = [
        "Python Programming",
        "Java",
        "C Programming",
        "C++",
        "JavaScript",
        "HTML",
        "CSS",
        "SQL",
        "Data Structures",
        "Algorithms",
        "Machine Learning",
        "Artificial Intelligence",
        "Data Science",
        "Cyber Security",
        "Cloud Computing",
        "UI/UX Design",
        "Android Development",
        "Web Development",
        "Git & GitHub",
        "Soft Skills"
    ]
question_bank = {
    "Python Programming": [
        {
            "question": "Which keyword is used to define a function in Python?",
            "options": ["A) function", "B) def", "C) define", "D) func"],
            "answer": "B"
        },
        {
            "question": "Which symbol is used to write comments in Python?",
            "options": ["A) //", "B) /* */", "C) #", "D) --"],
            "answer": "C"
        },
        {
            "question": "Which data type stores True or False values?",
            "options": ["A) int", "B) str", "C) bool", "D) float"],
            "answer": "C"
        },
        {
            "question": "Which function is used to display output?",
            "options": ["A) show()", "B) print()", "C) display()", "D) output()"],
            "answer": "B"
        },
        {
            "question": "Which function is used to get user input?",
            "options": ["A) get()", "B) read()", "C) input()", "D) scanf()"],
            "answer": "C"
        },
        {
            "question": "Which collection is ordered and mutable?",
            "options": ["A) Tuple", "B) List", "C) Set", "D) Dictionary"],
            "answer": "B"
        },
        {
            "question": "Which operator is used for exponentiation?",
            "options": ["A) ^", "B) **", "C) //", "D) %"],
            "answer": "B"
        },
        {
            "question": "Which loop repeats while a condition is True?",
            "options": ["A) for", "B) do-while", "C) while", "D) repeat"],
            "answer": "C"
        },
        {
            "question": "What is the extension of Python files?",
            "options": ["A) .java", "B) .py", "C) .cpp", "D) .exe"],
            "answer": "B"
        },
        {
            "question": "Which keyword is used to import a module?",
            "options": ["A) include", "B) using", "C) import", "D) module"],
            "answer": "C"
        }
    ],

    "Java": [
        {
            "question": "Java source files have which extension?",
            "options": ["A) .java", "B) .class", "C) .py", "D) .cpp"],
            "answer": "A"
        },
        {
            "question": "Which method is the entry point of a Java program?",
            "options": [
                "A) start()",
                "B) run()",
                "C) public static void main(String[] args)",
                "D) init()"
            ],
            "answer": "C"
        },
        {
            "question": "Which keyword is used to create an object?",
            "options": ["A) create", "B) new", "C) object", "D) class"],
            "answer": "B"
        },
        {
            "question": "Which keyword is used to define a class?",
            "options": ["A) object", "B) define", "C) class", "D) struct"],
            "answer": "C"
        },
        {
            "question": "Java is primarily a ______ language.",
            "options": [
                "A) Procedural",
                "B) Object-Oriented",
                "C) Functional",
                "D) Assembly"
            ],
            "answer": "B"
        },
        {
            "question": "Which operator is used for comparison?",
            "options": ["A) =", "B) ==", "C) :=", "D) =>"],
            "answer": "B"
        },
        {
            "question": "Which package is imported automatically?",
            "options": [
                "A) java.io",
                "B) java.lang",
                "C) java.sql",
                "D) java.net"
            ],
            "answer": "B"
        },
        {
            "question": "Which keyword is used for inheritance?",
            "options": ["A) extends", "B) inherits", "C) implement", "D) using"],
            "answer": "A"
        },
        {
            "question": "Which statement prints output?",
            "options": [
                "A) System.print()",
                "B) Console.write()",
                "C) System.out.println()",
                "D) print()"
            ],
            "answer": "C"
        },
        {
            "question": "Java code is compiled into ______.",
            "options": [
                "A) Machine code",
                "B) Bytecode",
                "C) Assembly",
                "D) Python code"
            ],
            "answer": "B"
        }
    ],

    "C Programming": [
        {
            "question": "Which header file is used for printf()?",
            "options": ["A) math.h", "B) stdio.h", "C) string.h", "D) conio.h"],
            "answer": "B"
        },
        {
            "question": "Which function is the starting point of a C program?",
            "options": ["A) start()", "B) init()", "C) main()", "D) run()"],
            "answer": "C"
        },
        {
            "question": "Which symbol ends a statement in C?",
            "options": ["A) :", "B) ;", "C) .", "D) ,"],
            "answer": "B"
        },
        {
            "question": "Which function is used to read input?",
            "options": ["A) scanf()", "B) input()", "C) cin", "D) gets()"],
            "answer": "A"
        },
        {
            "question": "Which data type stores integer values?",
            "options": ["A) float", "B) char", "C) int", "D) double"],
            "answer": "C"
        },
        {
            "question": "Which operator gives the remainder?",
            "options": ["A) /", "B) %", "C) *", "D) //"],
            "answer": "B"
        },
        {
            "question": "Which loop executes at least once?",
            "options": ["A) for", "B) while", "C) do-while", "D) foreach"],
            "answer": "C"
        },
        {
            "question": "Which keyword declares a constant?",
            "options": ["A) static", "B) final", "C) const", "D) fixed"],
            "answer": "C"
        },
        {
            "question": "Which operator is used for assignment?",
            "options": ["A) ==", "B) =", "C) !=", "D) >="],
            "answer": "B"
        },
        {
            "question": "C is mainly a ______ language.",
            "options": [
                "A) Object-Oriented",
                "B) Procedural",
                "C) Functional",
                "D) Scripting"
            ],
            "answer": "B"
        }
    ],

    "C++": [
        {
            "question": "Which feature makes C++ object-oriented?",
            "options": [
                "A) Classes",
                "B) Arrays",
                "C) Loops",
                "D) Variables"
            ],
            "answer": "A"
        },
        {
            "question": "Which stream is used for output?",
            "options": ["A) cin", "B) cout", "C) scanf", "D) print"],
            "answer": "B"
        },
        {
            "question": "Which stream is used for input?",
            "options": ["A) cout", "B) scanf", "C) cin", "D) input"],
            "answer": "C"
        },
        {
            "question": "Which operator accesses members using pointers?",
            "options": ["A) .", "B) ->", "C) ::", "D) &"],
            "answer": "B"
        },
        {
            "question": "Which keyword creates an object dynamically?",
            "options": ["A) malloc", "B) new", "C) create", "D) object"],
            "answer": "B"
        },
        {
            "question": "Which keyword releases dynamically allocated memory?",
            "options": ["A) remove", "B) delete", "C) free", "D) clear"],
            "answer": "B"
        },
        {
            "question": "Which symbol is used for scope resolution?",
            "options": ["A) ..", "B) ::", "C) ->", "D) ##"],
            "answer": "B"
        },
        {
            "question": "Which keyword is used for inheritance?",
            "options": ["A) inherits", "B) extends", "C) :", "D) using"],
            "answer": "C"
        },
        {
            "question": "C++ supports which programming paradigm?",
            "options": [
                "A) Only Procedural",
                "B) Only Functional",
                "C) Procedural and Object-Oriented",
                "D) None"
            ],
            "answer": "C"
        },
        {
            "question": "Which function is the program entry point?",
            "options": ["A) init()", "B) main()", "C) start()", "D) begin()"],
            "answer": "B"
        }
    ],

    "JavaScript": [
        {
            "question": "JavaScript is mainly used for ______.",
            "options": [
                "A) Database",
                "B) Web Development",
                "C) Operating Systems",
                "D) Networking"
            ],
            "answer": "B"
        },
        {
            "question": "Which keyword declares a variable?",
            "options": ["A) let", "B) dim", "C) var()", "D) declare"],
            "answer": "A"
        },
        {
            "question": "Which function prints to the browser console?",
            "options": [
                "A) print()",
                "B) console.log()",
                "C) echo()",
                "D) write()"
            ],
            "answer": "B"
        },
        {
            "question": "Which company originally developed JavaScript?",
            "options": [
                "A) Microsoft",
                "B) Netscape",
                "C) Google",
                "D) IBM"
            ],
            "answer": "B"
        },
        {
            "question": "Which symbol is used for single-line comments?",
            "options": ["A) #", "B) //", "C) --", "D) **"],
            "answer": "B"
        },
        {
            "question": "Which keyword declares a constant?",
            "options": ["A) static", "B) final", "C) const", "D) fixed"],
            "answer": "C"
        },
        {
            "question": "Which operator checks equality and type?",
            "options": ["A) ==", "B) =", "C) ===", "D) !="],
            "answer": "C"
        },
        {
            "question": "JavaScript code can run inside a ______.",
            "options": [
                "A) Browser",
                "B) Compiler only",
                "C) Database",
                "D) BIOS"
            ],
            "answer": "A"
        },
        {
            "question": "Which keyword defines a function?",
            "options": ["A) func", "B) function", "C) method", "D) define"],
            "answer": "B"
        },
        {
            "question": "Which data type stores true or false values?",
            "options": ["A) Number", "B) Boolean", "C) String", "D) Array"],
            "answer": "B"
        }
    ],
    "HTML": [
        {
            "question": "What does HTML stand for?",
            "options": [
                "A) Hyper Text Markup Language",
                "B) High Text Machine Language",
                "C) Hyperlinks and Text Markup Language",
                "D) Home Tool Markup Language"
            ],
            "answer": "A"
        },
        {
            "question": "Which HTML tag creates a paragraph?",
            "options": [
                "A) <para>",
                "B) <p>",
                "C) <paragraph>",
                "D) <text>"
            ],
            "answer": "B"
        },
        {
            "question": "Which tag is used for the largest heading?",
            "options": [
                "A) <head>",
                "B) <h6>",
                "C) <h1>",
                "D) <heading>"
            ],
            "answer": "C"
        },
        {
            "question": "Which tag inserts a line break?",
            "options": [
                "A) <break>",
                "B) <lb>",
                "C) <br>",
                "D) <newline>"
            ],
            "answer": "C"
        },
        {
            "question": "Which tag creates a hyperlink?",
            "options": [
                "A) <link>",
                "B) <a>",
                "C) <href>",
                "D) <url>"
            ],
            "answer": "B"
        },
        {
            "question": "Which attribute specifies the destination of a hyperlink?",
            "options": [
                "A) src",
                "B) href",
                "C) link",
                "D) target"
            ],
            "answer": "B"
        },
        {
            "question": "Which tag is used to insert an image?",
            "options": [
                "A) <image>",
                "B) <img>",
                "C) <picture>",
                "D) <photo>"
            ],
            "answer": "B"
        },
        {
            "question": "Which tag creates an unordered list?",
            "options": [
                "A) <ol>",
                "B) <list>",
                "C) <ul>",
                "D) <li>"
            ],
            "answer": "C"
        },
        {
            "question": "Which tag defines a table row?",
            "options": [
                "A) <td>",
                "B) <th>",
                "C) <tr>",
                "D) <table>"
            ],
            "answer": "C"
        },
        {
            "question": "Which HTML tag contains the page title?",
            "options": [
                "A) <body>",
                "B) <title>",
                "C) <meta>",
                "D) <head>"
            ],
            "answer": "B"
        }
    ],

    "CSS": [
        {
            "question": "What does CSS stand for?",
            "options": [
                "A) Creative Style Sheets",
                "B) Cascading Style Sheets",
                "C) Computer Style Sheets",
                "D) Colorful Style Sheets"
            ],
            "answer": "B"
        },
        {
            "question": "Which property changes text color?",
            "options": [
                "A) font-color",
                "B) text-color",
                "C) color",
                "D) bgcolor"
            ],
            "answer": "C"
        },
        {
            "question": "Which property changes the background color?",
            "options": [
                "A) bgcolor",
                "B) background-color",
                "C) color",
                "D) background"
            ],
            "answer": "B"
        },
        {
            "question": "Which selector targets all elements?",
            "options": [
                "A) #",
                "B) .",
                "C) *",
                "D) &"
            ],
            "answer": "C"
        },
        {
            "question": "Which property changes text size?",
            "options": [
                "A) font-style",
                "B) font-size",
                "C) text-size",
                "D) size"
            ],
            "answer": "B"
        },
        {
            "question": "Which property makes text bold?",
            "options": [
                "A) font-weight",
                "B) bold",
                "C) text-style",
                "D) font-bold"
            ],
            "answer": "A"
        },
        {
            "question": "Which symbol is used for class selectors?",
            "options": [
                "A) #",
                "B) .",
                "C) *",
                "D) @"
            ],
            "answer": "B"
        },
        {
            "question": "Which symbol is used for ID selectors?",
            "options": [
                "A) .",
                "B) *",
                "C) #",
                "D) @"
            ],
            "answer": "C"
        },
        {
            "question": "Which property adds space inside an element?",
            "options": [
                "A) margin",
                "B) padding",
                "C) border",
                "D) spacing"
            ],
            "answer": "B"
        },
        {
            "question": "Which property adds space outside an element?",
            "options": [
                "A) padding",
                "B) border",
                "C) margin",
                "D) spacing"
            ],
            "answer": "C"
        }
    ],

    "SQL": [
        {
            "question": "What does SQL stand for?",
            "options": [
                "A) Structured Query Language",
                "B) Standard Question Language",
                "C) Simple Query Language",
                "D) Sequential Query Language"
            ],
            "answer": "A"
        },
        {
            "question": "Which SQL statement retrieves data?",
            "options": [
                "A) GET",
                "B) SELECT",
                "C) FETCH",
                "D) SHOW"
            ],
            "answer": "B"
        },
        {
            "question": "Which statement inserts new records?",
            "options": [
                "A) ADD",
                "B) INSERT",
                "C) UPDATE",
                "D) CREATE"
            ],
            "answer": "B"
        },
        {
            "question": "Which clause filters records?",
            "options": [
                "A) ORDER BY",
                "B) GROUP BY",
                "C) WHERE",
                "D) HAVING"
            ],
            "answer": "C"
        },
        {
            "question": "Which statement updates existing records?",
            "options": [
                "A) MODIFY",
                "B) CHANGE",
                "C) UPDATE",
                "D) EDIT"
            ],
            "answer": "C"
        },
        {
            "question": "Which statement removes records?",
            "options": [
                "A) DELETE",
                "B) REMOVE",
                "C) DROP",
                "D) ERASE"
            ],
            "answer": "A"
        },
        {
            "question": "Which command creates a table?",
            "options": [
                "A) NEW TABLE",
                "B) CREATE TABLE",
                "C) MAKE TABLE",
                "D) BUILD TABLE"
            ],
            "answer": "B"
        },
        {
            "question": "Which key uniquely identifies each row?",
            "options": [
                "A) Foreign Key",
                "B) Candidate Key",
                "C) Primary Key",
                "D) Composite Key"
            ],
            "answer": "C"
        },
        {
            "question": "Which clause sorts the result?",
            "options": [
                "A) GROUP BY",
                "B) ORDER BY",
                "C) SORT BY",
                "D) ARRANGE BY"
            ],
            "answer": "B"
        },
        {
            "question": "Which wildcard represents multiple characters?",
            "options": [
                "A) _",
                "B) *",
                "C) %",
                "D) #"
            ],
            "answer": "C"
        }
    ],
    "Data Structures": [
        {
            "question": "Which data structure follows the FIFO principle?",
            "options": ["A) Stack", "B) Queue", "C) Tree", "D) Graph"],
            "answer": "B"
        },
        {
            "question": "Which data structure follows the LIFO principle?",
            "options": ["A) Queue", "B) Stack", "C) Array", "D) Linked List"],
            "answer": "B"
        },
        {
            "question": "Which data structure stores elements in contiguous memory?",
            "options": ["A) Linked List", "B) Array", "C) Tree", "D) Graph"],
            "answer": "B"
        },
        {
            "question": "Which data structure consists of nodes connected by pointers?",
            "options": ["A) Array", "B) Linked List", "C) Stack", "D) Queue"],
            "answer": "B"
        },
        {
            "question": "Which operation adds an element to a stack?",
            "options": ["A) Pop", "B) Insert", "C) Push", "D) Append"],
            "answer": "C"
        },
        {
            "question": "Which operation removes an element from a stack?",
            "options": ["A) Push", "B) Pop", "C) Delete", "D) Remove"],
            "answer": "B"
        },
        {
            "question": "Which operation inserts an element into a queue?",
            "options": ["A) Push", "B) Enqueue", "C) Append", "D) Pop"],
            "answer": "B"
        },
        {
            "question": "Which operation removes an element from a queue?",
            "options": ["A) Pop", "B) Remove", "C) Delete", "D) Dequeue"],
            "answer": "D"
        },
        {
            "question": "Which data structure is used to represent hierarchical data?",
            "options": ["A) Queue", "B) Tree", "C) Array", "D) Stack"],
            "answer": "B"
        },
        {
            "question": "Which data structure is commonly used to represent networks?",
            "options": ["A) Graph", "B) Queue", "C) Stack", "D) Array"],
            "answer": "A"
        }
    ],

    "Algorithms": [
        {
            "question": "What is an algorithm?",
            "options": [
                "A) A programming language",
                "B) A step-by-step procedure to solve a problem",
                "C) A compiler",
                "D) A database"
            ],
            "answer": "B"
        },
        {
            "question": "Which algorithm searches one element at a time?",
            "options": [
                "A) Binary Search",
                "B) Linear Search",
                "C) Quick Sort",
                "D) Merge Sort"
            ],
            "answer": "B"
        },
        {
            "question": "Binary Search works on which type of data?",
            "options": [
                "A) Random",
                "B) Unsorted",
                "C) Sorted",
                "D) Duplicate"
            ],
            "answer": "C"
        },
        {
            "question": "Which sorting algorithm repeatedly swaps adjacent elements?",
            "options": [
                "A) Merge Sort",
                "B) Bubble Sort",
                "C) Quick Sort",
                "D) Heap Sort"
            ],
            "answer": "B"
        },
        {
            "question": "Which sorting algorithm selects the smallest element repeatedly?",
            "options": [
                "A) Selection Sort",
                "B) Bubble Sort",
                "C) Merge Sort",
                "D) Quick Sort"
            ],
            "answer": "A"
        },
        {
            "question": "Which sorting algorithm inserts elements into the correct position?",
            "options": [
                "A) Merge Sort",
                "B) Insertion Sort",
                "C) Heap Sort",
                "D) Bubble Sort"
            ],
            "answer": "B"
        },
        {
            "question": "What is the first step in solving a problem using algorithms?",
            "options": [
                "A) Coding",
                "B) Understanding the problem",
                "C) Testing",
                "D) Compiling"
            ],
            "answer": "B"
        },
        {
            "question": "Which algorithm divides the search space into halves?",
            "options": [
                "A) Linear Search",
                "B) Binary Search",
                "C) Bubble Sort",
                "D) DFS"
            ],
            "answer": "B"
        },
        {
            "question": "Which notation measures algorithm efficiency?",
            "options": [
                "A) Big O",
                "B) XML",
                "C) JSON",
                "D) CSS"
            ],
            "answer": "A"
        },
        {
            "question": "Which phase checks whether an algorithm works correctly?",
            "options": [
                "A) Debugging",
                "B) Testing",
                "C) Coding",
                "D) Compilation"
            ],
            "answer": "B"
        }
    ],

    "Machine Learning": [
        {
            "question": "Machine Learning is a subset of ______.",
            "options": [
                "A) Networking",
                "B) Artificial Intelligence",
                "C) Web Development",
                "D) Operating Systems"
            ],
            "answer": "B"
        },
        {
            "question": "Which type of learning uses labeled data?",
            "options": [
                "A) Unsupervised Learning",
                "B) Reinforcement Learning",
                "C) Supervised Learning",
                "D) Self Learning"
            ],
            "answer": "C"
        },
        {
            "question": "Which type of learning uses unlabeled data?",
            "options": [
                "A) Supervised Learning",
                "B) Unsupervised Learning",
                "C) Reinforcement Learning",
                "D) Deep Learning"
            ],
            "answer": "B"
        },
        {
            "question": "Which library is widely used for Machine Learning in Python?",
            "options": [
                "A) NumPy",
                "B) Scikit-learn",
                "C) Turtle",
                "D) Tkinter"
            ],
            "answer": "B"
        },
        {
            "question": "Which algorithm is commonly used for classification?",
            "options": [
                "A) Linear Regression",
                "B) Decision Tree",
                "C) Bubble Sort",
                "D) DFS"
            ],
            "answer": "B"
        },
        {
            "question": "Which algorithm predicts continuous values?",
            "options": [
                "A) Logistic Regression",
                "B) Linear Regression",
                "C) K-Means",
                "D) Naive Bayes"
            ],
            "answer": "B"
        },
        {
            "question": "Training data is used to ______.",
            "options": [
                "A) Test the model",
                "B) Train the model",
                "C) Deploy the model",
                "D) Delete the model"
            ],
            "answer": "B"
        },
        {
            "question": "Which metric measures classification accuracy?",
            "options": [
                "A) Accuracy",
                "B) Volume",
                "C) Speed",
                "D) Memory"
            ],
            "answer": "A"
        },
        {
            "question": "Which ML technique groups similar data?",
            "options": [
                "A) Classification",
                "B) Clustering",
                "C) Regression",
                "D) Sorting"
            ],
            "answer": "B"
        },
        {
            "question": "Which language is most commonly used for Machine Learning?",
            "options": [
                "A) Python",
                "B) HTML",
                "C) CSS",
                "D) SQL"
            ],
            "answer": "A"
        }
    ],
    "Artificial Intelligence": [
        {
            "question": "Artificial Intelligence enables computers to ______.",
            "options": [
                "A) Think and learn like humans",
                "B) Store only files",
                "C) Design websites",
                "D) Compile programs"
            ],
            "answer": "A"
        },
        {
            "question": "AI is mainly used to ______.",
            "options": [
                "A) Make machines intelligent",
                "B) Replace RAM",
                "C) Increase internet speed",
                "D) Format hard disks"
            ],
            "answer": "A"
        },
        {
            "question": "Which of the following is an AI application?",
            "options": [
                "A) Virtual Assistant",
                "B) Calculator",
                "C) Notepad",
                "D) Paint"
            ],
            "answer": "A"
        },
        {
            "question": "Which field is closely related to AI?",
            "options": [
                "A) Machine Learning",
                "B) HTML",
                "C) CSS",
                "D) Excel"
            ],
            "answer": "A"
        },
        {
            "question": "Which company developed ChatGPT?",
            "options": [
                "A) Google",
                "B) Microsoft",
                "C) OpenAI",
                "D) IBM"
            ],
            "answer": "C"
        },
        {
            "question": "Which AI system understands human language?",
            "options": [
                "A) NLP",
                "B) SQL",
                "C) CSS",
                "D) BIOS"
            ],
            "answer": "A"
        },
        {
            "question": "AI assistants commonly use ______.",
            "options": [
                "A) Natural Language Processing",
                "B) Bubble Sort",
                "C) HTML",
                "D) CSS"
            ],
            "answer": "A"
        },
        {
            "question": "Which is an example of AI in daily life?",
            "options": [
                "A) Voice Assistant",
                "B) USB Drive",
                "C) Keyboard",
                "D) Monitor"
            ],
            "answer": "A"
        },
        {
            "question": "AI can improve through ______.",
            "options": [
                "A) Learning from data",
                "B) Restarting the computer",
                "C) Formatting the disk",
                "D) Installing drivers"
            ],
            "answer": "A"
        },
        {
            "question": "Which programming language is widely used in AI?",
            "options": [
                "A) Python",
                "B) HTML",
                "C) CSS",
                "D) XML"
            ],
            "answer": "A"
        }
    ],

    "Data Science": [
        {
            "question": "Data Science mainly deals with ______.",
            "options": [
                "A) Extracting insights from data",
                "B) Web designing",
                "C) Hardware repair",
                "D) Network cables"
            ],
            "answer": "A"
        },
        {
            "question": "Which language is commonly used in Data Science?",
            "options": [
                "A) Python",
                "B) HTML",
                "C) CSS",
                "D) XML"
            ],
            "answer": "A"
        },
        {
            "question": "Which library is used for data analysis?",
            "options": [
                "A) Pandas",
                "B) Tkinter",
                "C) Turtle",
                "D) Pygame"
            ],
            "answer": "A"
        },
        {
            "question": "Which library is mainly used for numerical computing?",
            "options": [
                "A) NumPy",
                "B) Flask",
                "C) Django",
                "D) Selenium"
            ],
            "answer": "A"
        },
        {
            "question": "Which library is used for plotting graphs?",
            "options": [
                "A) Matplotlib",
                "B) Requests",
                "C) BeautifulSoup",
                "D) OpenCV"
            ],
            "answer": "A"
        },
        {
            "question": "Raw facts collected are called ______.",
            "options": [
                "A) Data",
                "B) Information",
                "C) Knowledge",
                "D) Wisdom"
            ],
            "answer": "A"
        },
        {
            "question": "Cleaning incorrect data is called ______.",
            "options": [
                "A) Data Cleaning",
                "B) Data Mining",
                "C) Coding",
                "D) Encryption"
            ],
            "answer": "A"
        },
        {
            "question": "Which file format is commonly used for datasets?",
            "options": [
                "A) CSV",
                "B) EXE",
                "C) DLL",
                "D) BAT"
            ],
            "answer": "A"
        },
        {
            "question": "Charts help to ______.",
            "options": [
                "A) Visualize data",
                "B) Compile code",
                "C) Design hardware",
                "D) Encrypt files"
            ],
            "answer": "A"
        },
        {
            "question": "Which process finds useful patterns in data?",
            "options": [
                "A) Data Analysis",
                "B) Formatting",
                "C) Compiling",
                "D) Debugging"
            ],
            "answer": "A"
        }
    ],

    "Cyber Security": [
        {
            "question": "Cyber Security protects ______.",
            "options": [
                "A) Computer systems and data",
                "B) Furniture",
                "C) Buildings",
                "D) Vehicles"
            ],
            "answer": "A"
        },
        {
            "question": "A strong password should contain ______.",
            "options": [
                "A) Letters only",
                "B) Numbers only",
                "C) Uppercase, lowercase, numbers and symbols",
                "D) Spaces only"
            ],
            "answer": "C"
        },
        {
            "question": "Which software detects malicious programs?",
            "options": [
                "A) Antivirus",
                "B) Paint",
                "C) Calculator",
                "D) Notepad"
            ],
            "answer": "A"
        },
        {
            "question": "Phishing attacks usually happen through ______.",
            "options": [
                "A) Fake emails",
                "B) USB cables",
                "C) Printers",
                "D) Speakers"
            ],
            "answer": "A"
        },
        {
            "question": "Which device filters network traffic?",
            "options": [
                "A) Firewall",
                "B) Keyboard",
                "C) Mouse",
                "D) Monitor"
            ],
            "answer": "A"
        },
        {
            "question": "Which type of malware locks files for money?",
            "options": [
                "A) Virus",
                "B) Worm",
                "C) Ransomware",
                "D) Trojan"
            ],
            "answer": "C"
        },
        {
            "question": "Two-factor authentication improves ______.",
            "options": [
                "A) Security",
                "B) Speed",
                "C) Storage",
                "D) Graphics"
            ],
            "answer": "A"
        },
        {
            "question": "Which action helps protect personal accounts?",
            "options": [
                "A) Sharing passwords",
                "B) Using strong passwords",
                "C) Ignoring updates",
                "D) Opening unknown links"
            ],
            "answer": "B"
        },
        {
            "question": "HTTPS provides ______.",
            "options": [
                "A) Secure communication",
                "B) Faster typing",
                "C) More storage",
                "D) Better graphics"
            ],
            "answer": "A"
        },
        {
            "question": "Which practice keeps software secure?",
            "options": [
                "A) Regular updates",
                "B) Ignoring patches",
                "C) Sharing accounts",
                "D) Disabling antivirus"
            ],
            "answer": "A"
        }
    ],
    "Cloud Computing": [
        {
            "question": "Cloud Computing provides ______ over the internet.",
            "options": [
                "A) Computing services",
                "B) Only games",
                "C) Printers",
                "D) Keyboards"
            ],
            "answer": "A"
        },
        {
            "question": "Which company provides AWS?",
            "options": [
                "A) Microsoft",
                "B) Google",
                "C) Amazon",
                "D) IBM"
            ],
            "answer": "C"
        },
        {
            "question": "Which cloud model is available to everyone?",
            "options": [
                "A) Private Cloud",
                "B) Public Cloud",
                "C) Hybrid Cloud",
                "D) Community Cloud"
            ],
            "answer": "B"
        },
        {
            "question": "Google Cloud Platform is provided by ______.",
            "options": [
                "A) Apple",
                "B) Google",
                "C) Amazon",
                "D) Oracle"
            ],
            "answer": "B"
        },
        {
            "question": "Microsoft's cloud platform is called ______.",
            "options": [
                "A) Azure",
                "B) AWS",
                "C) GCP",
                "D) DigitalOcean"
            ],
            "answer": "A"
        },
        {
            "question": "Cloud storage allows users to ______.",
            "options": [
                "A) Store files online",
                "B) Format computers",
                "C) Install RAM",
                "D) Replace CPUs"
            ],
            "answer": "A"
        },
        {
            "question": "Which of these is a cloud storage service?",
            "options": [
                "A) Google Drive",
                "B) Paint",
                "C) Notepad",
                "D) VLC"
            ],
            "answer": "A"
        },
        {
            "question": "Cloud Computing mainly reduces ______.",
            "options": [
                "A) Hardware maintenance",
                "B) Internet speed",
                "C) Screen size",
                "D) Keyboard usage"
            ],
            "answer": "A"
        },
        {
            "question": "Which service provides virtual servers?",
            "options": [
                "A) IaaS",
                "B) SaaS",
                "C) DaaS",
                "D) BIOS"
            ],
            "answer": "A"
        },
        {
            "question": "Cloud services can be accessed using ______.",
            "options": [
                "A) Internet",
                "B) Printer",
                "C) Scanner",
                "D) DVD"
            ],
            "answer": "A"
        }
    ],

    "UI/UX Design": [
        {
            "question": "UI stands for ______.",
            "options": [
                "A) User Interface",
                "B) User Internet",
                "C) Universal Interface",
                "D) User Integration"
            ],
            "answer": "A"
        },
        {
            "question": "UX stands for ______.",
            "options": [
                "A) User Experience",
                "B) User Extension",
                "C) Universal Experience",
                "D) User Execution"
            ],
            "answer": "A"
        },
        {
            "question": "Which tool is commonly used for UI design?",
            "options": [
                "A) Figma",
                "B) MS Paint",
                "C) Notepad",
                "D) CMD"
            ],
            "answer": "A"
        },
        {
            "question": "A wireframe is a ______.",
            "options": [
                "A) Basic page layout",
                "B) Database",
                "C) Programming language",
                "D) Compiler"
            ],
            "answer": "A"
        },
        {
            "question": "Good UX mainly focuses on ______.",
            "options": [
                "A) User satisfaction",
                "B) File size",
                "C) CPU speed",
                "D) Network cables"
            ],
            "answer": "A"
        },
        {
            "question": "Which color combination improves readability?",
            "options": [
                "A) High contrast",
                "B) Same colors",
                "C) Transparent text",
                "D) Random colors"
            ],
            "answer": "A"
        },
        {
            "question": "Icons help users by ______.",
            "options": [
                "A) Improving navigation",
                "B) Slowing applications",
                "C) Increasing RAM",
                "D) Encrypting files"
            ],
            "answer": "A"
        },
        {
            "question": "Responsive design means ______.",
            "options": [
                "A) Works on different screen sizes",
                "B) Runs only on desktop",
                "C) Works offline only",
                "D) Uses only dark mode"
            ],
            "answer": "A"
        },
        {
            "question": "Which principle keeps designs simple?",
            "options": [
                "A) Minimalism",
                "B) Complexity",
                "C) Duplication",
                "D) Randomization"
            ],
            "answer": "A"
        },
        {
            "question": "The main goal of UI is ______.",
            "options": [
                "A) Attractive interface",
                "B) Faster internet",
                "C) Better processor",
                "D) More storage"
            ],
            "answer": "A"
        }
    ],

    "Android Development": [
        {
            "question": "Android apps are mainly developed using ______.",
            "options": [
                "A) Java/Kotlin",
                "B) HTML",
                "C) SQL",
                "D) CSS"
            ],
            "answer": "A"
        },
        {
            "question": "Which IDE is officially recommended for Android development?",
            "options": [
                "A) Android Studio",
                "B) VS Code",
                "C) Eclipse",
                "D) Notepad"
            ],
            "answer": "A"
        },
        {
            "question": "Android is developed by ______.",
            "options": [
                "A) Apple",
                "B) Google",
                "C) Microsoft",
                "D) IBM"
            ],
            "answer": "B"
        },
        {
            "question": "Which file contains app information?",
            "options": [
                "A) AndroidManifest.xml",
                "B) index.html",
                "C) style.css",
                "D) app.py"
            ],
            "answer": "A"
        },
        {
            "question": "APK stands for ______.",
            "options": [
                "A) Android Package Kit",
                "B) Android Program Key",
                "C) Application Programming Kit",
                "D) Android Package Key"
            ],
            "answer": "A"
        },
        {
            "question": "Which component represents one screen in Android?",
            "options": [
                "A) Activity",
                "B) Service",
                "C) Broadcast",
                "D) FragmentManager"
            ],
            "answer": "A"
        },
        {
            "question": "Which language is officially preferred by Google for Android?",
            "options": [
                "A) Kotlin",
                "B) C",
                "C) PHP",
                "D) Ruby"
            ],
            "answer": "A"
        },
        {
            "question": "Google Play is used to ______.",
            "options": [
                "A) Download Android apps",
                "B) Write code",
                "C) Design databases",
                "D) Edit videos"
            ],
            "answer": "A"
        },
        {
            "question": "Which emulator is used for testing Android apps?",
            "options": [
                "A) Android Emulator",
                "B) Chrome",
                "C) Firefox",
                "D) VLC"
            ],
            "answer": "A"
        },
        {
            "question": "Android applications run on the ______ operating system.",
            "options": [
                "A) Android",
                "B) Windows",
                "C) Linux Mint",
                "D) macOS"
            ],
            "answer": "A"
        }
    ],
    "Web Development": [
        {
            "question": "Web Development is mainly used to create ______.",
            "options": [
                "A) Websites",
                "B) Databases",
                "C) Operating Systems",
                "D) Games Only"
            ],
            "answer": "A"
        },
        {
            "question": "Which language is used for web page structure?",
            "options": [
                "A) HTML",
                "B) CSS",
                "C) Python",
                "D) SQL"
            ],
            "answer": "A"
        },
        {
            "question": "Which language is used for styling web pages?",
            "options": [
                "A) Java",
                "B) CSS",
                "C) C++",
                "D) SQL"
            ],
            "answer": "B"
        },
        {
            "question": "Which language adds interactivity to web pages?",
            "options": [
                "A) HTML",
                "B) CSS",
                "C) JavaScript",
                "D) SQL"
            ],
            "answer": "C"
        },
        {
            "question": "Which protocol is used to access websites?",
            "options": [
                "A) HTTP",
                "B) FTP",
                "C) SMTP",
                "D) POP3"
            ],
            "answer": "A"
        },
        {
            "question": "A website's homepage is usually named ______.",
            "options": [
                "A) main.html",
                "B) index.html",
                "C) home.css",
                "D) app.js"
            ],
            "answer": "B"
        },
        {
            "question": "Which device stores website files?",
            "options": [
                "A) Server",
                "B) Printer",
                "C) Scanner",
                "D) Keyboard"
            ],
            "answer": "A"
        },
        {
            "question": "Which browser is commonly used to test websites?",
            "options": [
                "A) Google Chrome",
                "B) MS Paint",
                "C) VLC",
                "D) Calculator"
            ],
            "answer": "A"
        },
        {
            "question": "Frontend development mainly focuses on ______.",
            "options": [
                "A) User Interface",
                "B) Database Backup",
                "C) Hardware Repair",
                "D) Networking"
            ],
            "answer": "A"
        },
        {
            "question": "Backend development mainly handles ______.",
            "options": [
                "A) Server-side logic",
                "B) CSS Styling",
                "C) Logo Design",
                "D) Image Editing"
            ],
            "answer": "A"
        }
    ],

    "Git & GitHub": [
        {
            "question": "Git is a ______.",
            "options": [
                "A) Version Control System",
                "B) Programming Language",
                "C) Database",
                "D) Web Browser"
            ],
            "answer": "A"
        },
        {
            "question": "GitHub is mainly used to ______.",
            "options": [
                "A) Host Git repositories",
                "B) Edit Images",
                "C) Browse the Internet",
                "D) Create Databases"
            ],
            "answer": "A"
        },
        {
            "question": "Which command initializes a Git repository?",
            "options": [
                "A) git init",
                "B) git start",
                "C) git new",
                "D) git create"
            ],
            "answer": "A"
        },
        {
            "question": "Which command checks the repository status?",
            "options": [
                "A) git status",
                "B) git check",
                "C) git verify",
                "D) git info"
            ],
            "answer": "A"
        },
        {
            "question": "Which command saves changes locally?",
            "options": [
                "A) git save",
                "B) git commit",
                "C) git upload",
                "D) git send"
            ],
            "answer": "B"
        },
        {
            "question": "Which command uploads changes to GitHub?",
            "options": [
                "A) git push",
                "B) git upload",
                "C) git send",
                "D) git move"
            ],
            "answer": "A"
        },
        {
            "question": "Which command downloads a repository?",
            "options": [
                "A) git clone",
                "B) git copy",
                "C) git get",
                "D) git fetchall"
            ],
            "answer": "A"
        },
        {
            "question": "A repository is a ______.",
            "options": [
                "A) Project folder",
                "B) Compiler",
                "C) Browser",
                "D) Database Table"
            ],
            "answer": "A"
        },
        {
            "question": "Which website is used for Git repositories online?",
            "options": [
                "A) GitHub",
                "B) Gmail",
                "C) YouTube",
                "D) LinkedIn"
            ],
            "answer": "A"
        },
        {
            "question": "Git helps developers ______.",
            "options": [
                "A) Track code changes",
                "B) Increase RAM",
                "C) Design Logos",
                "D) Repair Hardware"
            ],
            "answer": "A"
        }
    ],

    "Soft Skills": [
        {
            "question": "Which skill helps you express ideas clearly?",
            "options": [
                "A) Communication",
                "B) Sleeping",
                "C) Coding",
                "D) Gaming"
            ],
            "answer": "A"
        },
        {
            "question": "Working well with others is called ______.",
            "options": [
                "A) Teamwork",
                "B) Networking",
                "C) Debugging",
                "D) Programming"
            ],
            "answer": "A"
        },
        {
            "question": "Which skill helps complete work on time?",
            "options": [
                "A) Time Management",
                "B) Gaming",
                "C) Drawing",
                "D) Singing"
            ],
            "answer": "A"
        },
        {
            "question": "Listening carefully improves ______.",
            "options": [
                "A) Communication",
                "B) Internet Speed",
                "C) Storage",
                "D) Coding Speed"
            ],
            "answer": "A"
        },
        {
            "question": "A positive attitude helps in ______.",
            "options": [
                "A) Workplace success",
                "B) Computer formatting",
                "C) Hardware repair",
                "D) Database design"
            ],
            "answer": "A"
        },
        {
            "question": "Which skill helps solve challenges effectively?",
            "options": [
                "A) Problem Solving",
                "B) Sleeping",
                "C) Watching TV",
                "D) Scanning"
            ],
            "answer": "A"
        },
        {
            "question": "Being responsible for your work shows ______.",
            "options": [
                "A) Accountability",
                "B) Laziness",
                "C) Carelessness",
                "D) Confusion"
            ],
            "answer": "A"
        },
        {
            "question": "Respecting others improves ______.",
            "options": [
                "A) Teamwork",
                "B) Computer Speed",
                "C) Internet",
                "D) Storage"
            ],
            "answer": "A"
        },
        {
            "question": "Which skill helps adapt to new situations?",
            "options": [
                "A) Adaptability",
                "B) Typing",
                "C) Programming",
                "D) Networking"
            ],
            "answer": "A"
        },
        {
            "question": "Confidence during interviews creates a ______.",
            "options": [
                "A) Good impression",
                "B) Virus",
                "C) Hardware issue",
                "D) Compilation error"
            ],
            "answer": "A"
        }
    ]
}
# ================= WELCOME IMAGE =================
try:
    s = Image.open(r"C:\Users\LENOVO\Downloads\ChatGPT Image Jul 19, 2026, 08_40_31 PM.png")
    s.show()
except:
    print("Welcome Image Not Found")

print("===================================")
print("      LEARN NOVA🎖️")
print("===================================")

# ================= SIGNUP =================

def signup():
    print("\n========== SIGN UP ==========")

    username = input("Create Username : ")
    password = input("Create Password : ")

    if (len(password) >= 8 and
            any(c.isupper() for c in password) and
            any(c.islower() for c in password) and
            any(c.isdigit() for c in password)):

        print("✅ Strong Password")

    else:
        print("❌ Password must contain")
        print("- Minimum 8 characters")
        print("- One uppercase")
        print("- One lowercase")
        print("- One number")
        exit()

    confirm = input("Confirm Password : ")

    if password != confirm:
        print("❌ Passwords do not match")
        exit()

    print("\n✅ Sign Up Successful")

    return username, password


# ================= LOGIN =================

def login(username, password):

    print("\n========== LOGIN ==========")

    u = input("Username : ")
    p = input("Password : ")

    if u == username and p == password:
        print("\n✅ Login Successful")
        student = input("Enter Student Name : ")
        return student

    else:
        print("❌ Invalid Username or Password")
        exit()


# ================= PROFILE =================

def profile(student):

    print("========== PROFILE ==========")

    name = student
    while True:
        try:
            age = int(input("Age : "))
            break
        except ValueError:
            print("Enter valid age.")
    gender = input("Gender : ")
    college = input("College : ")
    department = input("Department : ")
    year = input("Year : ")
    email = input("Email : ")
    phone = input("Phone : ")

    print("\n========== PROFILE DETAILS ==========")

    print("Name       :", name)
    print("Age        :", age)
    print("Gender     :", gender)
    print("College    :", college)
    print("Department :", department)
    print("Year       :", year)
    print("Email      :", email)
    print("Phone      :", phone)

    input("Press Enter to return Dashboard...")
# ===== Course Progress =====

completed = [False] * 20
badges = [False] * len(courses_list)
xp_points = 0
def quiz(course_name):
    questions = question_bank[course_name]
    score = 0

    for q in questions:
        print("\n" + q["question"])

        for option in q["options"]:
            print(option)

        ans = input("Enter Answer (A/B/C/D): ").upper()

        if ans == q["answer"]:
            score += 1

    print(f"\nYour Score: {score}/10")
    return score
# ================= SAVE PROGRESS =================

def save_progress():
    data = {
        "completed": completed,
        "badges": badges,
        "xp_points": xp_points
    }

    with open("progress.json", "w") as file:
        json.dump(data, file, indent=4)


# ================= LOAD PROGRESS =================

def load_progress():
    global completed, badges, xp_points

    if not os.path.exists("progress.json"):
        completed = [False] * len(courses_list)
        badges = [False] * len(courses_list)
        xp_points = 0
        return

    try:
        with open("progress.json", "r") as file:
            data = json.load(file)

            if data is None:
                data = {}

    except (FileNotFoundError, json.JSONDecodeError):
        data = {}

    completed = data.get("completed", [False] * len(courses_list))
    badges = data.get("badges", [False] * len(courses_list))
    xp_points = data.get("xp_points", 0)
def rank():

    if xp_points >= 12000:
        return "🏆 Master"

    elif xp_points >= 8000:
        return "🥇 Expert"

    elif xp_points >= 5000:
        return "🥈 Intermediate"

    elif xp_points >= 2000:
        return "🥉 Beginner"

    else:
        return "🌱 Starter"
def overall_progress():
    completed_count = sum(completed)
    total = len(courses_list)
    return int((completed_count / total) * 100)
# ================= COURSES =================

def courses():
    global xp_points
    print("Courses Module")

    demo_videos = [
        "https://www.youtube.com/watch?v=rfscVS0vtbw",  # Python
        "https://www.youtube.com/watch?v=grEKMHGYyns",  # Java
        "https://www.youtube.com/watch?v=KJgsSFOSQv0",  # C
        "https://www.youtube.com/watch?v=vLnPwxZdW4Y",  # C++
        "https://www.youtube.com/watch?v=W6NZfCO5SIk",  # JavaScript
        "https://www.youtube.com/watch?v=pQN-pnXPaVg",  # HTML
        "https://www.youtube.com/watch?v=1Rs2ND1ryYc",  # CSS
        "https://www.youtube.com/watch?v=HXV3zeQKqGY",  # SQL
        "https://www.youtube.com/watch?v=RBSGKlAvoiM",  # Data Structures
        "https://www.youtube.com/watch?v=8hly31xKli0",  # Algorithms
        "https://www.youtube.com/watch?v=GwIo3gDZCVQ",  # Machine Learning
        "https://www.youtube.com/watch?v=JMUxmLyrhSk",  # AI
        "https://www.youtube.com/watch?v=X3paOmcrTjQ",  # Data Science
        "https://www.youtube.com/watch?v=inWWhr5tnEA",  # CyberSecurity
        "https://www.youtube.com/watch?v=2LaAJq1lB1Q",  # Cloud
        "https://www.youtube.com/watch?v=c9Wg6Cb_YlU",  # UI/UX
        "https://www.youtube.com/watch?v=fis26HvvDII",  # Android
        "https://www.youtube.com/watch?v=916GWv2Qs08",  # Web Development
        "https://www.youtube.com/watch?v=RGOj5yH7evk",  # Git & GitHub
        "https://www.youtube.com/watch?v=KmOAznOQX-g"  # Soft Skills
    ]

    def courses_menu():
        global xp_points

        while True:

            print("\n========== COURSES ==========")

            for i, course in enumerate(courses_list, start=1):
                print(f"{i}. {course}")

            print("21. Back")

            try:
                choice = int(input("Select Course: "))
            except ValueError:
                print("❌ Enter numbers only.")
                continue

            if choice == 21:
                break

            elif 1 <= choice <= 20:
                while True:
                    print(f"\n===== {courses_list[choice - 1]} =====")
                    print("1. ▶ Demo Video")
                    print("2. 📝 Take Quiz")
                    print("3. 🏅 View Badge")
                    print("4. 🎓 Certificate")
                    print("5. Back")
                    option = int(input("Enter Choice: "))
                    if option == 1:
                        webbrowser.open(demo_videos[choice - 1])
                    elif option == 2:
                        score = quiz(courses_list[choice - 1])
                        if score >= 7:
                            completed[choice - 1] = True
                            badges[choice - 1] = True
                            xp_points += 100
                            save_progress()
                            print("\n🎉 Congratulations!")
                            print("🏅 Badge Earned")
                        else:
                            print("Try Again")
                    elif option == 3:
                        print("\n====== MY BADGE ======")
                        if badges[choice - 1]:
                            print("🏅 Badge Earned")
                        else:
                            print("No Badge Earned Yet")
                    elif option == 4:
                        if badges[choice - 1]:
                            generate_certificate(student, courses_list[choice - 1])
                        else:
                            print("Complete the quiz first.")
                    elif option == 5:
                        break
                    else:
                        print("Invalid Choice")

            else:
                print("Invalid Course Number")
    courses_menu()

    input("Press Enter to return Dashboard...")


# ================= PROGRESS =================

def progress():

    print("\n===== MY PROGRESS =====\n")

    for i in range(len(courses_list)):
        status = "Completed" if completed[i] else "Not Completed"
        print(f"{courses_list[i]} : {status}")

    input("Press Enter to return Dashboard.....")

# ================= BADGES =================

def view_badges():

    print("\nBadges Page Coming Soon...")

    input("\nPress Enter...")

from PIL import Image, ImageDraw, ImageFont
from datetime import datetime

def generate_certificate(student_name, course_name):

    width = 1200
    height = 800

    img = Image.new("RGB", (width, height), "white")

    draw = ImageDraw.Draw(img)

    try:
        title_font = ImageFont.truetype("arial.ttf", 55)
        text_font = ImageFont.truetype("arial.ttf", 35)
    except:
        title_font = ImageFont.load_default()
        text_font = ImageFont.load_default()

    draw.text((350,70),
              "CERTIFICATE OF COMPLETION",
              fill="navy",
              font=title_font)

    draw.text((130,180),
              "This Certificate is Presented To",
              fill="black",
              font=text_font)

    draw.text((350,260),
              student_name,
              fill="red",
              font=title_font)

    draw.text((120,360),
              f"For Successfully Completing the course:",
              fill="black",
              font=text_font)

    draw.text((350,430),
              course_name,
              fill="green",
              font=title_font)

    date = datetime.now().strftime("%d-%m-%Y")

    draw.text((120,650),
              f"Date : {date}",
              fill="black",
              font=text_font)

    draw.text((900,650),
              "Authorized Signature",
              fill="black",
              font=text_font)

    filename = f"{student_name}_{course_name}.png"

    img.save(filename)

    print("\n🎉 Certificate Generated Successfully")
    print("Saved as :", filename)

# ================= MAIN PROGRAM =================

username, password = signup()

student = login(username, password)
load_progress()

# ================= DASHBOARD =================

while True:

    try:
        img = Image.open(r"C:\Users\LENOVO\Downloads\ChatGPT Image Jul 21, 2026, 09_27_26 PM.png")
        img.show()
    except:
        pass

    print("================================")
    print(" PERSONALIZED LEARNING HUB")
    print("================================")
    print("Student :", student)
    print("XP Points :", xp_points)
    print("Rank :", rank())
    print("Overall Progress :", overall_progress(), "%")
    print("================================")

    print("1. 👤 Profile")
    print("2. 📚 Courses")
    print("3. 📈 Progress")
    print("4. 🚪 Logout")

    try:
        choice = int(input("\nEnter Choice : "))

    except ValueError:
        print("Enter Numbers Only")
        continue

    if choice == 1:
        profile(student)

    elif choice == 2:
        courses()

    elif choice == 3:
        progress()

    elif choice == 4:
        print("\nLogged Out Successfully")
        print("Thank You for using Personalized Learning Hub ❤️")
        break

    else:
        print("Invalid Choice")
