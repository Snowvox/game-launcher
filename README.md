# game-launcher
A crude interface to launch a game in Windows

>>> PYTHON AND MYSQL INSTALLATION REQUIRED...
>>> EXECUTE GIVEN BELOW CODES AND COMMANDS BEFORE RUNNING THE PROGRAM:

# MYSQL CODE :

  CREATE DATABASE game_launcher;

  USE game_launcher;

  CREATE TABLE games
  (game_name varchar(30) PRIMARY KEY, game_path varchar(255));

# TO INSTALL mysql.connector LIBRARY IN PYTHON :
  Open your terminal or command prompt and run:

  pip install mysql-connector-python
