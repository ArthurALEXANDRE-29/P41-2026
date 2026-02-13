JC = javac
JFLAGS = -encoding UTF-8

all: compile

compile: Sorts.java Main.java
	$(JC) $(JFLAGS) Sorts.java Main.java

clean:
	rm -f *.class

.PHONY: all compile clean