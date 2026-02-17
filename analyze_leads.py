import pandas as pd

class LeadAnalyzer:
    def __init__(self, csv_file):
        self.df = pd.read_csv(csv_file)

    def display_all_leads(self):
        return self.df

    def filter_by_type(self, lead_type):
        return self.df[self.df['Type'] == lead_type]

    def filter_by_lead_score(self, min_score):
        return self.df[self.df['LeadScore'] >= min_score]

    def sort_by_revenue_potential(self):
        return self.df.sort_values(by='RevenuePotential', ascending=False)

    def generate_summary_report(self):
        summary = {
            'Total Leads': len(self.df),
            'Average Lead Score': self.df['LeadScore'].mean(),
            'Total Revenue Potential': self.df['RevenuePotential'].sum()
        }
        return summary

# Example Usage:
# analyzer = LeadAnalyzer('path_to_csv_file.csv')
# print(analyzer.display_all_leads())
# print(analyzer.filter_by_type('HVAC'))
# print(analyzer.filter_by_lead_score(75))
# print(analyzer.sort_by_revenue_potential())
# print(analyzer.generate_summary_report())
