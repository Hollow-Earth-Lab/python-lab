Задача «5. Калькулятор с `switch`» требует:

---

## 🧱 Цель задачи:
- Прочитать два числа и оператор (`+`, `-`, `*`, `/`)  
- Использовать `switch` для выбора операции  
- Вывести результат

---

## ✅ Минимальный алгоритм:

1. Получить два числа от пользователя  
2. Получить символ операции (`+`, `-`, `*`, `/`)  
3. Использовать `switch` для выбора действия  
4. Вычислить и вывести результат  
5. Обработать недопустимые операции (`default`)

---

## 💡 Пример на Java:

```java
import java.util.Scanner;

public class CalculatorSwitch {
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);

        System.out.print("Введите первое число: ");
        double a = Double.parseDouble(scanner.nextLine());

        System.out.print("Введите второе число: ");
        double b = Double.parseDouble(scanner.nextLine());

        System.out.print("Введите операцию (+, -, *, /): ");
        String op = scanner.nextLine();

        switch (op) {
            case "+":
                System.out.println("Результат: " + (a + b));
                break;
            case "-":
                System.out.println("Результат: " + (a - b));
                break;
            case "*":
                System.out.println("Результат: " + (a * b));
                break;
            case "/":
                if (b != 0) {
                    System.out.println("Результат: " + (a / b));
                } else {
                    System.out.println("Ошибка: деление на ноль");
                }
                break;
            default:
                System.out.println("Недопустимая операция");
        }

        scanner.close();
    }
}
```
