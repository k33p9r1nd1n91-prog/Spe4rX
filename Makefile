all: scope
scope:
	javac java/ScopeManager.java
	g++ -std=c++17 cpp/scope.cpp -o cpp/scope
clean:
	rm -f cpp/scope java/*.class
.PHONY: all clean
