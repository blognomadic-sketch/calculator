"""Simple CLI calculator"""


def calc(a, op, b):
if op=='+': return a+b
if op=='-': return a-b
if op=='*': return a*b
if op=='/': return a/b if b!=0 else None
raise ValueError('Unsupported op')


if __name__=='__main__':
a = float(input('a: '))
op = input('op (+ - * /): ').strip()
b = float(input('b: '))
print('Result:', calc(a, op, b))
