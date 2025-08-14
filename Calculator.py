import streamlit as st

st.title("Salary Estimator")

st.markdown(
    """
    This calculator provides an estimate of your salary as a Werkstudent based on the hours you worked.
    Please fill in the fields below. All values are for estimation purposes only.
    """
)

weekday_hours = st.number_input(
    "How many hours did you work on weekdays?", min_value=0.0, step=0.1, format="%.2f", value=None
)
saturday_hours = st.number_input(
    "How many hours did you work on Saturday?", min_value=0.0, step=0.1, format="%.2f", value=None
)
sunday_hours = st.number_input(
    "How many hours did you work on Sunday?", min_value=0.0, step=0.1, format="%.2f", value=None
)

overtime = st.checkbox("Did you get overtime?")
if overtime:
    holiday = st.checkbox("Was the overtime on a holiday?")
    overtime_hours = st.number_input(
        "Overtime hours:", min_value=0.0, step=0.1, format="%.2f", value=None
    )
else:
    holiday = False
    overtime_hours = 0.0

bonus = st.number_input(
    "How much bonus did you get?", min_value=0.0, step=0.1, format="%.2f", value=None
)

# Hesaplama, boş değerleri kontrol ederek 0 kabul ediyoruz
x = (weekday_hours or 0) * 15.38
y = (saturday_hours or 0) * 21.532
R = (x + y) * 0.8
z = (sunday_hours or 0) * 21.532
Total = R + z

if overtime:
    if holiday:
        Total += (overtime_hours or 0) * 26.24
    else:
        Total += (overtime_hours or 0) * 16.99

Total += (bonus or 0) * 0.8

st.write("### Breakdown")
st.write(f"Weekday pay: {x:.2f} €")
st.write(f"Saturday pay: {y:.2f} €")
st.write(f"R (0.8×): {R:.2f} €")
st.write(f"Sunday pay: {z:.2f} €")
st.write(f"Overtime pay included")
st.write(f"Bonus added (0.8×): {(bonus or 0) * 0.8:.2f} €")
st.write(f"### Estimated total salary: {Total:.2f} €")

st.markdown(
    """
    ---
    **Disclaimer:** This is not an official application.  
    This calculator is provided for informational purposes only for Werkstudent employees to estimate their average salary.  
    Actual earnings may vary, and errors in the calculations are possible.  
    Use at your own discretion.
    """
)
