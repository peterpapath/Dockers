# Use official GCC image from Alpine (small Linux distribution)
FROM gcc:12

# Copy your source file to the container
COPY hello.c .

# Compile the program
RUN gcc -o hello hello.c

# Set the command to run your program
CMD ["./hello"]
