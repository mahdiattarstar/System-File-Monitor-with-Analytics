from service import File_analyser

user_input=input('please type a path for evaluating: ')

def main(user_input):
    runner=File_analyser(user_input)
    gotten_files_sizes=runner.get_files()
    runner.scanned_file(gotten_files_sizes)
    runner.getting_most_duplicate_files(gotten_files_sizes)
    result=runner.getting_largest_files(gotten_files_sizes)
    print(result)

main(user_input)





