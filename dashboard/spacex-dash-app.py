
# Import required libraries
import pandas as pd
import dash
from dash import html, dcc
from dash.dependencies import Input, Output
import plotly.express as px


# Read the SpaceX launch dataset
spacex_df = pd.read_csv("spacex_launch_dash.csv")


# Get minimum and maximum payload values
max_payload = spacex_df['Payload Mass (kg)'].max()
min_payload = spacex_df['Payload Mass (kg)'].min()


# Create the Dash application
app = dash.Dash(__name__)

app.title = "SpaceX Launch Records Dashboard"


# Create application layout
app.layout = html.Div(children=[

    # Dashboard title
    html.H1(
        'SpaceX Launch Records Dashboard',
        style={
            'textAlign': 'center',
            'color': '#503D36',
            'font-size': 40
        }
    ),

    # TASK 1: Launch Site Dropdown
    dcc.Dropdown(
        id='site-dropdown',

        options=[
            {'label': 'All Sites', 'value': 'ALL'}
        ] + [
            {'label': site, 'value': site}
            for site in spacex_df['Launch Site'].unique()
        ],

        value='ALL',
        placeholder="Select a Launch Site here",
        searchable=True,
        clearable=False
    ),

    html.Br(),

    # Pie chart
    html.Div(
        dcc.Graph(id='success-pie-chart')
    ),

    html.Br(),

    # Payload range heading
    html.P("Payload range (Kg):"),

    # TASK 3: Payload Range Slider
    dcc.RangeSlider(
        id='payload-slider',

        min=0,
        max=10000,
        step=1000,

        marks={
            i: str(i)
            for i in range(0, 10001, 1000)
        },

        value=[
            max(0, min_payload),
            min(10000, max_payload)
        ]
    ),

    html.Br(),

    # Scatter chart
    html.Div(
        dcc.Graph(
            id='success-payload-scatter-chart'
        )
    )

])


# TASK 2: Pie Chart Callback
@app.callback(
    Output('success-pie-chart', 'figure'),

    Input('site-dropdown', 'value')
)
def get_pie_chart(entered_site):

    if entered_site == 'ALL':

        # Calculate successful launches for each site
        success_df = spacex_df.groupby(
            'Launch Site', as_index=False
        )['class'].sum()

        fig = px.pie(
            success_df,
            values='class',
            names='Launch Site',
            title='Total Successful Launches by Site'
        )

    else:

        # Filter dataset for selected launch site
        filtered_df = spacex_df[
            spacex_df['Launch Site'] == entered_site
        ]

        # Count successful and failed landings
        outcome_df = filtered_df[
            'class'
        ].value_counts().reset_index()

        outcome_df.columns = [
            'class',
            'count'
        ]

        fig = px.pie(
            outcome_df,
            values='count',
            names='class',
            title=f'Success vs Failure for {entered_site}'
        )

    return fig


# TASK 4: Scatter Plot Callback
@app.callback(
    Output(
        'success-payload-scatter-chart',
        'figure'
    ),

    [
        Input('site-dropdown', 'value'),
        Input('payload-slider', 'value')
    ]
)
def get_scatter_chart(
    entered_site,
    payload_range
):

    # Extract selected payload range
    low, high = payload_range

    # Filter records by payload mass
    filtered_df = spacex_df[
        spacex_df['Payload Mass (kg)'].between(
            low, high
        )
    ]

    # Filter records by selected launch site
    if entered_site != 'ALL':

        filtered_df = filtered_df[
            filtered_df['Launch Site'] == entered_site
        ]

    # Create scatter plot
    fig = px.scatter(
        filtered_df,

        x='Payload Mass (kg)',
        y='class',

        color='Booster Version Category',

        hover_data=['Launch Site'],

        title=f'Payload vs Landing Outcome: {entered_site}'
    )

    fig.update_yaxes(
        tickvals=[0, 1],
        title='Landing Outcome (Class)'
    )

    return fig


# Run the Dash application
if __name__ == '__main__':

    app.run(
        host='0.0.0.0',
        port=8050,
        debug=False
    )
