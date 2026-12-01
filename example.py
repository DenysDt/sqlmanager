from sqlmanager import Database, Table, Column

#connect to database
db = Database("example.db")

#create table if doesn't exist 
if not db.tableExists("extable"):
    columns = (
        Column("col1", int),
        Column("col2", str)
    )
    db.createTable("extable", columns)
    print("Created table!")

#table variable
exampleTable = Table("extable", db)

#add record into table if doesn't exist
if not exampleTable.getValues("col1", 1):   #(first column here acts like a primary key)
    row = [1, "hello"]
    exampleTable.insertValues(row)
    print("Inserter row!")

print(exampleTable.getValues("col1", 1))    #(always returns a list)

result = exampleTable.updateValue("col2", "hi!", "col1", 1)  #updates col2 values to "hi!" where col1 equals to 1
                                                             #(search value and criteria defaults to None if not included, updates every item in the column)

if result.ok:   #was there any errors during execution?
    print("values were updated!")
else:   #if so then print out error description, if result.ok == true then description gonna equal None
    print(f"{result.description}")

print(exampleTable.getValues("col1", 1))    #print changed value!

result = db.dropTable(exampleTable.tablename)   #sometimes you might want to erase your table, it happens. Do it through database
if result.ok:
    print("Dropped the table!")
else:
    print(f"Error occured: {result.description}")

result = db.dropDatabase()  #sometimes you might want to erase your database, (e.g. to wipe all the data in one go)
                            #BE AWARE THAT ERASING DATABASE DELETES THE FILE, simple action might cost you data!!
if result.ok:
    print("removed database entirely!")
else:
    print(f"Couldn't remove database: {result.description}")

future_error = db.createTable("exampletable2", columns)

print(f"No work can be done on dead database! result.ok = {str(future_error.ok)}")
