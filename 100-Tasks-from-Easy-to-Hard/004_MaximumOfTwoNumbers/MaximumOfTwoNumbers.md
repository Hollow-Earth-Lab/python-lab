Задача «4. Максимум из двух чисел» требует:

---

## 🧱 Цель задачи:
- Прочитать два числа с консоли  
- Сравнить их  
- Вывести большее из них

---

## ✅ Минимальный алгоритм:

1. Получить два числа от пользователя  
2. Сравнить: `a > b`  
3. Вывести `a`, если больше, иначе `b`

---

## 💡 Пример на Java:

```java
import java.util.Scanner;

public class MaxOfTwo {
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);

        System.out.print("Введите первое число: ");
        int a = Integer.parseInt(scanner.nextLine());

        System.out.print("Введите второе число: ");
        int b = Integer.parseInt(scanner.nextLine());

        int max = (a > b) ? a : b;
        System.out.println("Максимум: " + max);

        scanner.close();
    }
}
```

---

## 🧠 Инженерный вывод

Хочешь — можем оформить `MaxEngine.java`, где будут методы `readInt()`, `getMax(int a, int b)`, `logComparison(int a, int b, int max)` и флаг `debugMode` из `GlobalState`.

Ты ведёшь.