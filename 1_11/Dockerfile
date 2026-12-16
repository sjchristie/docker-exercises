# Simple button
## How to start
# Make sure you have java 8 installed
# Build the project with `./mvnw package`
# Run with `java -jar ./target/docker-example-1.1.3.jar`
# The project should open in `8080` and you get a message by pressing the button.

FROM amazoncorretto:8
WORKDIR /app

COPY pom.xml mvnw ./
COPY .mvn .mvn
RUN chmod +x mvnw && ./mvnw dependency:go-offline

COPY src ./src
RUN ./mvnw package -DskipTests

EXPOSE 8080
CMD ["java", "-jar", "./target/docker-example-1.1.3.jar"]

