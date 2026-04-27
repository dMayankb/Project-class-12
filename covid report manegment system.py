import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
def showData():
    df=pd.read_csv('covid_19.csv')
    print(df)
    input('press any key to continue . . . .')
def dataNoIndex():
    df=pd.read_csv('covid_19.csv',index_col=0)
    print(df)
def data_sorted():
    df=pd.read_csv('covid_19.csv')
    print(df.sort_values(bby=['confirmed']))
def write_data():
    print('insert data of particular districts in list form:')
    di=eval(input('enter districts:'))
    con_cases=eval(input('enter no. of confirmed cases:'))
    rec=eval(input('enter no. of recovered cases:'))
    deaths=eval(input('enter deaths:'))
    active=eval(input('enter active cases:'))
    d={'Dstricts':di,'Confirmed':con_cases,'Recovered':rec,'Deaths':deaths,'Active':active}
    df=pd.DataFrame(d)
    df.to_csv('covid_19.csv', mode='a', index=False, header=False)
    input('Press any to continue. . .')
def edit_data():
    df=pd.readcsv('covid_19.csv')
    di=input('enter district to edit:')
    col=input('enter column name to update:')
    val=input('enter new values')
    df.loc[df[df['Districts']==di].index.values,col]=val
    df.to_csv('covid_19.csv',index=False)
    print('Record has been update. . .')
    input('press any key to continue. . .')
def delete_data():
    di=input ('Enter district to delete data:')
    df=pd.read_csv('covid_19.csv')
    df=df[df.Districts!=di]
    df.to_csv('covid_19.csv',index=False)
    print('Record deleted. . .')
def line_chart():
    df=pd.read_csv('covid_19.csv')
    District=df['Districts']
    Confirm=df['Confirmed']
    Recovered=df['Recovered']
    Deaths=df['Deaths']
    Active=df['Active']
    plt.xlable('Districts')
    Y=0
    while Y!=6:
        print("                                                                 ====================================================")
        print("                                                                                                             Line Graph Menu")
        print("                                                                 ====================================================")
        print("1.Dstrict wise Confirmed Cases ")
        print("2.District wise Recovered Cases ")
        print("3.District wise Death Cases")
        print("4.District wise Active Cases")
        print("5.All data")
        Y = int(input("Enter your choice to get line graph: "))
        if Y==1:
            plt.ylable('Confirmed Cases')
            plt.title('Districts wise Confirmed Cases')
