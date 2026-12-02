# A pandas Series is like a column in a table. It is iD array which  holds data of any type
# here we will create a simple pandas series 
import pandas as pd
ram = [1,7,2,3,4]
ramnew = pd.Series (ram)
print(ramnew)

ram = [1,7,2,3,4]
ramnew = pd.Series (ram,index= ["a","b","c","d","e"])
print(ramnew)


Amit = ["ram","shyam","mohan","sohan","gopal","mukesh","suresh"]
Amitnew = pd.Series(Amit)
print(Amitnew)


Amit = ["ram","shyam","mohan","sohan","gopal","mukesh","suresh"]
Amitnew = pd.Series(Amit,index= ["a","b","c","d","e","f","g"])
print(Amitnew)


       # Create Empoloyee Data
        
        data = {"Name":["Rahul","Amit","Priya","Neha","Rohit"],
        "Age":[25,30,22,27,24],
        "Department":["IT","HR","Finance","Sales","Marketing"],
        "Salary":[50000,60000,45000,55000,70000],
        "Joining Date":["2022-01-15","2021-05-10","2023-03-20","2020-11-05","2022-07-30"]}
 
        # Covert Data into DataFrame
        df = pd.DataFrame(data)
        
        # Dispaly Complete Data
        print("/n Employee Data---")
        print(df)

        # Display First 5 Rows
        print("/n First 5 Rows---")
        print(df.head()) 

       # Check Total Employees
        print("/n Total Employees:")
        print(df["Name"].count())


        # Calculate Total Salary
        print("/n Total Salary:")
        print(df["Salary"].sum())
        
        
        # Calculate Average Salary
        print("/n Average Salary:")
        print(df["Salary"].mean())

        # Find Highest Salary
        print("/n Highest Salary:")
        print(df["Salary"].max())

        # Find Lowest Salary
        print("/n Lowest Salary:")
        print(df["Salary"].min())

        # Filter Employees
        # Show Employees whose Salary is greater than 50000
        print("/n--- Employees with Salary > 50000 ---")
        print(df[df["Salary"] > 50000])

        # Filter IT Department
        print("/n--- Employees ---")
        print(df[df["Department"] == "IT"])

        # Sort Employees by Salary
        print("/n--- Salary in Descending Order ---")
        print(df.sort_values(by="Salary", ascending=False))

        # Save Data into CSV File
        df.to_csv("employee_data.csv", index=False)

        print("/nCSV File Created Successfully!")

        


        
        
        






  




    

        
