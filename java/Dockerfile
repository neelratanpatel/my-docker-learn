# 1. Use an OpenJDK image as the base
FROM eclipse-temurin:17-jdk

# 2. Set the working directory inside the container
WORKDIR /app

# 3. Copy your Java file into the container
COPY myapp.java .

# 4. Compile the Java code
RUN javac myapp.java

# 5. Run the compiled program
CMD ["java", "myapp"]