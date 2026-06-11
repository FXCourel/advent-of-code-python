import re

"""
str_to_dic(
    "iyr:2010 ecl:oth pid:455361219-788653 hgt:153cm eyr:2027-55 hcl:#6b5442 byr:1965",
    ["iyr", "ecl", "pid", "hgt", "eyr", "hcl", "byr", "cid"],
    ':',
    ' '
    )
->
    {
        'iyr': ['2010'], 
        'ecl': ['oth'], 
        'pid': ['455361219', '788653'], 
        'hgt': ['153cm'], 
        'eyr': ['2027', '55'], 
        'hcl': ['#6b5442'], 
        'byr': ['1965'],
        'cid': []
    }
"""
def str_to_dic(string, keys, splitData, splitKey, splitValues) -> dict:

    dic = {}
    for k in keys:
        dic[k] = []
    string = re.split(splitData, string)
    for elem in string:
        e = re.split(splitKey, elem)
        dic[e[0]] = re.split(splitValues, e[1])

    return dic