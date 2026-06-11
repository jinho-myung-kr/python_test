"""간단한 계산기 앱 (클래스 미사용, 함수 기반)."""


def add(a, b):
    """덧셈."""
    return a + b


def subtract(a, b):
    """뺄셈."""
    return a - b


def multiply(a, b):
    """곱셈."""
    return a * b


def divide(a, b):
    """나눗셈. 0으로 나누면 ValueError 발생."""
    if b == 0:
        raise ValueError("0으로 나눌 수 없습니다.")
    return a / b


OPERATIONS = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
}


def calculate(a, operator, b):
    """두 수와 연산자를 받아 계산 결과를 반환."""
    operation = OPERATIONS.get(operator)
    if operation is None:
        raise ValueError(f"지원하지 않는 연산자입니다: {operator}")
    return operation(a, b)


def parse_number(text):
    """문자열을 숫자(int 또는 float)로 변환."""
    try:
        return int(text)
    except ValueError:
        return float(text)


def main():
    """콘솔 기반 계산기 실행 루프."""
    print("간단한 계산기 (종료하려면 q 입력)")
    print("사용 가능한 연산자: + - * /")

    while True:
        first = input("\n첫 번째 숫자: ").strip()
        if first.lower() == "q":
            print("계산기를 종료합니다.")
            break

        operator = input("연산자 (+, -, *, /): ").strip()
        second = input("두 번째 숫자: ").strip()

        try:
            a = parse_number(first)
            b = parse_number(second)
            result = calculate(a, operator, b)
            print(f"결과: {a} {operator} {b} = {result}")
        except ValueError as error:
            print(f"오류: {error}")


if __name__ == "__main__":
    main()
