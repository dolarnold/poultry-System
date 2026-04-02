import pymysql

# This trick forces Django to act like it's talking to an older 
# version of MySQL that doesn't use the 'RETURNING' command.
pymysql.version_info = (5, 7, 0, "final", 0)
pymysql.install_as_MySQLdb()