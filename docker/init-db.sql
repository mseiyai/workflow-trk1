\getenv app_password APP_DB_PASSWORD

CREATE ROLE workflow_trk1_owner
    LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE
    PASSWORD :'app_password';

CREATE DATABASE workflow_trk1_dev
    OWNER workflow_trk1_owner;