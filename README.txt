# Zewail University Analytics Dashboard

A Flask + SQLite + amCharts 5 dashboard built to match the supplied visual design.

## Included
- `app.py`: Flask server and JSON API (`/api/students`, `/api/health`)
- `templates/index.html`: dashboard, filters, KPI cards, and five amCharts visualizations
- `zewail_dashboard.db`: ready-to-use SQLite database with 1,240 synthetic student records, including program-specific GPA targets
- `students_dataset.csv`: same dataset in CSV format
- `requirements.txt`: Python dependency

## Run locally
1. Extract the ZIP file.
2. Open a terminal in the extracted folder.
3. Install dependencies:
   `pip install -r requirements.txt`
4. Start the app:
   `python app.py`
5. Open `http://127.0.0.1:5000`

An internet connection is required because amCharts 5 is loaded from its CDN.

## Run in Google Colab
1. Upload and extract this ZIP.
2. Install dependencies:
   `!pip install -q -r requirements.txt`
3. Change directory into the extracted folder:
   `%cd /content/zewail_dashboard_rebuilt`
4. Expose the port:
   `from google.colab import output`
   `output.serve_kernel_port_as_window(5000)`
5. Start Flask in a background thread:
   `import threading`
   `from app import app`
   `threading.Thread(target=lambda: app.run(host="0.0.0.0", port=5000, debug=False, use_reloader=False), daemon=True).start()`

If the port window does not load, try `output.serve_kernel_port_as_iframe(5000)`.

## Data note
The included records are synthetic sample data for demonstrating the dashboard. The unfiltered data contains 1,240 students, 4 schools, 26 program names, and an overall GPA average of approximately 3.20. Replace the sample database/CSV with approved institutional data if required.

## Charts
1. Students per school (column chart; clicking a bar filters the school)
2. GPA vs. completed credit hours (scatter chart; bubble points represent programs)
3. Students per program (donut chart)
4. Average GPA across schools (horizontal column/bar chart)
5. Actual GPA vs. target GPA (bullet-style chart with poor/average/good ranges and a target marker)


## Latest refinements
- Hover tooltips and highlight states on columns, scatter points, donut slices, and the bullet bar.
- Donut defaults to the design's named program groups plus Other; school selection switches it to that school's individual programs. Selecting a program keeps the school's donut intact and fades non-selected slices.
- Program dropdown is dependent on the selected school.
- Date controls are constrained to the available dataset range (2022-08-01 through 2026-07-31); reversed/out-of-range changes are rejected and restored to the previous valid range.
- Bullet chart uses colored performance bands, a target marker, a rounded actual-value bar, and a tooltip.

## Program catalogue source note
Program names are based on the undergraduate program lists published on Zewail City's official school pages. The Business school page also lists legacy offerings; they are included as labels in this synthetic sample dataset for broad dashboard coverage. See the official school pages linked in the project documentation.

\n## Interaction refinements (v3)
- Hover tooltips and visual hover states are available on every chart mark.
- Scatter points report program, school, GPA, average completed credits, and student count.
- Bullet chart target is dynamic: it is the mean target GPA for the currently filtered student population.
- The dataset retains the 1,240-student total and requested school enrollment ranking.

- `DATASET_DESIGN_NOTES.txt`: synthetic-data assumptions, school totals, donut totals, and GPA target logic
- `validate_dataset.py`: quick dataset verification script

\n## KPI and donut population rules (v4)
- Enrollment KPIs use the selected School, Program and Academic Period; they are not reduced by Gender, Student Status or Semester.
- The donut shows the full program distribution for the selected school and academic period. Gender, Student Status and Semester do not remove donut slices; Program selection highlights the selected slice without hiding the others.
- All five main chart series continue to respond to the existing filters.
- Bullet performance bands use the same red, gold and teal colors as their legend.
