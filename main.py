import streamlit as st
from model import add_diesel, get_all_diesel, update_diesel, delete_diesel
import pandas as pd

st.title("🚢 Diesel Report")

# --- 1. ADD KARNE WALA FORM - Sirf 1 baar ---
st.subheader("New Entry of Diesel")
with st.form("entry_form", clear_on_submit=True):
    barge = st.text_input("Enter Barge Name")
    date = st.date_input("Select Date")
    diesel = st.number_input("How much Diesel?", min_value=0)
    save = st.form_submit_button("Save")

if save:
    if barge.strip() == "":
        st.warning("Please Enter Barge name..!!")
    else:
        add_diesel(barge, str(date), diesel)
        st.success("All Entries Save Successfully..!!! 🎉")
        st.rerun()

st.divider()

# --- 2. DATA NIKALO ---
rows = get_all_diesel()
data = pd.DataFrame(rows, columns=["ID", "Barge Name", "Date", "Diesel"])

if len(data) > 0:
    data["Diesel"] = pd.to_numeric(data["Diesel"], errors="coerce").fillna(0)
    # Dikhane ke liye Sr. No. 1,2,3 banayenge
    data["Sr. No."] = range(1, len(data) + 1)

    # --- 3. TOTAL - Sirf 1 baar ---
    st.metric("Total Diesel", f"{int(data['Diesel'].sum())} Ltr")

    # --- 4. ALL ENTRIES TABLE - Sirf 1 baar ---
    st.subheader("All Entries")
    st.dataframe(data[["Sr. No.", "Barge Name", "Date", "Diesel"]], use_container_width=True, hide_index=True)

    # --- 5. EDIT / DELETE - Sirf 1 baar ---
    st.subheader("✏️ Edit / 🗑️ Delete")
    options = [f"{row[0]} - {row[1]} - {row[2]} - {row[3]} Ltr" for row in rows]
    selected = st.selectbox("which Entry you want to Update?", options)
    selected_id = int(selected.split(" - ")[0])
    old_data = [r for r in rows if r[0] == selected_id][0]

    with st.form("edit_form"):
        new_barge = st.text_input("Barge Ka Naam", value=old_data[1])
        new_date = st.text_input("Date", value=old_data[2])
        new_diesel = st.number_input("Diesel (Ltr)", value=float(old_data[3]))
        col1, col2 = st.columns(2)
        with col1:
            update_btn = st.form_submit_button("✅ Update Karo")
        with col2:
            delete_btn = st.form_submit_button("🗑️ Delete Karo")

    if update_btn:
        update_diesel(selected_id, new_barge, new_date, new_diesel)
        st.success("Update ho gaya!")
        st.rerun()
    if delete_btn:
        delete_diesel(selected_id)
        st.success("Delete ho gaya!")
        st.rerun()

    st.divider()

    # --- 6. BARGE WISE TOTAL + CHART - Sirf 1 baar ---
    st.subheader("Barge Wise Total")
    barge_total = data.groupby("Barge Name")["Diesel"].sum().reset_index()
    st.dataframe(barge_total, hide_index=True)
    st.bar_chart(barge_total.set_index("Barge Name"), color="#FF5733")

    # --- 7. DOWNLOAD - Sirf 1 baar ---
    st.download_button("Download Report as CSV", data[["Barge Name", "Date", "Diesel"]].to_csv(index=False), "diesel_report.csv", "text/csv")

else:
    st.info("Abhi koi entry nahi hai!")

st.caption("Diesel Consumption Summary | Updated Daily")