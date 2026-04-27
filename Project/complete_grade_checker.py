# ========================================
#  BULLETPROOF GRADE SYSTEM v7.0
#  ✅ Handles ANY file path + emojis!
# ========================================

import pandas as pd
import os
import glob
from datetime import datetime

def get_grade(marks):
    if marks >= 90: return "A+ 🏆"
    elif marks >= 80: return "A  👏"
    elif marks >= 70: return "B  💪"
    elif marks >= 60: return "C  📚"
    elif marks >= 50: return "D  ✅"
    else: return "F  ❌"

def find_all_excel_files():
    """Find ALL Excel files in folder"""
    files = []
    for ext in ['*.xlsx', '*.xls']:
        files.extend(glob.glob(ext))
        files.extend(glob.glob(f'**/{ext}', recursive=True))
    return sorted(set(files))

def process_excel_file(filename):
    """Process ANY Excel file"""
    try:
        # Clean filename
        filename = filename.strip().strip('"\'')
        
        if not os.path.exists(filename):
            print(f"❌ Cannot find: {filename}")
            return None
        
        df = pd.read_excel(filename)
        print(f"✅ Found file: {os.path.basename(filename)}")
        print(f"📊 Students: {len(df)} | Columns: {list(df.columns)}")
        
        # Auto-detect marks columns
        marks_cols = []
        for col in df.columns:
            if col.lower() in ['maths','science','english','hindi','computer','total']:
                marks_cols.append(col)
        
        if len(marks_cols) < 3:
            print("⚠️ Need marks columns (Maths, Science, etc.)")
            return None
        
        # Calculate
        df['Total'] = df[marks_cols].sum(axis=1, skipna=True)
        df['Percentage'] = (df['Total']/500*100).round(2)
        df['Grade'] = df['Percentage'].apply(get_grade)
        df['Status'] = df['Percentage'].apply(lambda x: 'PASS 🥳' if x>=50 else 'FAIL 💔')
        
        return df
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return None

def manual_entry():
    """Manual entry"""
    print("\n👤 MANUAL ENTRY")
    name = input("Name: ").strip().title()
    roll = input("Roll No: ").strip()
    
    marks = []
    subjects = ["Maths", "Science", "English", "Hindi", "Computer"]
    for sub in subjects:
        while True:
            try:
                mark = float(input(f"{sub}: "))
                if 0 <= mark <= 100: 
                    marks.append(mark)
                    break
                print("⚠️ 0-100 only!")
            except:
                print("⚠️ Number only!")
    
    total = sum(marks)
    perc = (total/500)*100
    grade = get_grade(perc)
    
    print(f"\n🎓 {name} ({roll})")
    print(f"📊 {total}/500 = {perc:.1f}%")
    print(f"🏅 {grade}")
    print("✅ PASS" if perc>=50 else "❌ FAIL")

def show_files():
    """Show all Excel files"""
    files = find_all_excel_files()
    if files:
        print("\n📁 EXCEL FILES FOUND:")
        for i, f in enumerate(files, 1):
            print(f"{i}. {f}")
    else:
        print("\n❌ No Excel files found!")

def main():
    print("="*60)
    print("🔥 BULLETPROOF GRADE SYSTEM v7.0")
    print("="*60)
    
    while True:
        print("\n📋 MENU:")
        print("1. 👤 Manual Entry")
        print("2. 📁 Process Excel File")
        print("3. 🔍 Show All Excel Files")
        print("4. 🎩 Auto Generate 9 Students")
        print("0. ❌ Exit")
        
        choice = input("\nChoice: ").strip()
        
        if choice == "1":
            manual_entry()
        
        elif choice == "2":
            filename = input("📁 Enter FULL path or filename: ")
            df = process_excel_file(filename)
            
            if df is not None:
                # Show results
                print("\n📊 RESULTS:")
                for idx, row in df.iterrows():
                    print(f"{idx+1}. {row.get('Name', 'N/A')}: "
                          f"{row['Percentage']:.1f}% - {row['Grade']} ({row['Status']})")
                
                # Auto-save report
                report_name = f"processed_report_{datetime.now().strftime('%H%M%S')}.xlsx"
                df.to_excel(report_name, index=False)
                print(f"\n✅ Report saved: {report_name}")
        
        elif choice == "3":
            show_files()
        
        elif choice == "4":
            # Auto-create 9 students
            data = {
                'Name': ['Aditya','Aman','Deepak','Ajay','Anant','Riya','Priya','Pooja','Sonu'],
                'Roll_No': ['01','02','03','04','05','06','07','08','09'],
                'Maths': [85,67,78,92,49,88,61,95,72],
                'Science': [70,88,56,64,76,73,89,68,84],
                'English': [92,45,83,71,81,66,74,52,67],
                'Hindi': [54,91,69,87,63,82,57,79,93],
                'Computer': [77,62,94,58,95,59,86,71,55]
            }
            df = pd.DataFrame(data)
            df.to_excel("auto_9_students.xlsx", index=False)
            print("✅ Created: auto_9_students.xlsx")
            process_excel_file("auto_9_students.xlsx")
        
        elif choice == "0":
            break
        
        input("\n⏎ Press ENTER...")
    
    print("👋 Bye!")

if __name__ == "__main__":
    main()
