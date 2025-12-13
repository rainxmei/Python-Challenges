class OCR:
    digit = {
        (" _ ","| |","|_|","   "): "0",
        ("   ","  |","  |","   "): "1",
        (" _ "," _|","|_ ","   "): "2",
        (" _ "," _|"," _|","   "): "3",
        ("   ","|_|","  |","   "): "4",
        (" _ ","|_ "," _|","   "): "5",
        (" _ ","|_ ","|_|","   "): "6",
        (" _ ","  |","  |","   "): "7",
        (" _ ","|_|","|_|","   "): "8",
        (" _ ","|_|"," _|","   "): "9"

    }
    def read_one_digit(self, lines):
        
        pattern = (lines[0],lines[1],lines[2],lines[3])

        return self.digit.get(pattern,"?")
    
    def read_one_line(self,line):
        result = ""
        num_digits = len(line[0]) // 3
        
        for i in range(num_digits):
            digit_line = [
                line[0][i*3 : i*3+3],
                line[1][i*3 : i*3+3],
                line[2][i*3 : i*3+3],
                line[3][i*3 : i*3+3],
            ]

            digit = self.read_one_digit(digit_line)
            result += digit

        return result
    
    def read_multiple_line(self,grid):
        result = []

        for i in range(0,len(grid),4):
            one_line = grid[i:i+4]
            numbers = self.read_one_line(one_line)
            result.append(numbers)

        return ",".join(result)

ocr = OCR()

digit_1 = [
    "   ",
    "  |", 
    "  |",
    "   "
]

line_12 = [
    " _     _  _     _  _  _  _  _ ",
    "| |  | _| _||_||_ |_   ||_||_|",
    "|_|  ||_  _|  | _||_|  ||_| _|",
    "                              "
]

multi_line_grid = [
    "    _  _ ",
    "  | _| _|",
    "  ||_  _|", 
    "         ",
     
    "    _  _ ",
    "|_||_ |_ ",
    "  | _||_|",
    "         ",
    
    " _  _  _ ",
    "  ||_||_|",
    "  ||_| _|",
    "         "
]

print(ocr.read_one_digit(digit_1))
print(ocr.read_one_line(line_12))
print(ocr.read_multiple_line(multi_line_grid))
    