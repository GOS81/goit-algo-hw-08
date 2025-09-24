"""
Завдання 1
Напишіть алгоритм (функцію), який знаходить найменше значення у двійковому дереві пошуку або в AVL-дереві. Візьміть будь-яку реалізацію дерева з конспекту чи з іншого джерела.

Завдання 2
Напишіть алгоритм (функцію), який знаходить суму всіх значень у двійковому дереві пошуку або в AVL-дереві. Візьміть будь-яку реалізацію дерева з конспекту чи з іншого джерела.
"""

# AVL-дерево з пошуком найменшого значення


class TreeNode:
    """Клас для вузла дерева"""

    def __init__(self, key):
        self.key = key  # значення вузла
        self.left = None  # ліва дитина
        self.right = None  # права дитина
        self.height = 1  # висота вузла (для AVL)


class AVLTree:
    """Клас AVL-дерева"""

    def __init__(self):
        self.root = None

    def get_height(self, node):
        """Отримати висоту вузла"""
        if not node:
            return 0
        return node.height

    def get_balance(self, node):
        """Отримати баланс вузла (різниця висот лівого та правого піддерев)"""
        if not node:
            return 0
        return self.get_height(node.left) - self.get_height(node.right)

    def rotate_right(self, y):
        """Правий поворот"""
        x = y.left
        temp = x.right

        # Виконуємо поворот
        x.right = y
        y.left = temp

        # Оновлюємо висоти
        y.height = 1 + max(self.get_height(y.left), self.get_height(y.right))
        x.height = 1 + max(self.get_height(x.left), self.get_height(x.right))

        # Повертаємо новий корінь
        return x

    def rotate_left(self, x):
        """Лівий поворот"""
        y = x.right
        temp = y.left

        # Виконуємо поворот
        y.left = x
        x.right = temp

        # Оновлюємо висоти
        x.height = 1 + max(self.get_height(x.left), self.get_height(x.right))
        y.height = 1 + max(self.get_height(y.left), self.get_height(y.right))

        # Повертаємо новий корінь
        return y

    def insert(self, key):
        """Публічний метод для вставки"""
        self.root = self._insert(self.root, key)

    def _insert(self, node, key):
        """Приватний рекурсивний метод для вставки"""
        # 1. Звичайна вставка як в BST
        if not node:
            return TreeNode(key)

        if key < node.key:
            node.left = self._insert(node.left, key)
        elif key > node.key:
            node.right = self._insert(node.right, key)
        else:
            return node

        # 2. Оновлюємо висоту предка
        node.height = 1 + max(self.get_height(node.left), self.get_height(node.right))

        # 3. Отримуємо баланс
        balance = self.get_balance(node)

        # 4. Якщо вузол незбалансований, виконуємо повороти

        # Лівий лівий випадок
        if balance > 1 and key < node.left.key:
            return self.rotate_right(node)

        # Правий правий випадок
        if balance < -1 and key > node.right.key:
            return self.rotate_left(node)

        # Лівий правий випадок
        if balance > 1 and key > node.left.key:
            node.left = self.rotate_left(node.left)
            return self.rotate_right(node)

        # Правий лівий випадок
        if balance < -1 and key < node.right.key:
            node.right = self.rotate_right(node.right)
            return self.rotate_left(node)

        # Повертаємо незмінний вузол
        return node

    # ========== ФУНКЦІЯ ПОШУКУ МІНІМАЛЬНОГО ЗНАЧЕННЯ ==========
    def find_min(self):
        """
        Знаходить найменше значення у AVL-дереві
        """
        if not self.root:
            return None

        return self._find_min_iterative(self.root)

    def _find_min_iterative(self, node):
        """
        Ітеративний пошук найменшого значення
        """
        current = node
        # Йдемо ліворуч доки не знайдемо найлівіший вузол
        while current.left is not None:
            current = current.left
        return current.key

    def _find_min_recursive(self, node):
        """
        Рекурсивний варіант пошуку мінімального значення
        (альтернативна реалізація)
        """
        if node is None:
            return None

        # Якщо немає лівої дитини, то поточний вузол - мінімальний
        if node.left is None:
            return node.key

        # Інакше шукаємо в лівому піддереві
        return self._find_min_recursive(node.left)

    # ========== ФУНКЦІЯ СУМИ ВСІХ ЗНАЧЕНЬ ==========

    def sum_all_values(self):
        """
        Обчислює суму всіх значень у AVL-дереві
        """
        if not self.root:
            return 0

        return self._sum_recursive(self.root)

    def _sum_recursive(self, node):
        """
        Рекурсивно обчислює суму всіх вузлів у піддереві
        """
        if node is None:
            return 0

        # Сума = значення поточного вузла + сума лівого піддерева + сума правого піддерева
        return (
            node.key + self._sum_recursive(node.left) + self._sum_recursive(node.right)
        )

    def _sum_iterative(self, root):
        """
        Альтернативна ітеративна реалізація (використовує стек)
        Можна використати замість рекурсивної для великих дерев
        """
        if not root:
            return 0

        total_sum = 0
        stack = [root]  # Стек для обходу дерева

        while stack:
            current = stack.pop()
            total_sum += current.key

            # Додаємо дітей в стек
            if current.right:
                stack.append(current.right)
            if current.left:
                stack.append(current.left)

        return total_sum


def test_avl_tree():
    """Тестування AVL-дерева та пошуку мінімального значення"""

    print("=== Тестування AVL-дерева ===\n")

    # Створюємо дерево
    avl = AVLTree()

    # Тест на порожньому дереві
    print("1. Тест на порожньому дереві:")
    print(f"   Мінімальне значення: {avl.find_min()}")

    # Додаємо елементи
    values = [50, 30, 70, 20, 40, 60, 80, 10, 25, 35]
    print("2. Додаємо елементи:", values)

    for value in values:
        avl.insert(value)
        print(f"   Додано {value}, поточний мінімум: {avl.find_min()}")

    print()

    # Результати
    print("\n4. Підсумки:")
    print(f"   Мінімальне значення: {avl.find_min()}")

    # Тест з від'ємними числами
    print("\n=== Тест з від'ємними числами ===")
    avl2 = AVLTree()
    negative_values = [-10, 5, -20, 15, -5, 0, -15]

    for value in negative_values:
        avl2.insert(value)

    print("Значення:", negative_values)
    print(f"Мінімум: {avl2.find_min()}")

    # Демонстрація різниці між рекурсивною та ітеративною версіями
    print("\n=== Порівняння методів обчислення суми ===")
    print(f"Рекурсивний метод: {avl.sum_all_values()}")
    print(f"Ітеративний метод: {avl._sum_iterative(avl.root)}")
    print(
        "Результати однакові!"
        if avl.sum_all_values() == avl._sum_iterative(avl.root)
        else "Помилка!"
    )


if __name__ == "__main__":
    test_avl_tree()
