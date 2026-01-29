import streamlit as st

#header
st.header("Welcome to anurag university application")

#title of the app
st.title("Anurag University")

#subheader
st.subheader("manage student records efficiently and effectively!")

# horizontal line
st.markdown("---------------------")

# text method to display information
st.text("This application helps in managing student records including admission, attendance, and grades.")

#write method to provide additional details
st.write("hello anurag")

#markdown method to format text
st.markdown("***student***")
st.markdown("***records***")
st.markdown("***management***")
st.markdown("#### application")
st.markdown("- item 1 \n- item 2")

st.markdown("<h3 style='color:blue;'>customized heading using html</h3>", unsafe_allow_html=True)

#code method to display code snippets
st.code("""
return a + b
return a * b
""", language="python")

# later method to render mathematical expressions
st.latex(r''' a^2 + b^2 = c^2 ''')

# divider to separate sections
st.divider()

#button method to create an interactive button
if st.button("Click"):
    st.write("Button clicked! Welcome to Anurag University Application.")
else:
    st.write("the button to proceed.")
    st.success("button is not clicked yet")
    # "st.balloons()"
    st.snow()

#text input method to get user input
name = st.text_input("Enter your name:")
st.write(f"Hello, {name}!")
if name == "":
    st.warning("please enter your name")
else:
    if not name.isalpha():
        st.error("name should only contain alphabets")
    else:
        st.success("name looks good!")
st.divider()
#text area method for longer user input
feedback = st.text_area("Provide your feedback about the application:")
if feedback:
    st.write("thank you for your feedback:", feedback)
st.divider()
#radio method to create a selection of options
gender = st.radio("Select your gender:",    ["Male", "  Female", "Other"])
st.write("You selected:", gender)

st.divider()
#slectbox method to create a dropdown menu
course = st.selectbox("Choose your course:", ["Computer Science", "Mechanical Engineering", "Civil Engineering", "Electrical Engineering"])
st.write("You chose:", course)

st.divider()
#multiselect method to allow multiple selections
interests = st.multiselect("Select your interests:", ["Sports", "Music", "Art", "Technology", "Travel"])
st.write("Your interests are:", interests)
st.divider()
#slider method to get numerical input within a range
age = st.slider("Select your age:", 0, 100, 25)
st.write("Your age is:", age)
st.divider()
#file uploader method to upload files
uploaded_file = st.file_uploader("Upload your profile picture:", type=["jpg", "png", "jpeg"])
if uploaded_file is not None:
    st.image(uploaded_file, caption="Uploaded Profile Picture", use_column_width=True)
st.divider()
#form method to create a form
with st.form("admission_form"):
    st.write("Please fill out the admission form:")
    full_name = st.text_input("Full Name:")
    email = st.text_input("Email Address:")
    phone = st.text_input("Phone Number:")
    submit_button = st.form_submit_button("Submit")
    if submit_button:
        st.write("Form submitted successfully!")
        st.write(f"Name: {full_name}, Email: {email}, Phone: {phone}")
st.divider()
#form sumbit button outside the form
if st.button("Final Submit"):
    st.write("Thank you for completing the application process!")
if login := st.button("Login"):
    st.write("Login successful! Welcome back to Anurag University Application.")

st.divider()
#columns method to create a multi-column layout
col1, col2, col3 = st.columns(3)
with col1:
    st.header("Column 1")
    st.text("This is the first column.")
with col2:
    st.header("Column 2")
    st.text("This is the second column.")
with col3:
    st.header("Column 3")
    st.text("This is the third column.")
st.divider()
#container method to group elements together
with st.container():
    st.header("Student Information")
    st.text("Name: pooja")
    st.text("Course: Computer Science")
    st.text("Year: 3nd Year")
    st.text("GPA: 7.8")
st.divider()
#table method to display data in tabular format
st.table({
    "Name": ["ram", "pooja", "hasini"],
    "Course": ["CS", "ME", "CE"],
    "Year": [2, 3, 1],
    "GPA": [3.5, 3.7, 3.9]
})

#siderbar method to create a sidebar for navigation
st.sidebar.header("Meanu")
st.sidebar.button("Home")
st.sidebar.button("Student Records")
st.sidebar.button("Attendance")
st.sidebar.button("Grades")
st.sidebar.button("Settings")
st.sidebar.button("Logout")
st.sidebar.markdown("© 2024 Anurag University")
st.divider()
