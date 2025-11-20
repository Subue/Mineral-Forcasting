import pandas as pd
import plotly.express as px
from flask import Flask, render_template, request

# Initialize the Flask app
app = Flask(__name__)

# --- Data Loading ---
# In Flask, we load static data once when the app starts,
# not inside the request-handling function.
try:
    MASTER = "master_ALL_30_MINERALS.csv"
    DEP = "mineral_dependency_report.csv"
    FORE = "final_forecast_comparison.csv"

    # Load dataframes
    dep = pd.read_csv(DEP)  # Loaded as in your original script, though not used
    fore = pd.read_csv(FORE)
    all_master = pd.read_csv(MASTER)
    
    # Get the list of minerals for the dropdown
    minerals_list = fore["Mineral"].unique().tolist()

except FileNotFoundError as e:
    print(f"Error: Missing CSV file. Make sure {e.filename} is in the same directory.")
    print("Flask app cannot start without data files.")
    exit()


# --- Define Routes ---

@app.route('/', methods=['GET', 'POST'])
def index():
    """
    This single route handles both the initial page load (GET)
    and form submissions (POST) when a user selects a mineral.
    """
    
    # Set a default mineral for the first page load
    selected_mineral = minerals_list[0]
    
    # If the user submitted the form, get the new mineral
    if request.method == 'POST':
        selected_mineral = request.form.get('mineral_select')

    # --- Start: Logic copied from your Streamlit app ---
    
    fsel = fore[fore["Mineral"] == selected_mineral].set_index("Year")
    
    # Convert dataframe to HTML for the template
    # We add 'classes' for basic styling
    table_html = fsel.to_html(classes='dataframe table table-striped', border=0)

    # Initialize variables for the plot or info message
    plot_html = None
    info_message = None

    mask = all_master["Commodity"].str.contains(selected_mineral.split("_")[0], case=False, na=False)
    
    if mask.any():
        hist = all_master[mask].groupby("Year", as_index=False)["Value_USD_Million"].sum()

        fig = px.line(hist, x="Year", y="Value_USD_Million", title=f"Historical & Forecasted Value for {selected_mineral}")
        fig.update_traces(name="Historical", line=dict(color="blue"))

        for col, color, dash in [
            ("ARIMA_Forecast", "red", "dash"),
            ("LSTM_Forecast", "green", "dot"),
            ("Hybrid_Forecast", "orange", "longdash")
        ]:
            if col in fsel.columns:
                fig.add_scatter(
                    x=fsel.index,
                    y=fsel[col],
                    mode="lines+markers",
                    name=col.replace("_", " "),
                    line=dict(color=color, dash=dash, width=2)
                )

        fig.update_layout(
            xaxis_title="Year",
            yaxis_title="Import Value (US$ Million)",
            legend_title="Series",
            template="plotly_white"
        )

        # --- Key Conversion ---
        # Instead of st.plotly_chart, we convert the figure to an HTML string.
        # include_plotlyjs='cdn' automatically adds the necessary JavaScript library.
        plot_html = fig.to_html(full_html=False, include_plotlyjs='cdn')

    else:
        # Instead of st.info, we set a message variable
        info_message = "No direct commodity match in master CSV for this mineral. Use the dependency CSV for HSCode-level analysis."

    # --- End: Logic copied from your Streamlit app ---

    # At the end, we pass all our Python variables to the HTML template.
    return render_template(
        'index.html',
        minerals_list=minerals_list,
        selected_mineral=selected_mineral,
        table_html=table_html,
        plot_html=plot_html,
        info_message=info_message
    )

# --- Run the App ---
if __name__ == '__main__':
    # Setting debug=True auto-reloads the server when you save the file
    app.run(debug=True)