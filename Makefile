CC = gcc
CFLAGS = -std=c11 -Wall -Wextra -Werror -g -Iinclude
SAN_FLAGS = -fsanitize=address,undefined

SRCDIR = src
INCDIR = include
BUILDDIR = build
BINDIR = bin

TARGET = $(BINDIR)/easycharge
SAN_TARGET = $(BINDIR)/easycharge_san

SOURCES = $(wildcard $(SRCDIR)/*.c)
OBJECTS = $(patsubst $(SRCDIR)/%.c, $(BUILDDIR)/%.o, $(SOURCES))

all: $(TARGET)

$(TARGET): $(OBJECTS)
	@mkdir -p $(BINDIR)
	$(CC) $(CFLAGS) -o $(TARGET) $(OBJECTS) -lm
	@echo "Build finished! Run with: ./$(TARGET)"

$(BUILDDIR)/%.o: $(SRCDIR)/%.c
	@mkdir -p $(BUILDDIR)
	$(CC) $(CFLAGS) -c $< -o $@

sanitize:
	@mkdir -p $(BINDIR)
	$(CC) $(CFLAGS) $(SAN_FLAGS) $(SOURCES) -lm -o $(SAN_TARGET)

test: sanitize
	python3 examples/safe_demo.py $(SAN_TARGET)
	python3 tests/test_persistence.py $(SAN_TARGET)

clean:
	rm -rf $(BUILDDIR) $(BINDIR)

.PHONY: all sanitize test clean