from pymongo import MongoClient

# Masukkan connection string lengkap di sini
uri = "mongodb+srv://ifanrealme3_db_user:gcd77Ey4OwRAK8VF@bigdataproject.fqcyq46.mongodb.net/?appName=Bigdataproject"

try:

    client = MongoClient(uri)
    

    client.admin.command('ping')
    
    print("Koneksi berhasil! Berhasil terhubung ke MongoDB.")
    

    print("Daftar Database:", client.list_database_names())

except Exception as e:

    print("Koneksi gagal:", e)