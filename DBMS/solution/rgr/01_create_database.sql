-- РГР СУБД, тема 22: автомастерская
-- В Docker (postgres:15) локаль — en_US.utf8 (см. README.md)

CREATE DATABASE autoservice
    WITH
    OWNER = postgres
    ENCODING = 'UTF8'
    LC_COLLATE = 'en_US.utf8'
    LC_CTYPE = 'en_US.utf8'
    TABLESPACE = pg_default
    CONNECTION LIMIT = -1
    IS_TEMPLATE = False;
