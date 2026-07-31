import streamlit as st
import pandas as pd
import plotly.express as px 
import os
import warnings
import matplotlib.pyplot as plt 



#  streamlit run .\Dasboard_Using_Python\Dashboard.py --server.port 8888



warnings.filterwarnings("ignore")

st.set_page_config(page_title="Dashboard",page_icon=":bar_chart:",layout="wide")

st.title(":bar_chart: SuperMarket EDA")
st.markdown("<style>div.block-container{padding-top:3rem;}</style>",unsafe_allow_html=True)

f1=st.file_uploader(":file_folder: upload a file",type=(["csv","xlsx","xls","txt"]))

if f1 is not None:
    filename=f1.name
    st.write(filename)
    df=pd.read_excel(filename)

else:
    os.path.dirname("PYTHN")
    df=pd.read_excel("Superstore.xls")




col1,col2,col3=st.columns((3))

df["Order Date"]=pd.to_datetime(df["Order Date"])

#Getting the min and max date
startDate=pd.to_datetime(df["Order Date"]).min()    
endDate=pd.to_datetime(df["Order Date"]).max()  

with col1:
    date1=pd.to_datetime(st.date_input("Start Date",startDate))
with col2:
    date2=pd.to_datetime(st.date_input("End Date",endDate)) 

df=df[(df["Order Date"]>=date1) & (df["Order Date"]<=date2)].copy()



 
st.sidebar.header("Choose your filter:")    

region=st.sidebar.multiselect("Pick up your Region",options=df["Region"].unique(),placeholder="Pick up your Region") 


if not region:
    df2=df.copy()
else:
    df2=df[df["Region"].isin(region)]

#Create for state

state=st.sidebar.multiselect("Pick up your State",options=df2["State"].unique(),placeholder="Pick up your State")

if not state:
    df3=df2.copy()
else:
    df3=df2[df2["State"].isin(state)]
    
#Create for city

city=st.sidebar.multiselect("Pick up your City",options=df3["City"].unique(),placeholder="Pick up your City")

#filter the data based on Region, State and City

if not region and not state and not city:
    filtered_df=df
elif not state and not city:
    filtered_df=df[df["Region"].isin(region)]
elif not region and not city:
    filtered_df=df[df["State"].isin(state)]
    
    
elif state and city:
    filtered_df=df3[df["State"].isin(state)&df3["City"].isin(city)]
elif region and city:
    filtered_df=df3[df["Region"].isin(region)&df3["City"].isin(city)]
elif region and state:
    filtered_df=df3[df["Region"].isin(region)&df3["State"].isin(state)]
elif city:
    filtered_df=df3[df3["City"].isin(city)]
else:
    filtered_df=df3[df3["Region"].isin(region) & df3["State"].isin(state) & df3["City"].isin(city)]
    
category_df=filtered_df.groupby(by=["Category"],as_index=False)["Sales"].sum()


with col1:
    st.subheader("Category Wise Sales")
    fig=px.bar(category_df,x="Category",y="Sales",text=['$(:,.2f)'.format(x) for x in category_df["Sales"]],template="seaborn")
    
    
    st.plotly_chart(fig,use_container_width=True, height=200)

with col2:
    st.subheader("Region Wise Sales")
    fig=px.pie(filtered_df,values="Sales",names="Region",hole=0.5)
    fig.update_traces(text=filtered_df["Region"],textposition="outside")
    st.plotly_chart(fig,use_container_width=True)

with col3:
    st.subheader("State Wise Sales")
    fig=px.scatter_3d(filtered_df,x="Sales",y="Profit",z="State",color="State",template="seaborn")  
    fig.update_traces(text=filtered_df["State"],textposition="top center")
    st.plotly_chart(fig,use_container_width=True)
    st.write(filtered_df.style.background_gradient(cmap="Oranges"))  

    #px.treemap(filtered_df,path=["Region","State","City"],values="Sales",color="Sales",hover_data=["Sales","Profit"],title="Sales Analysis",color_continuous_scale="RdBu",template="seaborn")
    #pd.array(filtered_df["State"].unique())
    #pd.ExcelFile("Superstore.xls").sheet_names 
                 
    
    cl1,cl2=st.columns((2))
with cl1:
    with st.expander("Category_ViewData"):
        st.write(category_df.style.background_gradient(cmap="Blues"))   
        csv=category_df.to_csv(index=False).encode("utf-8") 
        st.download_button("Download here",data=csv,file_name="Category.csv",mime="text/csv",help="Click here to download the file in csv format")


with cl2:
    with st.expander("Region_ViewData"):
        
        region=filtered_df.groupby(by=["Region"],as_index=False)["Sales"].sum()
        st.write(category_df.style.background_gradient(cmap="Blues"))   
        csv=region.to_csv(index=False).encode("utf-8") 
        st.download_button("Download here",data=csv,file_name="Region.csv",mime="text/csv",help="Click here to download the file in csv format")
        

        
        
filtered_df["month_year"]=filtered_df["Order Date"].dt.to_period("M")        
st.subheader("Time Series Ananlysis")


linechart=pd.DataFrame(filtered_df.groupby(filtered_df["month_year"].dt.strftime("%Y : %b"))["Sales"].sum()).reset_index()

fig2=px.line(linechart,x="month_year",y="Sales",labels={"Sales":"Amount"},height=500,width=1000,template="gridon")

st.plotly_chart(fig2,use_container_width=True)


with st.expander("View data of Timeseries"):
    st.write(filtered_df.style.background_gradient(cmap="Oranges"))   
    csv=filtered_df.to_csv(index=False).encode("utf-8") 
    st.download_button("Download here",data=csv,file_name="Superstore.csv",mime="text/csv",help="Click here to download the file in csv format")
    

#Create a tree map based on Region,Cateogry and State   

st.subheader("Hirerchical view of Sales using Treemap")
fig3=px.treemap(filtered_df,path=["Region","Category","Sub-Category"],values="Sales",color="Sub-Category",hover_data=["Sales"],title="Sales Analysis") 
     

fig3.update_layout(width=800,height=650)
st.plotly_chart(fig3,use_container_width=True)


chart1,chart2=st.columns((2))

with chart1:
    st.subheader("Segment wise Sales")
    fig=px.pie(filtered_df,values="Sales",names="Segment",template="plotly_dark")
    fig.update_traces(text=filtered_df["Segment"],textposition="inside")
    st.plotly_chart(fig,use_container_width=True)
    
    
    
    
    

with chart2:
    st.subheader("Category wise Sales")
    fig=px.pie(filtered_df,values="Sales",names="Category",template="plotly_dark")
    fig.update_traces(text=filtered_df["Category"],textposition="inside")
    st.plotly_chart(fig,use_container_width=True)






import plotly.figure_factory as ff


st.subheader(":point_right: Month  wise Sub-Category Sales Summary")


with st.expander("Summary table"):
    df_sample=df[["Region","State","City","Category","Sales","Profit","Quantity"]]
    fig=ff.create_table(df_sample,colorscale="Cividis")
    st.plotly_chart(fig,use_container_width=True)
    
st.markdown("Month wise sub-category table")
filtered_df["month"]=filtered_df["Order Date"].dt.month_name()
sub_category_Year=pd.pivot_table(data=filtered_df,values="Sales",index=["Sub-Category"],columns="month")
st.write(sub_category_Year.style.background_gradient(cmap="Blues"))


#Create a scatter plot

data1=px.scatter(filtered_df,x="Sales",y="Profit",size="Quantity")
data1['layout'].update(title="Relationship between sales and profit using scatter plot",
                       titlefont=dict(size=20),xaxis=dict(title="Sales",titlefont=dict(size=19)),
                       yaxis=dict(title="Profit",titlefont=dict(size=19)))

st.plotly_chart(data1,use_container_width=True)



with st.expander("View Data"):
    st.write(filtered_df.iloc[:500,1:10:2].style.background_gradient(cmap="Oranges"))


#Download original Dataset
csv=df.to_csv(index=False).encode("utf-8")
st.download_button("Download Data",data=csv,file_name="Data.csv",mime="text/csv")

a="*"*3
print(a)

