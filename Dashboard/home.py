import streamlit as st
import pandas as pd

from streamlit_option_menu import option_menu


st.set_page_config(page_title="Navbar Example", layout="wide")


# --- NAVIGATION MENU ---
selected = option_menu(
    menu_title=None,  # No title for a clean look
    options=["Home", "About", "Services", "Contact"],
    icons=["house", "info-circle", "briefcase", "envelope"],  # Bootstrap icons
    menu_icon="cast",  # Optional
    default_index=0,
    orientation="horizontal",
    styles={
        "container": {"padding": "0!important", "background-color": "#0E1117"},
        "icon": {"color": "white", "font-size": "18px"},
        "nav-link": {
            "color": "white",
            "font-size": "16px",
            "text-align": "center",
            "margin": "0px",
            "--hover-color": "#262730",
        },
        "nav-link-selected": {"background-color": "#4CAF50"},
    }
)

# --- PAGE CONTENT ---
if selected == "Home":
    st.title("🏠 Home")
    st.write("Welcome to the Home Page!")

elif selected == "About":
    st.title("ℹ️ About")
    st.write("This is the About Page.")

elif selected == "Services":
    st.title("💼 Services")
    st.write("Here are our services.")

elif selected == "Contact":
    st.title("📩 Contact")
    st.write("Get in touch with us!")






st.set_page_config(page_title="Profile + Portfolio", layout="wide")

# --- Profile Section ---

from PIL import Image

import streamlit as st
from PIL import Image

st.set_page_config(page_title="Profile Card", layout="wide")

# ---- Profile Layout ----
col1, col2 = st.columns([1, 2])

with col1:
    st.markdown("### 📸 Profile Image")
    profile_img = st.file_uploader(
        "Upload or Drag & Drop Profile Image",
        type=["jpg", "jpeg", "png"],
        label_visibility="collapsed"
    )

    if profile_img:
        img = Image.open(profile_img)
        st.image(img, use_container_width=True)
    else:
        st.image(
            "https://placehold.co/300x300?text=Drag+%26+Drop+Image",
            use_container_width=True
        )

with col2:
    st.markdown("### 📝 Profile Details")
    name = st.text_input("Full Name", "Anurag Kumar")
    post = st.text_input("Post / Designation", "Data Analyst")
    email = st.text_input("Email", "anurag@example.com")
    phone = st.text_input("Phone", "+91 9876543210")

    st.markdown(
        f"""
        <div style='background-color:#008080;padding:15px;border-radius:10px;'>
            <h3 style='margin-bottom:5px;'>{name}</h3>
            <p style='margin:0;'><strong>{post}</strong></p>
            <p style='margin:0;'>📧 {email}</p>
            <p style='margin:0;'>📱 {phone}</p>
        </div>
        """,
        unsafe_allow_html=True
    )

st.markdown("---")

# --- Portfolio Section ---
st.header("Nifty Portfolio")

# Example portfolio data
data = {
    "Symbol": ["RELIANCE", "HDFCBANK", "INFY", "TCS"],
    "Shares": [10, 15, 12, 8],
    "AvgPrice": [2500, 1500, 1400, 3300],
    "LTP": [2950, 1660, 1580, 3750]
}
df = pd.DataFrame(data)

# Calculate metrics
df["Invested"] = df["Shares"] * df["AvgPrice"]
df["CurrentValue"] = df["Shares"] * df["LTP"]
df["PnL"] = df["CurrentValue"] - df["Invested"]

st.dataframe(df, use_container_width=True)




# st.markdown('<h3 style="color: white; background-color:#007; text-align:center;border: 5px solid white;border-radius:15px;opacity:0.7">nifty Dashboard</h3>',unsafe_allow_html=True)
# st.title('Nifty Dashboard')

st.image('assets/bg1.jpg')
st.write('This is a Dashboard for analysing the Nifty datset')
data=pd.read_csv('AXISBANK.csv')
st.dataframe(data)

st.title("Nifty data - Key Metric dashboard")
month=st.sidebar.selectbox('choose month',
                           sorted(data["Month_Name"].unique()))

filtered_data=data[data['Month_Name']==month]
st.subheader('Key statics')
High=filtered_data['Close'].max()
Low=filtered_data['Close'].min()
Avg=filtered_data['Close'].mean()
Prevclose=filtered_data['Prev Close'].max()
col1,col2,col3,col4=st.columns(4)
col1.metric("Higest Close",f"{High:,.2f}")
col2.metric("Lowest Close",f"{Low:,.2f}")
col3.metric("avg Close",f"{Avg:,.2f},")
col4.metric("Prevclose",f"{High:,.2f}")


st.markdown('### Nifty more data....')
High=filtered_data['Open'].max()
Low=filtered_data['Close'].min()
last=filtered_data['Last'].mean()
Volume=filtered_data['Volume'].max()
col1,col2,col3,col4=st.columns(4)
col1.metric("Open",f"{High:,.2f}")
col2.metric("Close",f"{Low:,.2f}")
col3.metric("Last",f"{Avg:,.2f},")
col4.metric("Volume",f"{High:,.2f}")



# st.link_button("Go to Dashboard", url="/dashboard")

import streamlit as st

# Inject CSS
st.markdown("""
    <style>
    .custom-title {
        font-size: 36px;
        font-weight: bold;
        color: #4CAF50; /* Green */
        text-align: center;
        padding: 10px;
       background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);

        border-radius: 8px;
    }
    </style>
""", unsafe_allow_html=True)

# Use HTML instead of st.title
st.markdown('<div class="custom-title">🖋️ Skill & Tools</div>', unsafe_allow_html=True)



st.markdown("""
            

    <style>
        .hover-box {
        display: flex;
        align-items: center;
        justify-content: center;
        padding: 15px;
        margin: 8px; /* Equal space between boxes */
        transition: all 0.3s ease-in-out;
        cursor: pointer;
        border-radius: 8px;
        background:linear-gradient(135deg, #56ab2f, #a8e063);/* Light blue permanent color */
        color: black;
        text-align: center;
        font-weight: bold;
        width: 100%;
        height: 80px;
        /* Permanent strong shadow */
        box-shadow: 0px 6px 15px rgba(0,0,0,0.25);
    }
    .hover-box:hover {
        background:linear-gradient(135deg, #43cea2, #185a9d); /* Slightly darker blue on hover */
        transform: scale(1.05);
        /* Bigger shadow on hover */
        box-shadow: 0px 10px 20px rgba(0,0,0,0.35);
    }
    </style>
""", unsafe_allow_html=True)

# Helper function to create styled box
def styled_box(text):
    return f"<div class='hover-box'>{text}</div>"

# Row 1
row1_col1, row1_col2, row1_col3, row1_col4 = st.columns(4)
row1_col1.markdown(styled_box("Python"), unsafe_allow_html=True)
row1_col2.markdown(styled_box("Streamlit"), unsafe_allow_html=True)
row1_col3.markdown(styled_box("NumPy"), unsafe_allow_html=True)
row1_col4.markdown(styled_box("Pandas"), unsafe_allow_html=True)

# Row 2
row2_col1, row2_col2, row2_col3, row2_col4 = st.columns(4)
row2_col1.markdown(styled_box("Matplotlib"), unsafe_allow_html=True)
row2_col2.markdown(styled_box("Html/Css"), unsafe_allow_html=True)
row2_col3.markdown(styled_box("Java Script"), unsafe_allow_html=True)
row2_col4.markdown(styled_box("Graph"), unsafe_allow_html=True)

# Row 3
row3_col1, row3_col2, row3_col3, row3_col4 = st.columns(4)
row3_col1.markdown(styled_box("plotly"), unsafe_allow_html=True)
row3_col2.markdown(styled_box("React"), unsafe_allow_html=True)
row3_col3.markdown(styled_box("bootstrap"), unsafe_allow_html=True)
row3_col4.markdown(styled_box("AI/ML"), unsafe_allow_html=True)



from pathlib import Path



# st.markdown("""
#     <style>
#     .custom-title {
#         font-size: 36px;
#         font-weight: bold;
#         color: #4CAF50; /* Green */
#         text-align: center;
#         padding: 10px;
       

#         border-radius: 8px;
#     }
#     </style>
# """, unsafe_allow_html=True)

# Use HTML instead of st.title
# st.markdown('<div class="custom-title">➿Dashboard User</div>', unsafe_allow_html=True)


st.markdown('<h1 style="color:#667eea; margin-left:250px">➿Dashboard User</h1>',unsafe_allow_html=True)

st.set_page_config(page_title="Manual Image Slider", layout="centered")

# Build absolute paths to your images (assets folder next to this .py file)
BASE = Path(__file__).parent
images = [
    BASE / "assets" / "2962052.jpg",
    
    BASE / "assets" / "professional-dashboard-element-collection.png",
    BASE / "assets" / "372748-PC42NW-151.jpg",
    BASE / "assets" / "2799912.jpg",
    BASE / "assets" / "3129743.jpg",
    BASE / "assets" / "3219062.jpg",
]

# Validate files exist
for p in images:
    if not p.exists():
        st.error(f"Image not found: {p}")
        st.stop()

# Session state to store current index
if "index" not in st.session_state:
    st.session_state.index = 0

# Display current image
st.image(str(images[st.session_state.index]), use_container_width=True)

# Buttons for navigation
col1, col2 = st.columns(2)
if col1.button("⬅ Previous"):
    st.session_state.index = (st.session_state.index - 1) % len(images)
if col2.button("Next ➡"):
    st.session_state.index = (st.session_state.index + 1) % len(images)








# import streamlit as st

st.set_page_config(page_title="Footer Form Example", layout="wide")

# Main content
st.title("🏦 Nifty App")
st.write("Scroll down to see the footer with a form.")

# Footer Form Styling + HTML
st.markdown("""
    <style>
    .footer-form {
        background: linear-gradient(135deg, #4facfe, #00f2fe);
        padding: 20px;
        position: fixed;
        bottom: 0;
        left: 0;
        width: 100%;
        box-shadow: 0px -2px 10px rgba(0,0,0,0.15);
        z-index: 999;
        color: white;
    }
    .footer-form h4 {
        margin-bottom: 10px;
        text-align: center;
        font-weight: bold;
    }
    </style>
""", unsafe_allow_html=True)

with st.container():
    # st.markdown('<div class="footer-form"><h4>📩 Contact Us</h4></div>', unsafe_allow_html=True)
    with st.form("footer_contact_form", clear_on_submit=True):
        col1, col2, col3 = st.columns(3)
        with col1:
            email = st.text_input("Email")
        with col2:
            contact = st.text_input("Contact Number")
        with col3:
            bank_name = st.text_input("Bank Name")
        
        submit = st.form_submit_button("Send")
        if submit:
            if email and contact and bank_name:
                st.success(f"✅ Details submitted: {email}, {contact}, {bank_name}")
            else:
                st.error("❌ Please fill all fields before submitting.")


# Your main content
st.title("My Streamlit App")
st.write("This is the main content area.")
st.write("Scroll down to see the footer stick at the bottom.")


# go to dashboard button

st.link_button("Go to Dashboard", url="/dashboard")
st.markdown('</div>', unsafe_allow_html=True)





# Inject footer CSS + HTML
st.markdown("""
    <style>
    .footer {
        position: fixed;
        bottom: 0;
        left: 0;
        width: 100%;
        background: linear-gradient(135deg, #00f260, #0575e6);
        color: white;
        text-align: center;
        padding: 10px;
        font-size: 14px;
        font-weight: bold;
        box-shadow: 0px -2px 5px rgba(0,0,0,0.1);
        z-index: 999;
    }
    </style>
    <div class="footer">
        © 2025 My Streamlit App | Built with ❤️ using Streamlit
    </div>
""", unsafe_allow_html=True)

# st.title(" Page with Social Media in footer")

# ---------------------- Footer ----------------------
st.markdown(
    """
    <style>
    .footer {
        background-color: #0E1117;
        padding: 20px;
        text-align: center;
        color: white;
        border-top: 1px solid #333;
    }
    .footer a {
        margin: 0 15px;
        text-decoration: none;
        color: white;
        font-size: 24px;
        
    }
    .footer{
        margin-left:100px;
    }

    .footer a:hover {
        color: #FFD700;
    }
    </style>

    <div class="footer">
        <a href="https://www.facebook.com" target="_blank">
            <i class="fa fa-facebook"></i>
        </a>
        <a href="https://wa.me/1234567890" target="_blank">
            <i class="fa fa-whatsapp"></i>
        </a>
        <a href="https://www.instagram.com" target="_blank">
            <i class="fa fa-instagram"></i>
        </a>
        <a href="https://twitter.com" target="_blank">
            <i class="fa fa-twitter"></i>
        </a>
        <a href="https://www.nseindia.com/market-data/live-equity-market?symbol=NIFTY" target="_blank">
            📈 Nifty Live
        </a>
        <a href="https://www.niftytrader.in/contact-us" target="_blank">
            📩 Contact Us 
        </a>
        <br><br>
        # <small>© 2025 My Streamlit App | Built with ❤️ using Streamlit</small>
     
    </div>

    <!-- Load Font Awesome for icons -->
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/4.7.0/css/font-awesome.min.css">
    """,
    unsafe_allow_html=True
)
