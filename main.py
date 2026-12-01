import streamlit as st
import pandas as pd
import requests

API_URL = "https://sheetdb.io/api/v1/7kd8hrye1fpce"
SHEET = "diesel"

st.title("🚢 Diesel Report")

# --- Data laana ---
def get_all_diesel():
    try:
        r = requests.get(f"{API_URL}?sheet={SHEET}")
        data = r.json()
        rows = []
        for d in data:
            rows.append((int(d["ID"]), d["Barge Name"], d["Date"], int(float(d["Diesel"]))))
        return rows
    except:
        return []

rows = get_all_diesel()

# --- 1. ADD KARNE WALA FORM ---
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
        # Naya ID = Sabse bada ID + 1
        new_id = max([r[0] for r in rows], default=0) + 1
        payload = {"data": [{"ID": str(new_id), "Barge Name": barge, "Date": str(date), "Diesel": str(diesel)}]}
        requests.post(f"{API_URL}?sheet={SHEET}", json=payload)
        st.success("All Entries Save Successfully..!!! 🎉")
        st.rerun()

st.divider()

# --- 2. DATA DIKHANA ---
if len(rows) > 0:
    data = pd.DataFrame(rows, columns=["ID", "Barge Name", "Date", "Diesel"])
    data["Diesel"] = pd.to_numeric(data["Diesel"], errors="coerce").fillna(0)
    data["Sr. No."] = range(1, len(data) + 1)

    st.metric("Total Diesel", f"{int(data['Diesel'].sum())} Ltr")

    st.subheader("All Entries")
    st.dataframe(data[["Sr. No.", "Barge Name", "Date", "Diesel"]], use_container_width=True, hide_index=True)

    # --- 3. EDIT / DELETE ---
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
        payload = {"data": {"Barge Name": new_barge, "Date": new_date, "Diesel": str(new_diesel)}}
        requests.put(f"{API_URL}/ID/{selected_id}?sheet={SHEET}", json=payload)
        st.success("Update ho gaya!")
        st.rerun()
    if delete_btn:
        requests.delete(f"{API_URL}/ID/{selected_id}?sheet={SHEET}")
        st.success("Delete ho gaya!")
        st.rerun()

    st.divider()

    # --- 4. BARGE WISE TOTAL + CHART ---
    st.subheader("Barge Wise Total")
    barge_total = data.groupby("Barge Name")["Diesel"].sum().reset_index()
    st.dataframe(barge_total, hide_index=True)
    st.bar_chart(barge_total.set_index("Barge Name"), color="#FF5733")

    # --- 5. DOWNLOAD ---
    st.download_button("Download Report as CSV", data[["Barge Name", "Date", "Diesel"]].to_csv(index=False), "diesel_report.csv", "text/csv")

else:
    st.info("Abhi koi entry nahi hai!")

st.caption("Diesel Consumption Summary | Updated Daily")
