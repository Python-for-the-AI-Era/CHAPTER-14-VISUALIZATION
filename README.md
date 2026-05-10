# CHAPTER 14 — VISUALIZATION

A comprehensive collection of Python visualization examples covering matplotlib, seaborn, and plotly for creating static, statistical, and interactive charts.

## 📁 Project Structure

```
CHAPTER 14 — VISUALIZATION/
├── matplotlib_complete.py      # matplotlib fundamentals and advanced plotting
├── seaborn_plotly.py          # seaborn statistical plots and plotly interactive charts
└── README.md                  # This file
```

## 🚀 Features

### Static Visualization
- **matplotlib**: Foundation library for customizable plots and charts
- **Figure Management**: Subplots, layouts, and figure customization
- **Advanced Plotting**: Custom styles, annotations, and complex visualizations

### Statistical Visualization
- **seaborn**: High-level statistical plotting with beautiful defaults
- **Relationship Plots**: Scatter, line, regression, and faceted plots
- **Distribution Plots**: Histograms, KDE, box plots, and violin plots

### Interactive Visualization
- **plotly Express**: Declarative interactive charts with minimal code
- **plotly Graph Objects**: Full control over interactive visualizations
- **Web Integration**: HTML output and dashboard-ready charts

## 📋 Usage Examples

### matplotlib Fundamentals (`matplotlib_complete.py`)
```python
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

# Basic plotting
fig, ax = plt.subplots(figsize=(10, 6))
ax.plot(x, y, 'b-', linewidth=2, label='Data')
ax.set_xlabel('X axis')
ax.set_ylabel('Y axis')
ax.set_title('Sample Plot')
ax.legend()
ax.grid(True, alpha=0.3)

# Multiple subplots
fig, axes = plt.subplots(2, 2, figsize=(12, 8))
axes[0, 0].plot(x1, y1)
axes[0, 1].scatter(x2, y2)
axes[1, 0].hist(data, bins=30)
axes[1, 1].boxplot([data1, data2, data3])

# Custom styling
plt.style.use('seaborn-v0_8')
plt.rcParams.update({
    'font.size': 12,
    'axes.titlesize': 14,
    'axes.labelsize': 12,
    'xtick.labelsize': 10,
    'ytick.labelsize': 10,
    'legend.fontsize': 10,
})

# Advanced features
# Annotations
ax.annotate('Important point', xy=(x_point, y_point), 
           xytext=(x_text, y_text),
           arrowprops=dict(arrowstyle='->', color='red'))

# Patches and shapes
rect = patches.Rectangle((x, y), width, height, 
                        linewidth=1, edgecolor='r', facecolor='none')
ax.add_patch(rect)

# Twin axes for different scales
ax2 = ax.twinx()
ax2.plot(x, y2, 'r-', alpha=0.7)

# Saving figures
plt.savefig('plot.png', dpi=300, bbox_inches='tight')
plt.savefig('plot.pdf', format='pdf')
```

### seaborn & plotly (`seaborn_plotly.py`)
```python
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go

# Seaborn setup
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

# Plotly Express — declarative interactive charts
fig = px.scatter(df, x="revenue", y="score", color="city", size="users",
                 hover_data=["name"], title="Revenue vs Score", template="plotly_dark")
fig = px.line(df, x="date", y="revenue", color="city", facet_col="year")
fig = px.bar(df, x="city", y="revenue", color="role", barmode="group")
fig = px.choropleth(df, locations="country", color="revenue", locationmode="country names")
fig = px.sunburst(df, path=["region","country","city"], values="revenue")
fig = px.treemap(df, path=["region","country"], values="revenue")
fig.update_layout(height=600, showlegend=True)
fig.write_html("chart.html")

# Plotly graph_objects — full control
fig = go.Figure()
fig.add_trace(go.Scatter(x=x, y=y, mode="lines+markers", name="series"))
fig.add_trace(go.Bar(x=cats, y=vals, marker_color="#00D4C8"))
fig.update_layout(
    title="Dashboard",
    xaxis_title="Month", yaxis_title="Revenue",
    template="plotly_dark",
    hovermode="x unified",
)
```

## 🛠️ Requirements

### Core Visualization Libraries
- **matplotlib**: `pip install matplotlib`
- **seaborn**: `pip install seaborn`
- **plotly**: `pip install plotly`

### Data Handling
- **pandas**: `pip install pandas`
- **numpy**: `pip install numpy`

### Development
- **jupyter**: `pip install jupyterlab`
- **ipywidgets**: `pip install ipywidgets` (for interactive widgets)

## 📚 Learning Objectives

This codebase demonstrates:

1. **matplotlib Mastery**: Figure creation, customization, and advanced plotting
2. **Statistical Visualization**: seaborn's high-level plotting capabilities
3. **Interactive Charts**: plotly for web-ready, interactive visualizations
4. **Data Storytelling**: Effective communication through visualizations
5. **Chart Selection**: Choosing the right visualization for different data types
6. **Styling and Themes**: Professional-looking plots with consistent styling
7. **Export and Sharing**: Saving figures in various formats

## 🔧 Getting Started

1. Install core dependencies:
   ```bash
   pip install matplotlib seaborn plotly pandas numpy
   pip install jupyterlab ipywidgets
   ```

2. Run individual examples:
   ```bash
   python matplotlib_complete.py
   python seaborn_plotly.py
   ```

3. Start Jupyter for interactive exploration:
   ```bash
   jupyter lab
   ```

## 📖 Best Practices Covered

- **Figure Management**: Proper subplot arrangement and figure sizing
- **Color Palettes**: Consistent and accessible color schemes
- **Labeling**: Clear axes labels, titles, and legends
- **Data Density**: Appropriate use of transparency and markers
- **Statistical Integrity**: Accurate representation of uncertainty and distributions
- **Interactive Design**: Hover information and zoom capabilities
- **Export Quality**: High-resolution output for publications

## 🚀 Advanced Topics

- **Custom Colormaps**: Creating brand-specific color schemes
- **Animation**: Dynamic visualizations with matplotlib and plotly
- **Dashboard Integration**: Combining multiple charts in dashboards
- **Geospatial Visualization**: Maps and geographic data representation
- **3D Plotting**: Three-dimensional visualizations
- **Real-time Data**: Live updating charts for streaming data

## 📊 Chart Types Covered

### Statistical Charts
- Scatter plots with regression lines
- Line plots with confidence intervals
- Histograms and density plots
- Box plots and violin plots
- Heatmaps and cluster maps

### Comparative Charts
- Bar charts (grouped and stacked)
- Faceted plots (small multiples)
- Pair plots for multivariate analysis
- Time series with multiple series

### Interactive Charts
- Interactive scatter plots with hover
- Animated transitions
- Zoom and pan capabilities
- Dropdown filters and selectors

## 🤝 Contributing

This is an educational repository. Feel free to:
- Add more visualization examples and chart types
- Improve styling and theme examples
- Add animation and interactive features
- Update documentation with additional use cases
- Share data visualization best practices

---

*Part of a larger educational series on Python data visualization and communication.*

