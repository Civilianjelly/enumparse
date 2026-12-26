import enumparse


def test_normalise_dedupes_case_insensitive():
    normalise_example = [
        "james",
        "svc-admin",
        "James",
        "JAMES",
        "robin.doe",
        "Svc-Admin",
    ]
    normalise_output = ["james", "svc-admin", "robin.doe"]
    normalise_test = enumparse.normalise(normalise_example)
    assert normalise_test == normalise_output

def test_normalise_empty_input():
    normalise_empty_example = []
    normalise_empty_output = []
    normalise_empty_test = enumparse.normalise(normalise_empty_example)
    assert normalise_empty_test == normalise_empty_output


def test_kerbrute_extractor():
    kerbrute_example = """
    2026/12/03 19:12:40 >  Using KDC(s):
    2026/12/03 19:12:40 >  	spookysec.local:88
    2026/12/03 19:12:43 >  [+] VALID USERNAME:	 james@spookysec.local
    2026/12/03 19:12:44 >  [+] VALID USERNAME:	 svc-admin@spookysec.local
    2026/12/03 19:12:45 >  [+] VALID USERNAME:	 James@spookysec.local
    2026/12/03 19:12:46 >  [+] VALID USERNAME:	 robin.doe@spookysec.local
    2026/12/03 19:12:48 >  Done! Tested 100 usernames (4 valid) in 3.456 seconds
     """
    kerbrute_output = ["james", "svc-admin", "James", "robin.doe"]
    kerbrute_test = enumparse.extract_kerbrute(kerbrute_example)
    assert kerbrute_test == kerbrute_output

def test_newline_formatting():
    newline_example = ["administrator", "svc-admin", "james"]
    newline_output = "administrator\nsvc-admin\njames"
    newline_test = enumparse.newline_format(newline_example)
    assert newline_test == newline_output

def test_newline_empty_input():
    newline_empty_input_example = []
    newline_empty_input_output = ""
    newline_empty_input_test = enumparse.newline_format(newline_empty_input_example)
    assert newline_empty_input_test == newline_empty_input_output

def test_newline_single_item():
    newline_single_item_example = ["james"]
    newline_single_item_output = "james"
    newline_single_item_test = enumparse.newline_format(newline_single_item_example)
    assert newline_single_item_test == newline_single_item_output