import pandas as pd
import matplotlib.pyplot as plt

# የደንበኞች ሽያጭ ዳታ ትንተና
data = {
    'Customer_Name': ['Abebe', 'Sara', 'John', 'Almaz', 'Martha'],
    'Total_Purchase': [5000, 12000, 300, 8500, 15000]
}

df = pd.DataFrame(data)

# የቪአይፒ ደንበኞችን መለየት
print("--- የቪአይፒ ደንበኞች ዝርዝር ---")
vip = df[df['Total_Purchase'] > 8000]
print(vip)

# ግራፍ መሳያ ኮድ
plt.bar(df['Customer_Name'], df['Total_Purchase'], color='skyblue')
plt.title('Customer Spending Report')
plt.show()
