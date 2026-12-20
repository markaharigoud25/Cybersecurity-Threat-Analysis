# Cybersecurity Threat Analysis
A Python data visualization project and interactive web dashboard based on 500 reproducible, synthetic cyber incidents. This is an educational simulation, not real-world incident intelligence.

## Run Python
```sh
pip install -r requirements.txt
python threat_analysis.py
```
The script prints summaries, exports incidents.csv and creates six charts in threat_analysis.png. All financial amounts are in Indian rupees (lakhs).

## Web prototype
Open index.html directly in a modern browser. It contains the same generated data, four filters, six visualizations and a CSV export. It requires no server or external library. For GitHub Pages, publish the root of the main branch.

## Analysis
- 500 synthetic records; NumPy seed 42
- Seven attack types, six industries, four severity levels and 12 months
- Incident frequency, severity share, monthly trend, industry comparison, heatmap and average loss
- The dashboard is for awareness and learning only; simulated findings do not measure actual threat prevalence.
