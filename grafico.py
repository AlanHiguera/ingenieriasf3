import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import sys

def generate_static_graph():
    plt.rcParams['agg.path.chunksize'] = 10000

    try:
        file = '../data/NOX-2020-resumed.csv'
        data = pd.read_csv(file, sep='\t')

        data.columns = data.columns.str.replace('"', '', regex=False)

        required_cols = ['Date.Local', 'Time.Local', 'Sample.Measurement']
        if not all(col in data.columns for col in required_cols):
            print(f"Columns found: {data.columns.tolist()}")
            sys.exit(1)

        data['Timestamp'] = pd.to_datetime(data['Date.Local'] + ' ' + data['Time.Local'])

        data.set_index('Timestamp', inplace=True)

        print("Generating graph... This may take a moment.")
        plt.style.use('seaborn-v0_8-whitegrid')
        fig, ax = plt.subplots(figsize=(15, 8))

        ax.plot(data.index, data['Sample.Measurement'], marker='', linestyle='-', color='b', linewidth=0.5)

        ax.set_title('NOX measures over time (2020)', fontsize=16)
        ax.set_xlabel('Date and hour', fontsize=12)
        ax.set_ylabel('Sample measurement (Sample.Measurement)', fontsize=12)

        ax.xaxis.set_major_locator(mdates.MonthLocator())
        ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m'))
        plt.gcf().autofmt_xdate()

        output_path = 'TS-NOX-2020.png'
        plt.savefig(output_path, dpi=300, bbox_inches='tight')
        print(f"Successfully saved: {output_path}")

    except FileNotFoundError:
        print(f"Error: Input file not found. Verify the path: {file}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == '__main__':
    generate_static_graph()