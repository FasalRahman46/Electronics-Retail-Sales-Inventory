from pathlib import Path
import pandas as pd
import streamlit as st
BASE=Path(__file__).resolve().parent
st.set_page_config(page_title='Electronics Retail Analytics',layout='wide')
st.title('Electronics | Sales & Inventory'); st.caption('Fasal Rahman P • Synthetic 2025 UAE retail data • AED')
s=pd.read_csv(BASE/'data/clean/sales.csv'); inv=pd.read_csv(BASE/'data/clean/inventory.csv')
stores=st.sidebar.multiselect('Store',sorted(s.store.unique()),default=sorted(s.store.unique())); cats=st.sidebar.multiselect('Category',sorted(s.category.unique()),default=sorted(s.category.unique())); months=st.sidebar.multiselect('Sales month',sorted(s.month.unique()),default=sorted(s.month.unique()))
s=s[s.store.isin(stores)&s.category.isin(cats)&s.month.isin(months)]; inv=inv[inv.store.isin(stores)&inv.category.isin(cats)]
a,b,c,d=st.columns(4); a.metric('Revenue',f'AED {s.revenue.sum():,.0f}'); b.metric('Gross profit',f'AED {s.profit.sum():,.0f}'); c.metric('Gross margin',f'{s.profit.sum()/s.revenue.sum():.1%}' if s.revenue.sum() else 'N/A'); d.metric('Units sold',f'{s.quantity.sum():,}')
left,right=st.columns(2)
with left: st.subheader('Monthly revenue and profit'); st.line_chart(s.groupby('month')[['revenue','profit']].sum())
with right: st.subheader('Revenue by category'); st.bar_chart(s.groupby('category').revenue.sum().sort_values(ascending=False))
st.subheader('Top products'); st.dataframe(s.groupby('product')[['revenue','profit','quantity']].sum().sort_values('revenue',ascending=False),use_container_width=True)
st.subheader('Inventory snapshot'); available=sorted(pd.read_csv(BASE/'data/clean/inventory.csv').snapshot_date.unique()); snapshot=st.selectbox('Snapshot date',available,index=len(available)-1); current=inv[inv.snapshot_date==snapshot]; st.caption('Stock snapshot is independent of sales-month filter; stock is not summed over time.')
a,b,c=st.columns(3); a.metric('On-hand units',int(current.stock_on_hand.sum())); b.metric('At/below reorder level',int(current.low_stock.sum())); c.metric('Stockouts',int(current.stockout.sum())); st.dataframe(current[['store','product','stock_on_hand','reorder_level','low_stock']].sort_values('stock_on_hand'),hide_index=True); st.download_button('Download filtered sales',s.to_csv(index=False),'filtered_sales.csv')
