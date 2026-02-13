CC = gcc
CFLAGS = -Wall -Wextra -O0 -std=c11 -D_POSIX_C_SOURCE=199309L
TARGET = sort_benchmark

all: $(TARGET)

$(TARGET): main.c sorts.c sorts.h
	$(CC) $(CFLAGS) -o $(TARGET) main.c sorts.c -lm

clean:
	rm -f $(TARGET)

.PHONY: all clean