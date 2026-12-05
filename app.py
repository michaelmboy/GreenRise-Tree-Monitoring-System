
import streamlit as st
import pandas as pd
from supabase import create_client


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="GreenRise | Tree Monitoring System",
    page_icon="🌳",
    layout="wide",
    initial_sidebar_state="expanded"
)


# --------------------------------------------------
# SUPABASE CONNECTION
# --------------------------------------------------

supabase = create_client(
    supabase_url=st.secrets["SUPABASE_URL"],
    supabase_key=st.secrets["SUPABASE_KEY"]
)


# --------------------------------------------------
# SESSION INITIALISATION
# --------------------------------------------------

if "user_id" not in st.session_state:
    st.session_state.user_id = None

if "access_token" not in st.session_state:
    st.session_state.access_token = None

if "refresh_token" not in st.session_state:
    st.session_state.refresh_token = None


# --------------------------------------------------
# RESTORE LOGIN SESSION
# --------------------------------------------------

if st.session_state.access_token and st.session_state.refresh_token:

    try:
        supabase.auth.set_session(
            st.session_state.access_token,
            st.session_state.refresh_token
        )

    except Exception:
        st.session_state.user_id = None
        st.session_state.access_token = None
        st.session_state.refresh_token = None

        st.rerun()


# --------------------------------------------------
# LOGIN FORM
# --------------------------------------------------

if st.session_state.user_id is None:

    st.title("🌳 GreenRise Tree Monitoring System")

    st.subheader("Member Login")

    with st.form("login_form"):

        email = st.text_input("Email Address")

        password = st.text_input(
            "Password",
            type="password"
        )

        login_button = st.form_submit_button("Login")

    if login_button:

        try:
            response = supabase.auth.sign_in_with_password({
                "email": email,
                "password": password
            })

            st.session_state.user_id = response.user.id

            st.session_state.access_token = (
                response.session.access_token
            )

            st.session_state.refresh_token = (
                response.session.refresh_token
            )

            st.success("Login successful!")

            st.rerun()

        except Exception as e:
            st.error(f"Login failed: {e}")

    st.stop()


# --------------------------------------------------
# LOAD MEMBER PROFILE
# --------------------------------------------------

try:

    profile_response = (
        supabase.table("profiles")
        .select("full_name, role")
        .eq("id", st.session_state.user_id)
        .single()
        .execute()
    )

    member_name = (
        profile_response.data.get("full_name") or "GreenRise Member"
    )

    member_role = profile_response.data["role"]

except Exception:
    st.error("Unable to load your GreenRise member profile.")
    st.stop()


# --------------------------------------------------
# CUSTOM STYLING
# --------------------------------------------------

st.markdown("""
<style>

.stApp {
    background-color: #f5f8f5;
    color: #26352b;
}

.stApp p,
.stApp label,
.stApp span,
.stApp div {
    color: #26352b;
}

h1, h2, h3, h4 {
    color: #176b3a !important;
}

[data-testid="stSidebar"] {
    background-color: #e8f1e9;
}

[data-testid="stSidebar"] p,
[data-testid="stSidebar"] span,
[data-testid="stSidebar"] label {
    color: #17452b !important;
}

[data-testid="stMetric"] {
    background-color: white;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #dce8df;
}

[data-testid="stMetricLabel"] {
    color: #45634e !important;
}

[data-testid="stMetricValue"] {
    color: #176b3a !important;
}

.main-header {
    background-color: #176b3a;
    padding: 25px;
    border-radius: 12px;
    color: white;
    margin-bottom: 25px;
}

.main-header h1 {
    color: white !important;
}

.main-header p {
    color: white !important;
}

.footer {
    text-align: center;
    padding: 22px;
    margin-top: 40px;
    color: #176b3a;
    font-size: 14px;
    font-weight: 600;
    border-top: 1px solid #dce8df;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.markdown("""
<div class="main-header">
    <h1>🌳 GreenRise CBO</h1>
    <p>Tree Growing and Environmental Monitoring System</p>
    <p>People Rise. Nature Revives. Futures Thrive.</p>
</div>
""", unsafe_allow_html=True)


# --------------------------------------------------
# SIDEBAR NAVIGATION
# --------------------------------------------------

st.sidebar.title("🌳 GreenRise")

st.sidebar.caption("Tree Monitoring System")

st.sidebar.divider()

st.sidebar.write(f"**Member:** {member_name}")

st.sidebar.write(f"**Role:** {member_role}")

if st.sidebar.button("Logout"):

    supabase.auth.sign_out()

    st.session_state.user_id = None
    st.session_state.access_token = None
    st.session_state.refresh_token = None

    st.rerun()


if member_role in [
    "Administrator",
    "Project Director",
    "Project Officer",
    "Field Enumerator"
]:

    available_pages = [
        "Dashboard",
        "Add Tree Record",
        "Tree Register",
        "About GreenRise"
    ]

else:

    available_pages = [
        "Dashboard",
        "Tree Register",
        "About GreenRise"
    ]


page = st.sidebar.radio(
    "MAIN MENU",
    available_pages
)

st.sidebar.divider()

st.sidebar.markdown("""
**Project Location**

Sensi Ward

Kitutu Chache North

Kisii County, Kenya
""")


# --------------------------------------------------
# LOAD TREE RECORDS FROM SUPABASE
# --------------------------------------------------

try:

    response = (
        supabase.table("tree_records")
        .select("*")
        .order("created_at", desc=True)
        .execute()
    )

    df = pd.DataFrame(response.data or [])

    if not df.empty:

        df = df.rename(columns={
            "tree_id": "Tree ID",
            "species": "Species",
            "location": "Location",
            "date_planted": "Date Planted",
            "trees_planted": "Trees Planted",
            "surviving": "Surviving",
            "dead": "Dead",
            "survival_rate": "Survival Rate"
        })

    else:

        df = pd.DataFrame(columns=[
            "Tree ID",
            "Species",
            "Location",
            "Date Planted",
            "Trees Planted",
            "Surviving",
            "Dead",
            "Survival Rate"
        ])

    numeric_columns = [
        "Trees Planted",
        "Surviving",
        "Dead",
        "Survival Rate"
    ]

    for column in numeric_columns:

        df[column] = pd.to_numeric(
            df[column],
            errors="coerce"
        ).fillna(0)

    total_planted = int(df["Trees Planted"].sum())

    total_surviving = int(df["Surviving"].sum())

    total_dead = int(df["Dead"].sum())

    overall_survival = (
        total_surviving / total_planted * 100
        if total_planted > 0 else 0
    )

except Exception as e:

    st.error(f"Unable to load Supabase records: {e}")

    st.stop()


# --------------------------------------------------
# DASHBOARD
# --------------------------------------------------

if page == "Dashboard":

    st.title("Monitoring Dashboard")

    st.write(
        "Overview of tree-growing activities and survival performance."
    )

    st.info(
        "These statistics are generated from the GreenRise "
        "Supabase database."
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Trees Planted",
        f"{total_planted:,}"
    )

    col2.metric(
        "Surviving Trees",
        f"{total_surviving:,}"
    )

    col3.metric(
        "Dead Trees",
        f"{total_dead:,}"
    )

    col4.metric(
        "Survival Rate",
        f"{overall_survival:.2f}%"
    )

    st.divider()

    left, right = st.columns(2)

    with left:

        st.subheader("Tree Survival Overview")

        chart_data = pd.DataFrame({
            "Category": ["Surviving", "Dead"],
            "Number of Trees": [
                total_surviving,
                total_dead
            ]
        })

        st.bar_chart(
            chart_data.set_index("Category")
        )

    with right:

        st.subheader("Species Distribution")

        if not df.empty:

            species_data = (
                df.groupby("Species")["Trees Planted"]
                .sum()
                .to_frame()
            )

            st.bar_chart(species_data)

        else:

            st.info("No tree records available yet.")

    st.divider()

    st.subheader("Recent Monitoring Records")

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )


# --------------------------------------------------
# ADD NEW TREE RECORD
# --------------------------------------------------

elif page == "Add Tree Record":

    st.title("Add New Tree Record")

    st.write(
        "Enter details of a new tree-planting activity."
    )

    with st.form("tree_record_form"):

        tree_id = st.text_input("Tree ID")

        species = st.text_input("Tree Species")

        location = st.text_input("Planting Location")

        date_planted = st.date_input("Date Planted")

        trees_planted = st.number_input(
            "Trees Planted",
            min_value=1,
            step=1
        )

        surviving = st.number_input(
            "Surviving Trees",
            min_value=0,
            step=1
        )

        submitted = st.form_submit_button(
            "Save Tree Record"
        )

    if submitted:

        if not tree_id.strip() or not species.strip() or not location.strip():

            st.error(
                "Please complete all the required fields."
            )

        elif tree_id.strip() in df["Tree ID"].astype(str).str.strip().values:

            st.error(
                "This Tree ID already exists. Use a unique ID."
            )

        elif surviving > trees_planted:

            st.error(
                "Surviving trees cannot exceed trees planted."
            )

        else:

            dead = int(trees_planted - surviving)

            survival_rate = (
                surviving / trees_planted * 100
            )

            try:

                supabase.table("tree_records").insert({

                    "tree_id": tree_id.strip(),

                    "species": species.strip(),

                    "location": location.strip(),

                    "date_planted": date_planted.isoformat(),

                    "trees_planted": int(trees_planted),

                    "surviving": int(surviving),

                    "dead": dead,

                    "survival_rate": round(survival_rate, 2)

                }).execute()

                st.success(
                    "Tree record saved successfully to Supabase!"
                )

                st.rerun()

            except Exception as e:

                st.error(
                    f"Unable to save tree record: {e}"
                )


# --------------------------------------------------
# TREE REGISTER
# --------------------------------------------------

elif page == "Tree Register":

    st.title("Tree Register")

    st.write(
        "View tree species, planting locations and survival records."
    )

    st.info(
        "These records are loaded directly from the GreenRise "
        "Supabase database."
    )

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

    st.subheader("Download Tree Register")

    csv_data = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Download Register as CSV",
        data=csv_data,
        file_name="GreenRise_Tree_Register.csv",
        mime="text/csv"
    )


# --------------------------------------------------
# ABOUT GREENRISE
# --------------------------------------------------

elif page == "About GreenRise":

    st.title("About GreenRise CBO")

    st.write("""
    GreenRise CBO is a youth-led community organisation
    committed to environmental sustainability, climate action
    and community empowerment.
    """)

    st.subheader("Our Mission")

    st.write("""
    To empower communities through environmental restoration,
    sustainable livelihoods and inclusive development.
    """)

    st.subheader("Our Project")

    st.write("""
    The GreenRise Tree Monitoring System supports the planning,
    documentation and monitoring of tree-growing activities.

    It is designed to help track planting records, tree survival,
    species distribution and environmental restoration progress.
    """)

    st.subheader("Project Area")

    st.write("""
    Sensi Ward,
    Kitutu Chache North Constituency,
    Kisii County, Kenya.
    """)

    st.subheader("Our Slogan")

    st.success(
        "People Rise. Nature Revives. Futures Thrive."
    )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.markdown("""
<div class="footer">
    Powered By Mike Mboya #Ajanjalabs
</div>
""", unsafe_allow_html=True)
