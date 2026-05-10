import seaborn as sns, plotly.express as px, plotly.graph_objects as go

# ── Seaborn ───────────────────────────────────────────────
sns.set_theme(style="darkgrid", palette="husl", font_scale=1.2)

# Statistical relationship plots
sns.scatterplot(df, x="revenue", y="score", hue="city", size="users", style="role")
sns.lineplot(df, x="month", y="revenue", hue="city", estimator="mean", errorbar="sd")
sns.regplot(df, x="age", y="revenue", scatter_kws={"alpha": 0.3})
sns.lmplot(df, x="age", y="revenue", hue="city", col="role")   # faceted regression

# Distribution plots
sns.histplot(df, x="score", hue="city", kde=True, bins=20)
sns.kdeplot(df, x="revenue", hue="city", fill=True, alpha=0.3)
sns.ecdfplot(df, x="score")
sns.boxplot(df, x="city", y="revenue", order=sorted_cities, flierprops=dict(ms=3))
sns.violinplot(df, x="city", y="score", inner="quart", cut=0)
sns.stripplot(df, x="city", y="score", jitter=True, alpha=0.5)

# Matrix / categorical
sns.heatmap(corr_matrix, annot=True, fmt=".2f", cmap="coolwarm", center=0, square=True)
sns.clustermap(corr_matrix, cmap="coolwarm", method="ward")
sns.pairplot(df, hue="city", diag_kind="kde", plot_kws={"alpha": 0.5})

# FacetGrid — same plot across subgroups
g = sns.FacetGrid(df, col="city", row="role", height=4)
g.map_dataframe(sns.histplot, x="revenue", kde=True)
g.add_legend()

# ── Plotly Express — declarative interactive charts ───────
fig = px.scatter(df, x="revenue", y="score", color="city", size="users",
                 hover_data=["name"], title="Revenue vs Score", template="plotly_dark")
fig = px.line(df, x="date", y="revenue", color="city", facet_col="year")
fig = px.bar(df, x="city", y="revenue", color="role", barmode="group")
fig = px.choropleth(df, locations="country", color="revenue", locationmode="country names")
fig = px.sunburst(df, path=["region","country","city"], values="revenue")
fig = px.treemap(df, path=["region","country"], values="revenue")
fig.update_layout(height=600, showlegend=True)
fig.write_html("chart.html")

# ── Plotly graph_objects — full control ───────────────────
fig = go.Figure()
fig.add_trace(go.Scatter(x=x, y=y, mode="lines+markers", name="series"))
fig.add_trace(go.Bar(x=cats, y=vals, marker_color="#00D4C8"))
fig.update_layout(
    title="Dashboard",
    xaxis_title="Month", yaxis_title="Revenue",
    template="plotly_dark",
    hovermode="x unified",
)