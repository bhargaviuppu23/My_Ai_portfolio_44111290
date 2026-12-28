# AI Coding – Bug Detection and Fixing

## Project: Java Calculator

### 1. Objective
Demonstrate how AI assistance can support debugging by identifying a programming error, explaining its cause, and suggesting a fix.

### 2. Buggy code
`BuggyCalculator.java` attempts integer division without checking the divisor.

### 3. Bug identified
When the divisor is zero, Java throws an `ArithmeticException` with the message `/ by zero`.

### 4. Why the bug occurred
The original `divide` method directly evaluates `a / b`. It does not validate the divisor before performing the operation.

### 5. Fix
`FixedCalculator.java` checks whether `b == 0` before division. If it is zero, the program prints a clear error message and returns without dividing.

### 6. Test cases

| First number | Second number | Expected result |
|---:|---:|---|
| 10 | 2 | `Result: 5` |
| 10 | 0 | `Error: Division by zero is not allowed.` |
| 20 | 4 | `Result: 5` |

### 7. How AI helped
AI assistance was used to explain the exception, identify the missing validation, and suggest a safer implementation. The developer must still compile and test the suggested code.

### 8. How to run

Compile and run the buggy example:

```bash
javac BuggyCalculator.java
java BuggyCalculator
```

It is expected to terminate with an `ArithmeticException` because the test divisor is zero.

Compile and run the fixed example:

```bash
javac FixedCalculator.java
java FixedCalculator
```

Expected output:

```text
Error: Division by zero is not allowed.
```

To test a successful division, change `num2` to `2` in `FixedCalculator.java`. The expected output is `Result: 5`.

### 9. What I learned
I learned that input validation prevents avoidable runtime errors. I also learned how to read an exception, identify the cause, apply a fix, and verify the result with different test cases.

### 10. Evidence
Add screenshots of the actual terminal output for both the buggy and fixed programs before submitting this work.
