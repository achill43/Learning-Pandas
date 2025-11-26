import pandas as pd

data = {
    "employees": [
        {
            "first_name": "Sergei",
            "last_name": "Sorochinskii",
            "position": "Python Back-end developer",
            "salary": 1500,
            "currence": "USD",
            "bonus": 0.25,
        },
        {
            "first_name": "Bogdan",
            "last_name": "Shevtsiv",
            "position": "QA Enginer",
            "salary": 2500,
            "currence": "USD",
            "bonus": 0.3,
        },
        {
            "first_name": "Sarvar",
            "last_name": "Sultonbekov",
            "position": "JavaScript Front-end developer",
            "salary": 1500,
            "currence": "USD",
            "bonus": 0.2,
        },
    ]
}

# read json to data frame                                                                                                    
dataframe = pd.DataFrame(columns=["Fist Name", "Last Name", "Position", "Salary", "Currence", "Bonus"])
for i in range(0, len(data.get("employees", []))):
    item = data["employees"][i]
    dataframe.loc[i] = [
        item.get("first_name"), item.get("last_name"), item.get("position"), item.get("salary"), item.get("currence"),
        item.get("bonus")
    ]

dataframe.to_csv("test.csv", sep=',', index=False, encoding='utf-8')