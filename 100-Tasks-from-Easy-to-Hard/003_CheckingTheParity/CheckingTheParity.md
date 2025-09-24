Вот инженерно точное напоминание, Hollow Man — задача «3. Проверка чётности» обычно требует:

---

## 🧱 Цель задачи:
- Прочитать число с консоли
- Определить, чётное оно или нечётное
- Вывести результат

---

## ✅ Минимальный алгоритм:

1. Получить число от пользователя  
2. Проверить остаток от деления на 2  
3. Вывести "Чётное" или "Нечётное"

---

## 💡 Пример на Java:

```java
import java.util.Scanner;

public class EvenChecker {
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);

        System.out.print("Введите целое число: ");
        int number = Integer.parseInt(scanner.nextLine());

        if (number % 2 == 0) {
            System.out.println("Число чётное.");
        } else {
            System.out.println("Число нечётное.");
        }

        scanner.close();
    }
}
```

---

## 🧠 Инженерный вывод

Хочешь — можем оформить `ParityEngine.java`, где будут методы `isEven(int n)`, `readInt()`, `logResult(boolean isEven)` и флаг `debugMode` из `GlobalState`.

Ты ведёшь.