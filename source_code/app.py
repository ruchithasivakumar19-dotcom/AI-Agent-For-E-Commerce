import streamlit as st
import pandas as pd
import os

st.set_page_config(page_title="GENAI-AGENT-020", layout="wide")
st.title("🤖 GENAI-AGENT-020 - AI Content & SEO Agent")

# Load Data
@st.cache_data
def load_data():
    base = "sample_data"
    try:
        products = pd.read_csv(os.path.join("..", base, "products.csv"))
        brands = pd.read_csv(os.path.join("..", base, "brands.csv"))
        comps = pd.read_csv(os.path.join("..", base, "competitors.csv"))
        keys = pd.read_csv(os.path.join("..", base, "keywords.csv"))
    except:
        products = pd.read_csv(os.path.join(base, "products.csv"))
        brands = pd.read_csv(os.path.join(base, "brands.csv"))
        comps = pd.read_csv(os.path.join(base, "competitors.csv"))
        keys = pd.read_csv(os.path.join(base, "keywords.csv"))
    return products, brands, comps, keys

products, brands, comps, keys = load_data()

# Sidebar - 9 Pages
page = st.sidebar.selectbox("Go to Page", ["Dashboard","Products","Content Studio","SEO","Competitors","Calendar","Analytics","Reports","Admin"])

if page == "Dashboard":
    st.header("1. Dashboard")
    c1,c2,c3,c4 = st.columns(4)
    c1.metric("Total Products", len(products))
    c2.metric("Total Brands", len(brands))
    c3.metric("Total Competitors", len(comps))
    c4.metric("Total Keywords", len(keys))
    st.dataframe(products)
    st.bar_chart(keys.set_index("keyword")["search_volume"])

elif page == "Products":
    st.header("2. Products")
    st.dataframe(products)
    st.write("Add Product (Demo):")
    name = st.text_input("Product Name")
    if st.button("Add"):
        st.success(f"Added {name} - Demo Only")

elif page == "Content Studio":
    st.header("3. Content Studio - AI Content Generator")
    prod = st.selectbox("Select Product", products["name"].tolist())
    row = products[products["name"]==prod].iloc[0]
    brand = st.selectbox("Select Brand", brands["brand_name"].tolist())
    tone = st.selectbox("Tone", ["Professional","Playful","Friendly"])
    platform = st.selectbox("Platform", ["Amazon","Flipkart","Instagram","Website"])
    if st.button("Generate Content"):
        title = f"{prod} - Best {prod} for You | {brand}"
        desc = f"Buy {prod} from {brand}. Features: {row['raw_features']}. Price Rs.{row['price']}. Perfect for you. Order Now!"
        insta = f"🔥 New {prod} is here! {row['raw_features']}. Only Rs.{row['price']} from {brand}. #NewLaunch #MustHave"
        st.subheader("Generated Title")
        st.write(title)
        st.subheader("Generated Description")
        st.write(desc)
        st.subheader("Instagram Caption")
        st.write(insta)
        st.success("Content Generated - Copy and Use")

elif page == "SEO":
    st.header("4. SEO Optimizer")
    st.dataframe(keys)
    kw = st.selectbox("Select Keyword", keys["keyword"].tolist())
    st.write(f"SEO Title: Best {kw} - Buy Online at Best Price")
    st.write(f"Meta Description: Shop {kw} online. High quality, best price, fast delivery. Buy now!")
    st.write(f"URL Slug: /{kw.replace(' ','-')}")
    st.write("SEO Score: 92/100 - Good")

elif page == "Competitors":
    st.header("5. Competitor Analysis")
    st.dataframe(comps)
    st.write("Gap Analysis: Our Earbuds have Noise Cancellation + 5000mAh battery. Competitors have only bass. Our advantage: Battery + Noise Cancellation.")
    st.bar_chart(comps.set_index("name")["price"])

elif page == "Calendar":
    st.header("6. Content Calendar")
    import datetime
    d = st.date_input("Select Date", datetime.date.today())
    t = st.text_input("Content Plan", "Post Earbuds Reel")
    if st.button("Save Plan"):
        st.success(f"Saved for {d}: {t}")

elif page == "Analytics":
    st.header("7. Analytics")
    st.write("Total Views: 12,500 | Clicks: 1,250 | CTR: 10% | Conversions: 150")
    st.line_chart(pd.DataFrame({"Views":[100,300,500,800,1200],"Clicks":[10,30,50,80,120]}))
    st.write("Top Keyword: wireless earbuds - 50000 searches")

elif page == "Reports":
    st.header("8. Reports")
    if st.button("Download Report (CSV)"):
        st.download_button("Click to Download", products.to_csv(index=False), "report.csv")

elif page == "Admin":
    st.header("9. Admin")
    st.write("Admin Settings - Demo")
    st.text_input("API Key (Demo)", type="password")
    st.write("Brand Voice, Banned Words, Users managed here.")
    st.success("Admin Panel Ready")

st.sidebar.info("Internship Task - GENAI-AGENT-020")