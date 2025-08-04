# import pandas as pd
#
# dict={"Fruits":["mango","apples","banana","papaya"],
#       "Price":[100,150,50,70],
#       "Quantity":[15,10,5,8]}
#
# df1=pd.DataFrame(dict)
# print(df1)
#
# df2=df1.copy()
# # print(df2)
#
# df2.loc[0,"Price"]=120
# df2.loc[1,"Price"]=100
# df2.loc[3,"Price"]=30
# df2.loc[0,"Quantity"]=5
# df2.loc[1,"Quantity"]=7
# df2.loc[3,"Quantity"]=6
#
# print(df2)
# print(df1.compare(df2,align_axis=0))
# print(df1.compare(df2,keep_equal=True))
# print(df1.compare(df2,keep_shape=False))

import pandas as pd

# dict={"keys":["k1","k2","k1","k2"],
#       "Name":["John","David","Ben","Lily"],
#       "House":["red","blue","green","red"]}

# df=pd.DataFrame(dict)
# print(df)
# print(df.pivot(index="keys", columns="Name", values="House"))

dict={"Name":["John","David","Ben","Lily"],
      "House":["red","blue","green","red"],
      "Grade":["3rd","7th","9th","10th"]}

df=pd.DataFrame(dict)
print(df)
print(pd.melt(df, id_vars=["Name"],value_vars=["House","Grade"],var_name="House & Grade",value_name="values"))
