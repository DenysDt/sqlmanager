from .database import Database
from .models import Column, Result
from .utils import Utils

class Table:
    def __init__(self, tablename, database):
        self.tablename = tablename
        self.database = database
        self.Utils = Utils()

    def getValues(self, searchName, searchCriteria):
        try:
            query = f"SELECT * FROM {self.tablename} WHERE {searchName}=?"
            resp = self.database.queryExec(query, (searchCriteria,))
            return resp
        except Exception as e:
            return None
        
    def getAllTableValues(self):
        try:
            query = f"SELECT * FROM {self.tablename}"
            resp = self.database.queryExec(query)
            return resp
        except Exception as e:
            return None
        
    def getTableColumns(self):
        pragmareturn = self.database.queryExec(f"PRAGMA table_info({self.tablename});")

        if not pragmareturn:
            return None
            
        datanames = []
        for namestuple in pragmareturn:
            datanames.append(Column(namestuple[1], self.Utils.sql2pythonTypes(namestuple[2])))
        return datanames
    
    def dropColumn(self, c):
        if isinstance(c, Column):
            name = c.name
        else:
            name = c
        try:
            self.database.queryExec(f"ALTER TABLE {self.tablename} DROP COLUMN {name}")
        except Exception as e:
            return Result(False, str(e))
            
    def addColumn(self, c):
        try:
            query = f"ALTER TABLE {self.tablename} ADD COLUMN {c.name} {self.Utils.python2sqlTypes(c.type)}"
            if c.default:
                query += " DEFAULT ?"
            self.database.queryExec(query, args=(c.default,))
        except Exception as e:
            return Result(False, str(e))

    
    def deleteRow(self, searchName, searchCriteria):
        try:
            self.database.queryExec(f"DELETE FROM {self.tablename} WHERE {searchName}=?", (searchCriteria,))
            return Result(True, None)
        except Exception as e:
            return Result(False, str(e))
        
    def insertValues(self, data):
        try:
            datanames = self.getTableColumns()

            if not datanames:
                return Result(False, "database doesn't exist")

            if len(data) != len(datanames):
                return Result(False, "incorrect amount of values")

            nameslist = []
            for item in datanames:
                nameslist.append(item.name)
            names = ", ".join(nameslist)

            values = ", ".join(["?"] * len(data))

            query = f"INSERT INTO {self.tablename} ({names}) VALUES ({values})"
            
            self.database.queryExec(query, data)
            return Result(True, None)
            
        except Exception as e:
            return Result(False, str(e))

    #new format after 6 month, hell ye
    def updateValue(self, column_name: str, value: any, search_value=None, search_criteria=None):
        data = (value,)
        UPDATE = f"UPDATE {self.tablename} "
        SET = f"SET {column_name}=? "
        if search_value:
            WHERE = f"WHERE {search_value}=?"
            data = (value, search_criteria,)
        else:
            WHERE = ""

        query = UPDATE + SET + WHERE

        try:
            self.database.queryExec(query, data)
            return Result(True, None)
        except Exception as e:
            return Result(False, str(e))

        
        
    
