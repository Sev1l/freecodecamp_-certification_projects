##Build an Arithmetic Formatter Project

'''

def arithmetic_arranger(problems, show_answers=False):
    
    #return problems
    # Error
    summ = 0
    for i in problems:
        problem = i
        summ += 1
        k = 0
        r = 0
        operand = ''

        for z in range(len(problem)):
            j = problem[z]
            if j == '+' or j == '-':
                k += 1
            if j.isalpha():
                r += 1
            if j != ' ' and j != '+' and j != '-':
                operand += j
            else:
                if len(operand) <= 4:
                    operand = ''
                else:
                    return 'Error: Numbers cannot be more than four digits.'
        if len(operand) > 4:
            return 'Error: Numbers cannot be more than four digits.'

        if r != 0:
            return 'Error: Numbers must only contain digits.'
        if k == 0:
            return "Error: Operator must be '+' or '-'."
    if summ > 5:
        return 'Error: Too many problems.'
    
    # Correct
    first_line = ''
    second_line = ''
    line_line = ''
    result_line = ''
    main_result = ''
    for i in problems:
        problem = i
        first = ''
        second = ''
        operator = ''
        j = 0
        while problem[j] != ' ':
            first += problem[j]
            j += 1
        operator = problem[j+1]
        second = problem[j+3:]
        if operator == '+':
            result = int(first)+int(second)
        else:
            result = int(first)-int(second)
        the_longest = ''

        if len(first) > len(second): 
            first = ' ' + first          
            while len(second) != len(first):
                second = " " + second
            second = operator + second
            first = ' ' + first
            the_longest = first


        else:
            second = operator + ' ' + second
            while len(second) != len(first):
                first = " " + first
            the_longest = second
        line = ''
        for z in range(len(the_longest)):
            line += '-'
        result = str(result)
        while len(result) != len(the_longest):
            result = ' ' + result
        first_line += first + '    '
        second_line += second + '    '
        line_line += line + '    '
        result_line += result + '    '
    length = len(first_line)
    new = length - 4
    main_result = first_line[:new] +'\n' + second_line[:new] + '\n' + line_line[:new]
    if show_answers == True:
        main_result += '\n' + result_line[:new]    
        
            
        
   
    return main_result

            

print(f'\n{arithmetic_arranger(["32 + 698", "3801 - 2", "45 + 43", "123 + 49", "1 - 3801"])}')


'''
