"""
Save all reference tables from the paper to Excel format with visible gridlines.
Uses openpyxl to explicitly draw borders around every cell.
"""
import pandas as pd
from pathlib import Path
from openpyxl import load_workbook
from openpyxl.styles import Border, Side
from openpyxl.utils import get_column_letter

# 🔒 Robust path resolution (works regardless of terminal location)
PROJECT_ROOT = Path(__file__).parent.resolve()
TABLES_DIR = PROJECT_ROOT / "outputs" / "tables"
TABLES_DIR.mkdir(parents=True, exist_ok=True)

print(f"📂 Output directory: {TABLES_DIR}\n")

# Define thin border style for visible gridlines
grid_border = Border(
    left=Side(style='thin'),
    right=Side(style='thin'),
    top=Side(style='thin'),
    bottom=Side(style='thin')
)

def save_table_with_gridlines(df, filename, sheet_name="Table"):
    """Saves DataFrame to Excel with explicit borders around all cells."""
    filepath = TABLES_DIR / filename
    
    # 1. Create Excel file via pandas
    with pd.ExcelWriter(filepath, engine='openpyxl') as writer:
        df.to_excel(writer, index=False, sheet_name=sheet_name)
    
    # 2. Load workbook and apply gridlines to the used range
    wb = load_workbook(filepath)
    ws = wb.active
    ws.title = sheet_name
    
    for row in ws.iter_rows(min_row=1, max_row=ws.max_row, max_col=ws.max_column):
        for cell in row:
            cell.border = grid_border
            
    # 3. Auto-adjust column widths for clean presentation
    for col in ws.columns:
        max_length = 0
        col_letter = get_column_letter(col[0].column)
        for cell in col:
            try:
                if cell.value:
                    max_length = max(max_length, len(str(cell.value)))
            except: pass
        ws.column_dimensions[col_letter].width = max_length + 2
        
    wb.save(filepath)
    print(f"✅ Saved with gridlines: {filepath.name}")

# ───────── TABLE 1: Reflector Details ─────────
table1_data = {
    'Parameters': [
        'Elliptical frame', 'Reflector surface area', 'Reflective mirrors',
        'Mirror Make & Model', 'Mirror reflectivity', 'Seasonal tracking',
        'Daily tracking', 'Total weight', 'Shadow-free ground area',
        'Seasonal tracking frequency', 'Allowable wind speed', 'Maximum thermal output'
    ],
    'Value': [
        '5.3 m × 3.8 m', '16 m² (ISO 9488:1999)', '900 Nos (180 × 100 mm)',
        'Saint Gobain, Metalia 031', '0.92 (Wavelength: 0.3–3 μm)', 
        'Telescopic clamp mechanism', 'Gear (15°/h)', '650 kg',
        '35 m² per collector', '3–4 days', '150 km/h', '5.5 kWth'
    ]
}
save_table_with_gridlines(pd.DataFrame(table1_data), "table1_reflector_details.xlsx", "Reflector")

# ───────── TABLE 2: Receiver Dimensional Details ─────────
table2_data = {
    'Parameter': [
        'Diameter of the receiver', 'Height of the receiver', 'Thickness of sheets',
        'Size of the square tube fins', 'Length of the square tube fins',
        'The thickness of the square tube', 'Number of square tube fins',
        'The focal distance of the receiver', 'Receiver material',
        'Square tube material', 'Insulation material', 'Receiver tilt'
    ],
    'Details': [
        '400 mm', '50 mm', '5 mm', '25 mm×25 mm', '60 mm', '2 mm', '23',
        '2700 mm', 'Mild steel', 'Mild steel', 'Glass wool (50 mm thick)', '13°'
    ]
}
save_table_with_gridlines(pd.DataFrame(table2_data), "table2_receiver_dimensions.xlsx", "Receiver")

# ───────── TABLE 3: Instrument Uncertainty ─────────
table3_data = {
    'Measuring Instrument': ['Pyranometer', 'Anemometer', 'K-type thermocouple', 'Flow meter'],
    'Operating range': ['0–4000 W/m²', '0–25 m/s', '−200–1260 °C', '0–0.0555 kg/s'],
    'Uncertainty': ['±20 W/m²', '±0.01 m/s', '±0.5 °C', '±0.0011 kg/s']
}
save_table_with_gridlines(pd.DataFrame(table3_data), "table3_instrument_uncertainty.xlsx", "Instruments")

# ───────── TABLE 5: Measured Results Uncertainty ─────────
table5_data = {
    'Parameters': [
        'Receiver power', 'Dish power', 'Heat transfer coefficient',
        'Nusselt number', 'Thermal efficiency', 'Exergy efficiency'
    ],
    'Uncertainty Value': ['±0.09 kW', '±0.23 kW', '±9.7 W/m².K', '±0.37', '±2.7%', '±0.24%'],
    'Uncertainty percentage(%)': ['±3.4', '±4.5', '±4.0', '±4.5', '±5.7', '±4.9']
}
save_table_with_gridlines(pd.DataFrame(table5_data), "table5_results_uncertainty.xlsx", "Uncertainty")

# ──────── TABLE 6: Cost Details ─────────
table6_data = {
    'Components of the system': [
        'Scheffler-type parabolic dish reflector with a tracking mechanism',
        'Water storage tank and circulation pump',
        'Piping, flow control, and insulation systems',
        'Solar receiver', 'Contingencies', 'The total cost of the system'
    ],
    'Price ($)': ['4897', '245', '122', '184', '61', '5509']
}
save_table_with_gridlines(pd.DataFrame(table6_data), "table6_cost_details.xlsx", "Cost_Breakdown")

# ───────── TABLE 7: Cost Analysis Results ─────────
table7_data = {
    'Parameters': [
        'Mass flow rate, kg/s', 'Annual useful energy, kWh',
        'Annual useful energy cost (AEC), $', 'Cost per kWh, $',
        'Cost per kWh of electricity, $', 'Payback period (PBP), years'
    ],
    '0.025 kg/s': ['0.025', '4095', '532', '0.09', '0.13', '0.7'],
    '0.033 kg/s': ['0.033', '4586', '596', '0.08', '-', '0.6'],
    '0.042 kg/s': ['0.042', '4932', '641', '0.07', '-', '0.57']
}
save_table_with_gridlines(pd.DataFrame(table7_data), "table7_cost_analysis.xlsx", "Cost_Analysis")

# ✅ Final Verification
print(f"\n📊 Summary:")
saved_files = sorted(TABLES_DIR.glob("table*.xlsx"))
print(f"✅ Successfully generated {len(saved_files)} formatted tables:")
for f in saved_files:
    print(f"   - {f.name}")