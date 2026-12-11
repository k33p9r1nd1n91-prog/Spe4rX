all: scope
scope:
	javac java/ScopeManager.java
	g++ -std=c++17 cpp/scope.cpp -o cpp/scope
run:
	python main.py --help
run-cli:
	python main.py --help
clean:
	rm -f cpp/scope java/*.class
.PHONY: all clean run run-cli
