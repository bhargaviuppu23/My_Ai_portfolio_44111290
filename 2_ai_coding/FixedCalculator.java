public class FixedCalculator {

    public static void divide(int a, int b) {
        if (b == 0) {
            System.out.println("Error: Division by zero is not allowed.");
            return;
        }

        int result = a / b;
        System.out.println("Result: " + result);
    }

    public static void main(String[] args) {
        int num1 = 10;
        int num2 = 0;

        divide(num1, num2);
    }
}
