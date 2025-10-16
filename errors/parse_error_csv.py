from dataclasses import dataclass;
import csv;
import ctypes;

@dataclass
class Error:
	number : int;
	name : str;
	format : str;
	argument_types : list;

	def __repr__(self):
		return f"{self.name} (= {self.number}): {self.format}";

def error_from_row(row):
	return Error(
		number = int(row[0]),
		name = row[1],
		format = row[2],
		argument_types = row[3:]
	);

def parse_error_csv(opened_file):
	errors_table = csv.reader(opened_file, delimiter = ',', quotechar = '"');
	header = next(errors_table);
	assert header[0] == "ERROR ID", f"Expected first column to be 'ERROR ID' but was '{header[0]}'";
	assert header[1] == "ERROR NAME", f"Expected second column to be 'ERROR NAME' but was '{header[1]}'";
	assert header[2] == "ERROR TEXT", f"Expected second column to be 'ERROR TEXT' was '{header[1]}'";
	for arg_id, arg in enumerate(header[3:]):
		assert arg == f"ARG{arg_id}", f"Expected argument to be of shape ARG{arg_id} but was {arg}";
	return [error_from_row(row) for row in errors_table];
