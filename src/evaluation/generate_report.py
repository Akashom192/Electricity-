import os
import subprocess
import pandas as pd

def generate_report(metrics_df):
    tex_file = os.path.join('src', 'evaluation', 'report.tex')
    pdf_file = os.path.join('src', 'evaluation', 'report.pdf')

    # Dynamic content generation
    best_model = metrics_df['RMSE'].idxmin()
    rmse = metrics_df['RMSE'].min()
    mae = metrics_df['MAE'][best_model]
    r2 = metrics_df['R²'][best_model]

    # Write a dynamic tex file with explicit UTF-8 encoding
    with open(tex_file, 'w', encoding='utf-8') as f:
        f.write('\\documentclass[a4paper,12pt]{article}\n')
        f.write('\\usepackage[utf8]{inputenc}\n')
        f.write('\\usepackage[T1]{fontenc}\n')
        f.write('\\usepackage{geometry}\n')
        f.write('\\geometry{a4paper, margin=1in}\n')
        f.write('\\usepackage{amsmath}\n')
        f.write('\\usepackage{graphicx}\n')
        f.write('\\usepackage{caption}\n')
        f.write('\\usepackage{booktabs}\n')
        f.write('\\usepackage{longtable}\n')
        f.write('\\usepackage{fancyhdr}\n')
        f.write('\\pagestyle{fancy}\n')
        f.write('\\fancyhf{}\n')
        f.write('\\fancyhead[L]{Model Performance Report}\n')
        f.write('\\fancyhead[R]{October 13, 2025}\n')
        f.write('\\fancyfoot[C]{\\thepage}\n')

        f.write('\\begin{document}\n')
        f.write('\\title{Model Performance Report}\n')
        f.write('\\author{Your Name}\n')
        f.write('\\date{October 13, 2025}\n')
        f.write('\\maketitle\n')

        f.write('\\section{Introduction}\n')
        f.write('The Random Forest model has been deployed successfully.\n')

        f.write('\\section{Performance Summary}\n')
        f.write('Best Model: ' + str(best_model) + '. Key metrics are below.\n')

        f.write('\\begin{table}[h]\n')
        f.write('\\centering\n')
        f.write('\\begin{tabular}{lc}\n')
        f.write('\\toprule\n')
        f.write('Metric & Value \\\\\n')
        f.write('\\midrule\n')
        f.write('RMSE & ' + str(rmse) + '\\\\\n')
        f.write('MAE & ' + str(mae) + '\\\\\n')
        f.write('R\\textsuperscript{2} & ' + str(r2) + '\\\\\n')
        f.write('\\bottomrule\n')
        f.write('\\end{tabular}\n')
        f.write('\\caption{Model Performance Metrics}\n')
        f.write('\\end{table}\n')

        f.write('\\section{Visualizations}\n')
        f.write('\\includegraphics[width=0.8\\textwidth]{actual_vs_predicted.png}\n')

        f.write('\\end{document}\n')

    print(f"Dynamic tex file generated: {tex_file}")
    try:
        subprocess.run(['pdflatex', '-output-directory=src/evaluation', tex_file], check=True)
        print(f"Report generated: {pdf_file}")
    except subprocess.CalledProcessError as e:
        print(f"Error generating report: {e}")

if __name__ == '__main__':
    # Example usage - use your real model data with names
    metrics_df = pd.DataFrame({
        'RMSE': [1000.0, 500.0, 300.0, 230.58, 250.0],  # Example RMSEs for different models
        'MAE': [300.0, 150.0, 90.0, 69.79, 80.0],       # Example MAEs
        'R²': [0.85, 0.92, 0.95, 0.98896, 0.97]         # Example R² values
    }, index=['Baseline', 'Prophet', 'Linear Regression', 'Random Forest', 'XGBoost'])
    generate_report(metrics_df)