import plotly.express as px


def protocol_chart(protocol_distribution):

    protocols = list(protocol_distribution.keys())
    counts = list(protocol_distribution.values())

    figure = px.pie(
        names=protocols,
        values=counts,
        title="Protocol Distribution",
        hole=0.4
    )

    figure.update_layout(
        template="plotly_white",
        height=500
    )

    return figure.to_html(full_html=False)