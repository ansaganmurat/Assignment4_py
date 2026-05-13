from analytics import FileManager, DataLoader, ResultSaver, Report
from analytics.analyser import SleepAnalyser

def main():
    fm = FileManager('students.csv')
    fm.check_file()
    fm.create_output_folder()

    dl = DataLoader('students.csv')
    dl.load()

    from analytics.analyser import DataAnalyser
    analysers = [SleepAnalyser(dl.students), DataAnalyser(dl.students)]

    print("Running all analysers:")
    for a in analysers:
        print(a)
        a.analyse()
        a.print_results()

    saver = ResultSaver(analysers[0].result, 'output/result.json')
    report = Report(analysers[0], saver)
    report.generate()

if __name__ == "__main__":
    main()