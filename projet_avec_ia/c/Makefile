CC = gcc
CFLAGS = -Wall -Wextra -O0 -std=c11

# Detection OS pour les libs systeme
ifeq ($(OS),Windows_NT)
    TARGET = sort_benchmark.exe
    LIBS = -lpsapi
    RM = rm -f
else
    CFLAGS += -D_POSIX_C_SOURCE=199309L
    TARGET = sort_benchmark
    LIBS = -lm
    RM = rm -f
endif

all: $(TARGET)

$(TARGET): main.c sorts.c sorts.h
	$(CC) $(CFLAGS) -o $(TARGET) main.c sorts.c $(LIBS)

clean:
	$(RM) sort_benchmark sort_benchmark.exe

.PHONY: all clean
