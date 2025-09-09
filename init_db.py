import shutil, os
if not os.path.exists('school.db') and os.path.exists('starter_db.sqlite3'):
    shutil.copy('starter_db.sqlite3','school.db')
    print('starter_db copied to school.db')
else:
    print('school.db present')
