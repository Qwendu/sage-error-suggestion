import argparse;
import pathlib;
from parse_error_csv import parse_error_csv;


parser = argparse.ArgumentParser(description = "Turns errors.csv into C .h/.c API");
parser.add_argument('errors_csv', type=pathlib.Path, help="The location of errors.csv file");
parser.add_argument('header_path', type=pathlib.Path, help="Where to output the header file");
parser.add_argument('source_path', type=pathlib.Path, help="Where to output the source file");


args = parser.parse_args();

def add_enum(errors, header_file):
	print("enum SAGE_ERROR {", file=header_file);
	for error in errors:
		print(f"\tERROR_{error.name} = {error.number},", file=header_file);
	print("};", file = header_file);

def add_format_declarations(errors, header_file):
	for error in errors:
		print(f"struct SAGE_ERROR_{error.name}_t {{", file=header_file);
		for i, arg_t in enumerate(error.argument_types):
			print(f"\t{arg_t} ARG{i};", file=header_file);
		print("};", file=header_file);
		print(f"struct SAGE_ERROR_{error.name}_t format_{error.name}({', '.join(error.argument_types)});", file=header_file);

if __name__ == "__main__":
	errors = parse_error_csv(open(args.errors_csv, 'r'));
	header = open(args.header_path, 'w');
	add_enum(errors, header);
	add_format_declarations(errors, header);
	
