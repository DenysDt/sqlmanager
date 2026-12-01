import os
from .connpull import ConnectionPull
from .models import Column, Result
from .utils import Utils

class Database:
    def __init__(self, database, max_connections=6):
        self.database = database
        self.ConnectionPool = ConnectionPull(database, max_connections)
        self.Utils = Utils()

    def queryExec(self, query, args=()):
        output = ""
        with self.ConnectionPool.getConnection() as con:
            try:
                cursor = con.cursor()
                
                cursor.execute(query, args)
        
                con.commit()
                output = cursor.fetchall()
                if output == []:
                    return None
                else:
                    return output
            except Exception as e:
                con.rollback()
                raise e
            finally:
                cursor.close()


        
        
    def getTableNames(self):
        try:
            query = f"SELECT name FROM sqlite_master WHERE type='table'"
            resp = self.queryExec(query)
            return resp
        except Exception:
            return None
        

    def tableExists(self, tablename):
        tables = self.getTableNames()
        if not tables:
            return False
        if tablename in tables:
            return True
        else:
            return False

    def dropTable(self, tablename):
        try:
            self.queryExec(f"DROP TABLE {tablename}")
            return Result(True, None)
        except Exception as e:
            return Result(False, str(e))

    
            


    def createTable(self, tablename, columns) -> Result:
        try:
            itemslist = []
            defaults = []

            for item in columns:
                sql_type = self.Utils.python2sqlTypes(item.type)
                if item.type != type(item.default) and item.default:
                    #raise ValueError("Column type and default value type doesn't match!")
                    return Result(False, "Column type and default value type doesn't match!")
                
                itemslist.append(f"{item.name} {sql_type} {"DEFAULT ?" if item.default else ""}")
                if item.default:
                    defaults.append(item.default)

            qrows = ", ".join(itemslist)

            query = f"SELECT name FROM sqlite_master WHERE type='table' AND name='{tablename}'; "
            res = self.queryExec(query)
            if res:
                return Result(False, "table already exists")
            else: 
                query = f"CREATE TABLE {tablename} ({qrows});"
                self.queryExec(query, tuple(defaults))
                if self.tableExists(tablename):
                    return Result(True, None)
                else:
                    return Result(False, "Table wasn't created after executing command, connection with database might be down.")
        except Exception as e:
            Result(False, str(e))

        return Result(False, "all checks failed, most likely connection with datase is lost")

    def dropDatabase(self):
        try:
            os.remove(self.database)
            return Result(True, None)
        except Exception as e:
            return Result(False, str(e))
