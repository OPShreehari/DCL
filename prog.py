
"""Simple utility CLI program.

Features:
- greet a user
- add two numbers
- compute factorial
"""

import sys


def greet(name: str) -> str:
	return f"Hello, {name}!"


def add(a: float, b: float) -> float:
	return a + b


def factorial(n: int) -> int:
	if n < 0:
		raise ValueError("factorial() not defined for negative values")
	result = 1
	for i in range(2, n + 1):
		result *= i
	return result


def main(argv=None):
	if argv is None:
		argv = sys.argv[1:]
	if not argv:
		print("Usage: prog.py greet NAME | add A B | fact N")
		return 1

	cmd = argv[0]
	try:
		if cmd == "greet":
			name = argv[1] if len(argv) > 1 else "World"
			print(greet(name))
		elif cmd == "add":
			a = float(argv[1])
			b = float(argv[2])
			print(add(a, b))
		elif cmd in ("fact", "factorial"):
			n = int(argv[1])
			print(factorial(n))
		else:
			print("Unknown command")
			return 2
	except (IndexError, ValueError) as e:
		print(f"Error: {e}")
		return 3
	return 0


if __name__ == "__main__":
	raise SystemExit(main())
