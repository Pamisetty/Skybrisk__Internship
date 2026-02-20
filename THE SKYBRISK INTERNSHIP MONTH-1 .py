#!/usr/bin/env python
# coding: utf-8

# In[ ]:


===================================>    WEEK:-1

##### Introduction to python

1. python is a powerful and general purpose programming  language  developed by the "Guido van rossum (1989)".
2. Guido van rossum developed python programming language at mathematical research institute called "CWI". CWI is located in Netherlands.
3. Guido van rossum make it available python language to the public in 1991.
4. using python we can implement the following thhings:
    1. GUI applications.
    2. Web application development.
    3.Data analytics.
    4. Task automation.
    5. Gaming/animation application development and so on....
5. python is a dynamically typed language.
6.Python language is simple and easy to learn.


# In[ ]:


##1. Input and Output in Python:-

#------> In python, input and output are used to take data from the user and display results.

#======> INPUT IN PYTHON:-
       
        
# input/output:- In python, input and output are used to take data from the user and display results.
    
# 1.Input in python:- Python uses the input() function to take input from the user.
### Note:- input() always returns a "string". 

## 2. Output in python:-
    #python uses the print() function to display output.


# In[ ]:


### Python variables:-
    ## 1. variables are cointainers for storing data values.
    ## 2.python has no command for declaring a variable.
    ## 3.we can store, reuse and manipulate data
===============================================================================================================================    
    
### Data type:-
    ## 1.Data type is a classification that specifies the kind of value a variable can hold.
    ## 2.python has in-built data types.
    
    
#### Operators:-

### An operator is a symbol that represents an operations that may be "performed on one or more operands".

Types of operators:-
    
    1. Arithmetic Operators
    2.Relational  Operators
    3.Bitwise Operators
    4. Logical Operators
    5.Assignment Operators.
 ======================================================================================================

##Conditional Statements:-
    ----> Conditional statements are used to make decisions in  a program.
    ----> They allow the program to execute different code based on True or False conditions.
    ----> Python uses:- 1. if 
                        2.if -else 
                        3.if-elif-else
i. if statement:- Executes code only if the condition is true.
ii.if-else:- Executes one block if condition is true, otherwise another block.
iii.if-elif-else:- Used when you have multiple conditions.

=================================================================================================

####LOOPS:-
    Loops are used to repeat a block of code multiple times.
    python mainly has:
                   1. for loop
                   2. while loop

                
1. for loop:-used to iterate over a sequence(list,tuple,string,range etc)'
2. while loop:-Runs as long as the condition is "True".'



# In[9]:


s=input("enter your name")
print(s)


# In[2]:


age=int(input("enter your age"))
price=float(input("enter price"))
print(age)
print(price)


# In[3]:


print("hello")

a=10
b=20
print(a,b)


# In[4]:


x=10
print(x)


# In[5]:


name="Alice"
print(name)


a,b,c=1,2,3
print(a,b,c)


# In[8]:


x=10
y=3.14
z=2+3j
print(x,y,z)

###2.Text type:-
name="python"
print(name)

##3.Boolean type:-
is_active=True
print(type(is_active))

## 4.Sequence Types:-

f=["apple","banana"]        ###list
print(f)


c=("orange","blue")        ### tuple
print(c)

a={1,2,3}                  #### set
print(a)


a={"name": "anu",          ### dict    
x=10
if x>5:
    print("x is greater than 5")
    "age" : 23
  
  
  }
print(a)


# In[9]:


##### if Statement:-

x=10
if x>5:
    print("x is greater than 5")


# In[14]:


### if-else statement:-

x=10
if x>20:
    print("greater than 5")
else:
    print("less than or equal to 20")


# In[15]:


### if-elif-else statement:-

marks=85
if marks>=90:
    print("Grade A")
elif marks>=75:
    print("Grade B")
elif marks>=50:
    print("Grade C")
else:
    print("Fail")


# In[16]:


### Nested if----> An if inside another if

num=10
if num>0:
    if num%2==0:
        print("positive even number")


# In[19]:


### Using logical operator:-
age=25
if age>18 and age<60:
    print("working age")


# In[25]:


## for loop

n=5
for i in range(n):
    print(i)

### Example with list:-
f=["apple","mango"]
for f in fruits:
    print(f
    
    


# In[26]:


###while loop:-

i=1
while i<=5:
    print(i)
    i+=1
    


# In[28]:


### Break Statement:-

for i in range(10):
    if i==5:
        break
    print(i)


# In[29]:


#### Continue statement:-

for i in range(5):
    if i==2:
        continue
    print(i)
    


# In[30]:


### Nested loop:

for i in range(3):
    for j in range(2):
        print(i,j)
        


# In[37]:


### Write a basic programs 
   ## 1. Temperature converter
   ## 2. Calculator

print("Temperature Converter")
print("1.celsius to fahrenheit")
print("2.fahrenheit to celsius")
output=int(input("enter your output(1 or 2):"))
if output==1:
    c=float(input("enter temperature in celsius:"))
    f=(c*9/5)+32
    print("temperature in fahrenheit:",f)
elif output==2:
    f=float(input("enter temperature in fahrenheit:"))
    c=(f-32)*5/9
    print("temperature in celsius:",c)
else:
    print("invalid")
    


# In[40]:


## 2. Calculator:-

print("select operation")
print("1.Addition")
print("2.subtraction")
print("3.multiplication")
print("4.division")
print("5.floor division")
output=int(input("enter your output(1/2/3/4/5):"))

n1=float(input("enter 1st number:"))
n2=float(input("enter 2nd number:"))
if output ==1:
    print("result=", n1+n2)
elif output ==2:
    print("result=",n1-n2)
elif output ==3:
    print("result=",n1*n2)
elif output ==4:
    print("result=",n1/n2)
elif output ==2:
    print("result=",n1//n2)
else:
    print("invalid")
    


# In[41]:


n=int(input("enter the no of days:"))
temperatures=[]
for i in range(n):
    temp=float(input("enter temperature for day{i+1}:"))
    temperatures.append(temp)
total=sum(temperatures)
average=total/n
print("temperatures:",temperatures)
print("average temperature:", average)


# In[ ]:


Create a basic data processing script (example:- calculating the average temperature)

---> A basic data processing script in python is a small program.
            Takes some data----->process it----->produce useful result.
    

    
n=int(input("enter the no of days:"))
temperatures=[]
for i in range(n):
    temp=float(input("enter temperature for day{i+1}:"))
    temperatures.append(temp)
total=sum(temperatures)
average=total/n
print("temperatures:",temperatures)
print("average temperature:", average)


========> How does it works:-

    1. user enter number of days.
    2.program stores temperatures in a list.
    3.sum() adds all values
    4.dividing by n gives the average.


# In[ ]:





# In[ ]:


###########################################  WEEK-2 ######################

## 1. LIST (Mutable):-
In python, a list is a built in data type used to store multiple values in a single variable.
It is ordered, changeable and allows duplicates.


### 2.TUPLE(Immutable):-
Tuple is a collection of items i.e.,
     ordered
     Immutable
     duplicates are allowed.

### 3. SETS (Mutable):-
A set is a collection of "unique","unordered" elements.

### Dictionaries or dict:-
A dictionary stores data in key-value pairs.
      key:value
        
###### FUNCTIONS:-

Python functions are a block of statements that does a specific task.
A function is a block of usable code that runs only when it is "called".
Why we use functions:-
    i.code reusability.
    ii. modularity
    iii.readability
    iv.maintainability.
    
    
=======> Defining a function:-
1.We can define a function in python, using the "def keyword".
2.A function might take "input" in the form of "parameters".
### Syntax:-
   def function_name(parameters):
    ## statements
    Function return


======> Function Arguments:-
    1.Arguments are the values passed inside the parameters of the function.
    2.A function can have any number of arguments separated by comma.
### Syntax:-
      def function_name(parameters)
      # body of the function
      return expression


=====> Types of Arguments:-
    
a) Python supports various types of arguments that can be passed at the time of the function call.


1.Default Arguments:- A default argument is a parameter that assumes a default value if a value is not provided in the function call for that argument.
*******************

2.Keyword Arguments:- In Keyword arguments values are passed by explictly specifying the parameter names. So the order does not matter.
*******************

3.Positional Arguments:- In positional arguments, values are assigned to parameters based on their order in the function call.
**********************

4.Arbitary Arguments:- In python, Arbitary keyword arguments, "*args and **kargs" can pass a variable number of arguments to a function using special symbols. 
********************
There are two special symbols:

 1. *args in Python (Non-Keyword Arguments)
 2. **kwargs in Python (Keyword Arguments)
    
    
    
====> Return statement in function:- The return statement ends a function and sends a value back to the caller. It can return any data type, multiple values (packed into a tuple), or None if no value is given.
    *******************************
##### Syntax:

           return [expression]



****************************************************************************************************************************


=======> LAMBDA FUNCTIONS:-
        -------------------
1.A lambda function is a small,anonymous function written in one line.

#### Syntax:-
    lambda arguments:expressions
    
*****************************************************************************************************************************

=======> RECURSION IN PYTHON:-
         ---------------------
1.Recursion is "when a function calls itself to solve a smaller version of the same problem".
2.Every recursive function must have:
    a)Base case:-Stops the recursion.
    b)Recursive case:- The function calling itself.
**************************************************************************************************************************

======>LIST COMPREHENSION:-
       *******************
1.List comprehension is a short and clean way to create lists from existing iterables like lists,tuples,strings,ranges etc.

#### syntax:-
 new_list=[expression for item in iterable if condition]
    
***********************************************************************************************************************



    


# In[3]:


#### Work with data structures and write functions for data transformations (e.g., sum of squares, filtering)
   
def sum_of_squares(numbers):
   total=0
   for n in numbers:
       total+=n*n
   return total
nums=[2,4,6,8,10]
print(sum_of_squares(nums))





def filter_even(numbers):
   result=[]
   for n in numbers:
       if n%2==0:
           result.append(n)
   return result
nums=[21,22,23,42,98,77]
print(filter_even(nums))


# In[9]:


######## Write a script for data cleaning (e.g., remove duplicates, filter data).

def clean_and_filter(data): ### remove duplicates
    data=list(set(data))
    cleaned=[]  #### remove invalid values(none,negative,non-numbers)
    for item in data:
        if isinstance(item,(int,float)) and item>=0:
            cleaned.append(item)
    filtered=[]  ### Filter: keep only values>10
    for item in cleaned:
        if item>10:
            filtered.append(item)
    return filtered
numbers=[5,15,20,25,20,-3,"a",30,12,23,37]
result=clean_and_filter(numbers)
print("cleaned & filter data:",result)


Explaination:-
    
    set(data)     :- Removes duplicates
    isinstance()  :- Keeps only numbers
    item>=10      :- Removes negatives
    item>10       :- Filters the data
        


# In[ ]:





# In[ ]:


########################################## WEEK -3 ########################


# In[ ]:


=======> NUMPYS AND PANDAS :-
         *****************


# In[ ]:


Numpy:- 
    1.Numpy is a core python library for numerical computing,built for handling large arrays and matrices efficiently.
    
a) ndarray object: Stores homogeneous data in n-dimensional arrays for fast processing.
==================
b)Vectorized operations: Perform element-wise calculations without explicit loops.
===================
c)Broadcasting: Apply operations across arrays of different shapes.
===============
d)Linear algebra functions: Matrix multiplication, inversion, eigenvalues, etc.
==========================
e)Statistical tools: Mean, median, standard deviation, and more.
====================
f)Fourier transforms: Fast computation for signal and image processing.
====================
g)Integration with other libraries: Works seamlessly with Pandas, SciPy, and scikit-learn.
==================================   


=>Numpy Fundamentals:-
----------------------         
** Numpy provides efficient numerical computing with feautres like "array manipulation","mathematical operations","linera algebra" and"random number generations".
a) Array Manipulation:-create and reshape arrays.
    np.array
    reshape()
    
b) Mathematical functions:-perform element wise operations.
    np.add()
    np.multiply()
    
c) Linear Algebra:- perform matrix operations.
    np.dot()
    np.linalg.inv()
    
d) Random number generation:- generates random data.
    np.random.rand()
    np.random.randint()

    
=====>Important Facts :
    -----------------

1.NumPy arrays are homogeneous, meaning all elements must be the same type, allowing efficient computation.
2.Vectorized operations in NumPy can be 10 to 100 times faster than equivalent Python loops.




get_ipython().set_next_input('====> What is NumPy Used for');get_ipython().run_line_magic('pinfo', 'for')

--->With NumPy, you can perform a wide range of numerical operations, including:

1.Creating and manipulating arrays.
2.Performing element-wise and matrix operations.
3.Generating random numbers and statistical calculations.
4.Conducting linear algebra operations.
5.Working with Fourier transformations.
6.Handling missing values efficiently in datasets.


get_ipython().set_next_input('=====> Why Learn NumPy');get_ipython().run_line_magic('pinfo', 'NumPy')

1.NumPy speeds up math operations like addition and multiplication on large groups of numbers compared to regular Python..
2.It’s good for handling large lists of numbers (arrays), so you don’t have to write complicated loops.
3.It gives ready-to-use functions for statistics, algebra and random numbers.
4.Libraries like Pandas, SciPy, TensorFlow and many others are built on top of NumPy.
5.NumPy uses less memory and stores data more efficiently, which matters when working with lots of data.

====> Installing Numpy in python:-

1.pip install numpy

Once installed, import the library with the alias "np".

2. import numpy as np.

    
    


# In[49]:


####using np.array:-

import numpy as np

a1=np.array([1,2,3])   ##1D array
a2=np.array([[1,2],[3,4]])   ##2D array
a3=np.array([[[1, 2], [3, 4]],    # 3D array
               [[5, 6], [7, 8]]])
print(a1)
print(a2)
print(a3)


# In[50]:


### Using numpy functions

import numpy as np

a0 = np.zeros((3, 3))
a1  = np.ones((2, 2))
a2  = np.arange(0, 20, 2)

print(a0)
print(a1)
print(a2)


# In[52]:


#### numpy array indexing:-

import numpy as np

a1 = np.array([10, 20, 30, 40, 50])
print(a1[3])      # single element
print(a1[-4])     # negative indexing

a2 = np.array([[1, 2, 3],
               [4, 5, 6],
               [7, 8, 9]])
print(a2[2, 2])   # row 2, column 2


# In[56]:


###numpy array slicing:-

import numpy as np

a = np.array([[1, 2, 3],
              [4, 5, 6]])

print(a[0:1])      # row slice
print(a[1, :])     # row 1, all columns


# In[1]:




##### 1.Perform operations with Numpy.

import numpy as np
a = np.array([10, 20, 30, 40])   ##### Basic Operations
b = np.array([1, 2, 3, 4])
print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(a//b)


# In[3]:


###  Unary Operations:-

a1 = np.array([-2, -1, 0, 1, 2])
print(np.abs(a1))    # Absolute values
print(np.sqrt(a))   # square root


# In[4]:


#####  Aggregations:-

b1=np.array([4,8,11,20,18])

print(np.sum(b1))
print(np.mean(b1))
print(np.max(b1))
print(np.min(b1))


# In[5]:


###### Indexing & Slicing:-

c1=np.array([2,4,6,9,7,3])
print(c1[2])    #### index of 2nd element
print(c1[2:5])  #### Slicing


# In[ ]:


====> Numpy Special Functions:-
    
1.np.zeros():-Creates an array filled with zeros.
2.np.ones():- Creates ana array filled ones.
3.np.full():-Creates an array filled with a specified value.
4.np.arange():-Creates an array with values that are evenly spaced within a given range.
5.np.linspace():-Creates an array with values that are evenly spaced over a specified interval.
    


# In[10]:


## Zeros:-

import numpy as np
a0=np.zeros((2,3))
print(a0)

### Ones:-

import numpy as np
a1=np.ones((4,3))
print(a1)

### full:-

import numpy as np
af=np.full((4,3),5)
print(af)


### np.arange()

import numpy as np
ar=np.arange(0,20,3)
print(ar)


### np.linspace():-

import numpy as np
al=np.linspace(0,1,5)
print(al)


# In[12]:


##====> Numpy Arithmetic Operations:-
    
##1.Addition:-np.add()

import numpy as np
a=np.array([5,2,3,4])
b=np.array([3,9,8,7])
res=np.add(a,b)
print(res)

##2.Subtraction:-np.subtract()

res=np.subtract(a,b)
print(res)

###3.Multiplication:-np.multiply()

res=np.multiply(a,b)
print(res)

##4.DivEsion:-np.divide()
    
res=np.divide(a,b)
print(res)

##5.Exponentiation:-np.power()
    
res=np.power(a,b)
print(res)

##6.Modulus:-np.mod()
    
res=np.mod(a,b)
print(res)


# In[ ]:


===> BROADCASTING:-

1. In simple terms, Broadcasting allows numpy to perform operations on arrays of differentt shapes without using loops.
2.It automatically"Stretches" the smaller array to match the larger one.

get_ipython().set_next_input('**** Why Broadcasting is useful');get_ipython().run_line_magic('pinfo', 'useful')

1.Faster than loops.
2.Less memory usage.
3.Clean and simple code.


# In[13]:


import numpy as np
a=np.array([1,2,3,4,5])
b=5
print(a+b)


Explaination:- 1.Here b is a single value
               2.Numpy treats like[5,5,5]
               3.Then adds element wise


# In[14]:


## Example with 2D and 1D array:-

a=np.array([[1,2,3],
           [4,5,6]])
b=np.array([10,20,30])
print(a+b)


# In[ ]:


############# PANDAS ###########

1.Pandas(stands for python data analysis) is an open source software library designed for data manipulation and analysis.
2.Revolves around two primary data structures 1.series(1D) and 2.DataFrame(2D).
3.Built on top of Numpy, Efficiently manages large datasets,offering tools for data cleaning,transformation and analysis.


====> Pandas Basic Operations:-
    
--->Pandas simplifies data handling by enabling efficient preprocessing,cleaning,transformation and visualization.
1.Data Preprocessing:-Handle missing data.
2.Data Cleaning:-Remove duplicates and fix inconsistencies.
3.Data Transformation:-Filter,sort and modify data.
4.Data Visualization:-Represent data graphically.


# In[25]:


#====>Data Structures in Pandas:-
    
### 1.Pandas Series:-
###================
#i.A pandas series is one dimensional labeled array capable of holding data of any type(integer,string,float,python objects etc).
#ii.The axis labels are collectively called "indexes".
#iii.Series is created by loading the datasets from existing storage which can be a SQL database, a csv file (or) an Excel file.

import pandas as pd
import numpy as np
s=pd.Series()
print(s)
data=np.array(['H','E','M','A'])
s=pd.Series(data)
print(s)


#### 2.Pandas DataFrame:-

#i.Pandas DataFrame is a two dimensional data structure with labeled axes(rows and columns).
#ii.It is created by loading the datasets from existing storage wich can be a SQL database,a CSV file (or) an Excel file.
#iii.It can be created from lists,dictionaries,a list of dictionaries.

import pandas as pd
df=pd.DataFrame()
print(df)
list=['python','is','a','programming','language']
df=pd.DataFrame(list)
print(df)


# In[ ]:


====>operation in Pandas : 
    1. Loading data: 
        import pandas as pd
        df= pd.read_csv("data.csv")
        print(df.head())
        
    2.Viewing and exploring the data :
        print(df.info())
        
    3. Handling missing data : 
        print(df.isnull().sum())
        df=df.fillna(0)
        
    4.selecting and filerting data : 
        ages=df[df["age"]>25]
        print(ages)
        
    5.adding and removing coumns :
        df['total']=df['a']+df['b']
        print(df.head())
        
    
        


# In[6]:


### MANIPULATE DATASETS WITH PANDAS:-

import pandas as pd
d=pd.read_csv("C:\\Users\\hemalucky\\Downloads\\archive (7)\\StudentPerformanceFactors.csv")  ### Load dataset
df=pd.DataFrame(d)
print(d)


# In[9]:


print(df.head())


# In[10]:


#### View dataset info:-

print(df.shape)  ### rows, columns


# In[11]:


print(df.columns)    # column names


# In[12]:


print(df.info())     # data types


# In[13]:


print(df.describe()) # statistics


# In[14]:


df["Sleep_Hours"]  ### selecting a single column


# In[16]:


df[["Previous_Scores","Peer_Influence","Gender"]]   #### multiple columns


# In[20]:


### Row by Index

df.iloc[0]       # first row


# In[19]:


df.iloc[1:4]     # slice rows


# In[21]:


#### Row by Condition

df[df["Exam_Score"] > 80]


# In[22]:


### Sort data:-

df.sort_values(by="Exam_Score", ascending=False)


# In[27]:


#### Handle Missing Values

df.isnull().sum()
df["Exam_Score"].fillna(df["Exam_Score"].mean(), inplace=False)


# In[50]:


import pandas as pd
import numpy as np

data = {
    "ID":[1,2,3,4,5,6,5,7,8,9],
    "Student": ["Asha", "Ravi", "Meena", "Kiran", "Ravi","Raj","Manas","Hema","Manas","Dimple"],
    "Subject": ["Science", "Science", "Science", "Science", "Science","Science","Science","Science","Science","Science"],
    "Marks": [85, 95, 90, 88, 85,75,65,78,96,90],
    "Age":[24,25,21,20,18,25,25,22,25,26]
}

df = pd.DataFrame(data)
print("Original Data:")
print(df)


# In[47]:


### CHECK FOR MISSING VALUES:-

print("\nMissing values:")
print(df.isnull().sum())


# In[51]:


##### Remove Missing Values:-

df_clean = df.dropna()
print("\nAfter removing missing values:")
print(df_clean)


# In[52]:


#### Remove Duplicates:-
df_clean = df_clean.drop_duplicates()
print("\nAfter removing duplicates:")
print(df_clean)


# In[53]:


#### Calculate Average Marks:-

average = df_clean["Marks"].mean()
print("\nAverage Marks:", average)


# In[54]:


#### Group and Aggregate (Average per Student):-
avg_per_student = df_clean.groupby("Student")["Marks"].mean()
print("\nAverage Marks per Student:")
print(avg_per_student)


# In[5]:



import pandas as pd
d=pd.read_csv("C:\\Users\\hemalucky\\Downloads\\archive (8)\\Chocolate Sales (2).csv")  ### Load dataset
df=pd.DataFrame(d)
print(d)


# In[6]:


print(df.head())


# In[7]:


print(df.shape)


# In[8]:


print(df.columns)


# In[9]:


print(df.info())


# In[10]:


print(df.describe())


# In[11]:


df["Country"]


# In[13]:


df[["Product","Amount","Boxes Shipped"]]


# In[14]:


df.iloc[1]


# In[15]:


df.iloc[2:5]


# In[18]:


df[df["Boxes Shipped"]>100]


# In[21]:


## Sorting the data:-


df.sort_values(by="Boxes Shipped", ascending=True)


# In[ ]:





# In[ ]:


########## WEEK4:- MATPLOTLIB AND SEABORN ###################


# In[ ]:


===>MATPLOTLIB:-
 
1.Matplotlib is a widely used Python library for creating static, interactive and animated visualizations from data. 
2.It provides flexible and customizable plotting functions that help in understanding data patterns, trends and relationships effectively.
3.It offers a variety of plotting functionalities, including line plots, bar charts, histograms, scatter plots and 3D visualizations. 

===>Matplotlib Pyplot:-
1.The pyplot module is a collection of functions that make matplotlib work like MATLAB,providing a simple interface for creating plots.


# In[4]:


### Basic matplotlib pyplot:-

import matplotlib.pyplot as plt

x = [0, 2, 4, 6, 8]
y = [0, 4, 16, 36, 64]

fig, ax = plt.subplots()  
ax.plot(x, y, marker='o', label="Data Points")

ax.set_title("Basic Components of Matplotlib Figure")
ax.set_xlabel("X-Axis") 
ax.set_ylabel("Y-Axis")  

plt.show()


# In[ ]:


====>Steps to Use Pyplot:-
    
i.Import Matplotlib: Start by importing matplotlib.pyplot as plt.
ii.Create Data: Prepare your data in the form of lists or arrays.
iii.Plot Data: Use plt.plot() to create the plot.
iv.Customize Plot: Add titles, labels and other elements using methods like plt.title(), plt.xlabel() and plt.ylabel().
v.Display Plot: Use plt.show() to display the plot.


# In[2]:


###########################   LINE CHART #######################

import matplotlib.pyplot as plt
import numpy as np

x = np.array([1, 2, 3, 4])   
y = x * 2                

plt.plot(x, y)
plt.show()


# In[3]:


#### Using Markers in Line Plots:-

import matplotlib.pyplot as plt
import numpy as np

x = np.array([11, 12, 13, 14, 15])
y = [3, 6, 9, 12, 15]

plt.plot(x, y, marker='o', linestyle='-', label='Data Points')
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.title("Line Plot with Markers")
plt.legend()
plt.show()


# In[4]:


######################################### BAR CHART ##########################

import matplotlib.pyplot as plt
import numpy as np

fruits = ['Apples', 'Bananas', 'Cherries', 'Dates']
sales = [400, 350, 300, 450]

plt.bar(fruits, sales)
plt.title('Fruit Sales')
plt.xlabel('Fruits')
plt.ylabel('Sales')
plt.show()


# In[5]:


#### Customizing the bar colors:-


import matplotlib.pyplot as plt
import numpy as np

fruits = ['Apples', 'Bananas', 'Cherries', 'Dates']
sales = [400, 350, 300, 450]

plt.bar(fruits, sales, color='green')
plt.title('Fruit Sales')
plt.xlabel('Fruits')
plt.ylabel('Sales')
plt.show()


# In[9]:


######################### SCATTER PLOT  ############################

import matplotlib.pyplot as plt
import numpy as np

x = np.array([12, 45, 7, 32, 89, 54, 23, 67, 14, 91])
y = np.array([99, 31, 72, 56, 19, 88, 43, 61, 35, 77])

plt.scatter(x, y)
plt.title("Basic Scatter Plot")
plt.xlabel("X Values")
plt.ylabel("Y Values")
plt.grid()
plt.show()


# In[4]:


###### Scatterplot using dataset:-

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df=pd.read_csv(r"C:\Users\hemalucky\Downloads\archive (1) (1)\StudentPerformanceFactors.csv")

print(df.head())


# In[8]:


import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd

sns.set(style='whitegrid')

# Load dataset
df = pd.read_csv(r"C:\Users\hemalucky\Downloads\archive (1) (1)\StudentPerformanceFactors.csv")

# Check column names (important!)
print(df.columns)

# Scatter plot
sns.scatterplot(x='Sleep_Hours', y='Exam_Score', data=df)
plt.title("Student Performance vs Sleep Hours")
plt.show()


# In[ ]:





# In[12]:


############################ HISTOGRAM #########################

import matplotlib.pyplot as plt
import numpy as np

# Generate random data for the histogram
data = np.random.randn(1000)

# Plotting a basic histogram
plt.hist(data, bins=40, color='green', edgecolor='black')

# Adding labels and title
plt.xlabel('Values')
plt.ylabel('Frequency')
plt.title('Basic Histogram')

# Display the plot
plt.show()


# In[1]:


######################## PIE CHART ###############

# Import libraries
from matplotlib import pyplot as plt
import numpy as np


# Creating dataset
cars = ['AUDI', 'BMW', 'FORD',
        'TESLA', 'JAGUAR', 'MERCEDES']

data = [23, 17, 35, 29, 12, 41]

# Creating plot
fig = plt.figure(figsize=(10, 7))
plt.pie(data, labels=cars)

# show plot
plt.show()


# In[1]:


######################### 3D PLOT ##############################

import matplotlib.pyplot as plt

fig = plt.figure()
ax = plt.axes(projection='3d')
plt.show()


# In[ ]:


################################## SEABORN #############################


# In[ ]:


=====>SEABORN:-
    
i.Seaborn is a Python library built on top of Matplotlib that focuses on statistical data visualization.
ii.It provides high-level functions, built-in themes, and automatic handling of datasets, allowing users to create informative and visually appealing plots with minimal code.
iii.Seaborn is widely used for exploring trends, relationships and distributions in data.
iv.Seaborn emphasizes visualization as an essential part of data analysis.
v.Its dataset-oriented APIs allow switching between different plot types for the same variables.
vi.Helps in understanding patterns, trends and relationships within the data.


# In[ ]:


=====>Different Categories of plot in Seaborn:-
    
1.Plots are basically used for visualizing the relationship between variables.
2.Those variables can be either completely numerical or a category like a group, class, or division. 
3.Seaborn divides the plot into the below categories:
    i.Relational plots: This plot is used to understand the relation between two variables.
    ii.Categorical plots: This plot deals with categorical variables and how they can be visualized.
    iii.Distribution plots: This plot is used for examining univariate and bivariate distributions
    iv.Regression plots: The regression plots in Seaborn are primarily intended to add a visual guide that helps to emphasize patterns in a dataset during exploratory data analyses.
    v.Matrix plots: A matrix plot is an array of scatterplots.
    vi.Multi-plot grids: It is a useful approach to draw multiple instances of the same plot on different subsets of the dataset.
        
    


# In[6]:


######## 1. LINE PLOT:-

import seaborn as sns
import matplotlib.pyplot as plt

sns.set(style="dark")
fmri = sns.load_dataset("fmri")

sns.lineplot(x="timepoint",
             y="signal",
             hue="region",
             style="event",
             data=fmri)
plt.show()


# In[7]:


########### Lmplot:


import seaborn as sns

sns.set(style="ticks")

df = sns.load_dataset("anscombe")
sns.lmplot(x="x", y="y", data=df)


# In[1]:


######### LINE PLOT:-

import seaborn as sns
import matplotlib.pyplot as plt

sns.set(style="dark")
fmri = sns.load_dataset("fmri")

sns.lineplot(x="timepoint",
             y="signal",
             hue="region",
             style="event",
             data=fmri)
plt.show()


# In[1]:


############ Strip plot:-

import matplotlib.pyplot as plt
import seaborn as sns

x = ['sun', 'mon', 'fri', 'sat', 'tue', 'wed', 'thu']
y = [5, 6.7, 4, 6, 2, 4.9, 1.8]

ax = sns.stripplot(x=x, y=y)
ax.set(xlabel='Days', ylabel='Amount Spent')
plt.title('Daily Spending (Custom Data)')
plt.show()


# In[2]:


########## BAR PLOT:-

tips = sns.load_dataset("tips")
sns.barplot(x="sex", y="total_bill", data=tips, palette="plasma")
plt.title("Average Total Bill by Gender")
plt.show()


# In[2]:


# importing the required library
import seaborn as sns
import matplotlib.pyplot as plt

# read a titanic.csv file
# from seaborn library
df = sns.load_dataset('titanic')

# class v / s fare barplot 
sns.barplot(x = 'class', y = 'fare', data = df)

# Show the plot
plt.show()


# In[4]:


#### BAR PLOT USING DATASET:-

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df=pd.read_csv(r"C:\Users\hemalucky\Downloads\archive (1) (1)\StudentPerformanceFactors.csv")

print(df.head())


sns. barplot(x='Hours_Studied',y='Sleep_Hours',data=df)
plt.show()


# In[11]:


######## countplot() :-

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df=pd.read_csv(r"C:\Users\hemalucky\Downloads\archive (1) (1)\StudentPerformanceFactors.csv")



sns. countplot(x='Hours_Studied',data=df)
plt.show()


# In[10]:


#### COUNT PLOT:-

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df=pd.read_csv(r"C:\Users\hemalucky\Downloads\archive (1) (1)\StudentPerformanceFactors.csv")
sns. countplot(x='Gender',data=df,palette = "Set2")
plt.show()











# In[13]:


####### BOX PLOT:-


import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df=pd.read_csv(r"C:\Users\hemalucky\Downloads\archive (1) (1)\StudentPerformanceFactors.csv")
sns. boxplot(x='Hours_Studied',y='Exam_Score',data=df)
plt.show()


# In[16]:


##### VIOLIN PLOT:-

import seaborn 
seaborn.set(style='whitegrid')
df=pd.read_csv(r"C:\Users\hemalucky\Downloads\archive (1) (1)\StudentPerformanceFactors.csv")
seaborn. violinplot(x='Physical_Activity',y='Exam_Score',data=df)


# In[17]:


###### STRIP PLOT:-

import seaborn 
import matplotlib.pyplot as plt
seaborn.set(style='whitegrid')
df=pd.read_csv(r"C:\Users\hemalucky\Downloads\archive (1) (1)\StudentPerformanceFactors.csv")
seaborn. stripplot(x='Physical_Activity',y='Exam_Score',data=df)
plt.show()


# In[24]:


##### SWARM PLOT:-

import seaborn 

seaborn.set(style='whitegrid')
df=pd.read_csv(r"C:\Users\hemalucky\Downloads\archive (1) (1)\StudentPerformanceFactors.csv")
seaborn.swarmplot(x='Hours_Studied',y='Exam_Score',data=df)


# In[27]:


####### FACTOR PLOT:-


import pandas as pd
import matplotlib.pyplot as plt
import seaborn  as sns
df=pd.read_csv(r"C:\Users\hemalucky\Downloads\archive (1) (1)\StudentPerformanceFactors.csv")
seaborn.factorplot(x='Hours_Studied',y='Exam_Score',data=df)
plt.show()


# In[38]:


### HISTOGRAM:-

import numpy as np
import pandas as pd
import seaborn as sns


df = pd.read_csv(r"C:\Users\hemalucky\Downloads\archive (1) (1)\StudentPerformanceFactors.csv")

sns.histplot(data=df, x='Exam_Score', y='Sleep_Hours',kde=True)


# In[40]:


####### KDE(Kernel Density Estimate):-

import pandas as pd
import seaborn as sb
import numpy as np
from matplotlib import pyplot as plt
get_ipython().run_line_magic('matplotlib', 'inline')


# data x and y axis for seaborn
x= np.random.randn(250)
y = np.random.randn(250)

# Kde for x var
sns.kdeplot(x)


# In[41]:


sns.kdeplot(y)


# In[46]:


sns.kdeplot(x, shade = True)


# In[44]:


sns.kdeplot(x, shade = True , color = "Green")


# In[47]:


sns.kdeplot(x,y)


# In[51]:


#### HEATMAP:-

import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

# Generating a 5x5 matrix of random numbers
data = np.random.randint(1, 100, (5, 5))

sns.heatmap(data)
plt.show()


# In[52]:


### Representing heatmap by using vmin and vmax:-

import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

data = np.random.randint(1, 100, (10, 10))

sns.heatmap(data, vmin=20, vmax=70)
plt.show()


# In[56]:


####### Using The cmap parameter:-

import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

data = np.random.randint(1, 100, (10, 15))

sns.heatmap(data, cmap='tab20')
plt.show()


# In[57]:


### Using center parameter:-

import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

data = np.random.randint(1, 100, (15, 10))

sns.heatmap(data, cmap='coolwarm', center=50)
plt.show()


# In[58]:


import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

data = np.random.randint(1, 100, (15, 10))

sns.heatmap(data, cmap='RdBu', center=50)
plt.show()


# In[60]:


######## Correlation Heatmap for StudentPerformanceFactors:-


import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv(r"C:\Users\hemalucky\Downloads\archive (1) (1)\StudentPerformanceFactors.csv")

# Select only numeric columns
num_df = df.select_dtypes(include='number')

# Correlation matrix
co_mtx = num_df.corr()

print(co_mtx)

# Bigger figure to avoid overlap
plt.figure(figsize=(10, 8))

sns.heatmap(co_mtx, cmap="YlGnBu", annot=True, fmt=".2f", linewidths=0.5)

plt.title("Correlation Heatmap")
plt.tight_layout()
plt.show()


# In[62]:


### Triangle correlation heatmap:-


# import modules
import matplotlib.pyplot as mp
import pandas as pd
import seaborn as sb
import numpy as np

# import file with data
data = pd.read_csv(r"C:\Users\hemalucky\Downloads\archive (1) (1)\StudentPerformanceFactors.csv")


# creating mask
mask = np.triu(np.ones_like(data.corr()))

# plotting a triangle correlation heatmap
dataplot = sb.heatmap(data.corr(), cmap="YlGnBu", annot=True, mask=mask)

# displaying heatmap
mp.show()

