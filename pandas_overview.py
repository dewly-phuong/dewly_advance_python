import pandas as pd

class Employee:
    def __init__(self):
        self.data_frame = None

    #Load data from file csv
    def load_data(self, file_name: str):
        self.data_frame = pd.read_csv(file_name)
        return self.data_frame

    #Filter salary > threshold
    def filter_salary(self, threshold: float):
        print("Filter salary")
        filtered_data_frame = self.data_frame[self.data_frame["MucLuong"] >= threshold]
        return filtered_data_frame

    # Groupby department → average salary
    def group_by_department(self):
        print("Group by department")
        grouped_data_frame = self.data_frame.groupby("PhongBan")["MucLuong"].mean()
        return grouped_data_frame

    # Handle missing values
    def handle_missing_values(self):
        print("Handle missing values")
        self.data_frame = self.data_frame.dropna()
        return self.data_frame

    # Sort salary descending
    def sort_salary_descending(self):
        print("Sort salary descending")
        sorted_data_frame = self.data_frame.sort_values(by="MucLuong", ascending=False)
        return sorted_data_frame

    # Tạo cột mới: salary after tax
    def add_column(self, tax: float):
        self.data_frame["LuongSauThue"] = self.data_frame["MucLuong"]*(1-tax/100)
        return self.data_frame

###Test

employee = Employee()
employee.load_data("employee.csv")
print(employee.data_frame)
print("==="*5)

filtered_salary_data_frame = employee.filter_salary(threshold=15000000)
print(filtered_salary_data_frame)

print("==="*5)

grouped_department = employee.group_by_department()
print(grouped_department)
print("==="*5)

sorted_salary_descending = employee.sort_salary_descending()
print(sorted_salary_descending)
print("==="*5)

employee.add_column(7)
print(employee.data_frame)