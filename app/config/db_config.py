import psycopg2
import os
def get_db_connection():
    return psycopg2.connect(
        host="ep-orange-heart-akk3l5uc-pooler.c-3.us-west-2.aws.neon.tech",
        port="5432",
        user="neondb_owner",
        password="npg_Tg1dun2IpJzQ",
        dbname="neondb",
        sslmode="require",
        options="-c timezone=America/Bogota"
    )
    #postgresql://neondb_owner:npg_Tg1dun2IpJzQ@ep-orange-heart-akk3l5uc-pooler.c-3.us-west-2.aws.neon.tech/neondb?sslmode=require&channel_binding=require