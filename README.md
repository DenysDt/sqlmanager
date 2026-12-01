# sqlmanager
Incomplete and (probably) unstable ORM to work with sqlite3

documentation will be complete someday, and if that happens it will be on:

**https://denysdt.xyz/dbmanager/docs**

## IMPORTANT
please for gods sake don't use it in any place where dropping database would ruin your life. Despite my best efforts I didn't professionally check for SQL injections and DEFINITELY did not prevent every possible case of it. Hence be careful if you use user input for (as example) column name or table name.

_(local programs should be more than just fine tho)_
