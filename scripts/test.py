import pandas as pd


def main():

    cousins_df = pd.DataFrame()

    cousins_df.insert(0,'Name', ['Hieu', 'James', 'John','Jason', 'Janice', 'Jerry'])
    cousins_df.insert(1,'Age', [36, 34, 32, 27, 25, 21])
    cousins_df.insert(2,'Occupation', ['Nail Tech', 'Insurance Agent', 'IT', 'IT', 'Nail Tech', 'Receptionist'])

    print(cousins_df)
    
    for index, row in cousins_df.iterrows():
        #print(index, row['Name'], row['Age'], row['Occupaton'])
        if row['Occupation'] == 'Nail Tech':
            print(f"{row['Name']} is a Nail Tech.")
        if row['Occupation'] == 'IT':
            print(f"{row['Name']} works in IT.")
        



if __name__ == "__main__":
    main()
