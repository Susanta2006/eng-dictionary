############ Librabies #######################    
import sys
from datetime import datetime
import pyfiglet
try:
    import pandas as pd
    import re
##############################################
    pf = pyfiglet.figlet_format("Dictionary")
    print(pf,"\n version 1.0")
    print()
    print('''
**********************************
* ------------------------------ *
* |Created by Mr. Susanta Banik| *
* ------------------------------ *
**********************************
''')
    def Dict():
        data=pd.read_csv("dict.csv")
        df=data.to_string()
        print("[*]DATASET LOADED!")
        print()
        
####################### To find if inp value is present in Dataframe or not ####################################
        result=data[data['word'].apply(lambda x:re.search(r'\b'+inp.lower()+r'\b',str(x).lower())is not None)]
        Answer=result['definition']
        if not result.empty:
            print("------------------------------------------------------- :ANSWER: ----------------------------------------------------------------------------------------")
            print()
            print("[*]Result:",Answer.values[0])
            print()
        else:
            print("---------------------------------------------------------------------------------------------------------------------------------------------------------")
            print()
            print("[-]Result: Not in my database")
            print()

################################################################################################################
            
    while True:
        print("---------------------------------------------------------------------------------------------------------------------------------------------------------")
        print()
        inp=input("Enter Your Question: ")
        print()
        print("---------------------------------------------------------------------------------------------------------------------------------------------------------")
        inp=inp.replace("What is the meaning of ","")
        inp=inp.replace("What is a ","")
        inp=inp.replace("What is the definition of ","")
        inp=inp.replace("What is ","")
        inp=inp.replace("what is the meaning of ","")
        inp=inp.replace("what is a ","")
        inp=inp.replace("what is the definition of ","")
        inp=inp.replace("what is ","")
        inp=inp.replace("?","")
        print()
        print("[+]Please wait a monent.......")
        print()
        if "turn off" in inp or "Turn off" in inp:
            print()
            print("---------------------------------------------------------------------------------------------------------------------------------------------------------")
            print()
            print("[-]Exited at:",str(datetime.now().strftime("%I:%M %p")),"On",str(datetime.now().strftime("%d %B %Y, %A")))
            print()
            print("---------------------------------------------------------------------------------------------------------------------------------------------------------")
            print()
            break
        Dict()
except Exception and KeyboardInterrupt:
    print("---------------------------------------------------------------------------------------------------------------------------------------------------------")
    print()
    print("[-]Something Went Wrong!")
    print("[-]Exited at:",str(datetime.now().strftime("%I:%M %p")),"On",str(datetime.now().strftime("%d %B %Y, %A")))
    print()
    print("---------------------------------------------------------------------------------------------------------------------------------------------------------")
    sys.exit()
