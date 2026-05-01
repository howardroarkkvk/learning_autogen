import sqlite3
import pandas as pd
import json
import os


def str_to_dict(s):
    return json.loads(s)

def main(dbname="logs.db",table="chat_completions"):
    conn=sqlite3.connect(dbname)
    query=f"select * from {table}" #select request, response,cost, start_time,end_time from {table}
    cursor=conn.execute(query)
    rows=cursor.fetchall()
    col_names=[description[0] for description in cursor.description]
    print(len(rows[0]))
    print(len(col_names))
    # data=[dict(zip(col_names, row)) for row in rows]
    # print(data)
    # df=pd.DataFrame(data)
    # print(df)
    # print(df['response'].head(2))
    # df['request_latest']=df.apply(lambda row: str_to_dict(row['request'])['messages'][0]['content'],axis=1)
    # print(df.apply(lambda row:str_to_dict(row['response']),axis=1))
    # path=r"E:\samples\machine learning"
    # df.to_csv(os.path.join(path,'df.csv'))
    # print(df[df['session_id']=="e4fcce5f-66e0-4a99-9733-38a73e35b5d4"])
    conn.close()



if __name__=="__main__":
    main()
    