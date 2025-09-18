import dash
from dash import html, dcc
import pandas as pd
import plotly.express as px

# Load and prepare data
df = pd.read_excel("Dataset 5__Security_Incident_Reports.xlsm", sheet_name="Dataset 5__Security_Incident_Re")
df['report_time'] = pd.to_datetime(df['report_time'])

# Dash app setup
app = dash.Dash(__name__)
app.title = "Security Incident Dashboard"

# Subfeature 1: Avg Response Time by Incident Category
avg_response = df.groupby('category')['response_time_minutes'].mean().reset_index()
bar_chart = px.bar(
    avg_response,
    x='category',
    y='response_time_minutes',
    title='Average Response Time by Incident Category',
    labels={'category': 'Incident Category', 'response_time_minutes': 'Avg. Response Time (min)'},
    color='response_time_minutes',
)

# Subfeature 2: Resolution Status Pie Chart
resolution_pie = px.pie(
    df,
    names='resolution_status',
    title='Incident Resolution Status Breakdown',
    hole=0.3
)

# Subfeature 3: Detection Method Pie Chart
detection_pie = px.pie(
    df,
    names='detected_by',
    title='Detection Source Breakdown',
    hole=0.3
)

# App Layout
app.layout = html.Div([
    html.H1("Security Incident Report Dashboard", style={'textAlign': 'center'}),

    html.H2("Subfeature 1: Response Time Analysis"),
    dcc.Graph(figure=bar_chart),

    html.H2("Subfeature 2: Resolution Status Summary"),
    dcc.Graph(figure=resolution_pie),

    html.H2("Subfeature 3: Detection Method Summary"),
    dcc.Graph(figure=detection_pie)
])

# Run the app
if __name__ == "__main__":
    app.run_server(debug=True)
