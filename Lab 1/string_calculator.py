def Add(numbers: str) -> int:
    if numbers == '':
        return 0

    #zamiana znaków nowej lini na przecinek
    numbers = numbers.replace('\n', ',')
    parts = numbers.split(',')
    total = 0

    for p in parts:
        if p == '':
            raise ValueError("Invalid input")

        try:
            value =int(p)
        except:
            raise ValueError("Invalid number")

        if value < 0:
            raise ValueError("Negative number not allowed")

        total += value
    return total