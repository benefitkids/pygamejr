# Sokoban: планируем десять цветных доставок

Десять головоломок учат планированию с двумя-четырьмя ящиками: доступу со стороны толчка, порядку доставки, обходам и временной парковке. Это отдельная серия от коротких [упражнений на условия](conditions_ru.md). У каждой одна фиксированная расстановка. Допустимы последовательность и постоянные `for`, включая вложенные; `if/else` и искусственные варианты не требуются. До кода отметьте, где герой должен стоять для каждого толчка. Дойти до ящика мало: нужна сторона, противоположная направлению доставки.

Обведённый тайл с маленьким ящиком — цель, не ромб и не монета. Для победы каждый ящик должен стоять на цели своего цвета, а все цели должны быть заполнены. Герою не нужно заканчивать на особой клетке. Вне своей цели ящик приглушённый, включая цель чужого цвета; на своей цели он яркий. Яркость меняет вид, но не цвет и не подвижность до общей победы. После снятия ящик снова приглушённый.

`player.push()` сдвигает соседний ящик и героя на клетку. Толчок без ящика, в стену/границу или другой ящик приводит к проигрышу без изменения их логических позиций. Шаг в стену/границу или ящик тоже приводит к проигрышу. `player.reset()` восстанавливает выбранный старт, направление RIGHT, цвета и состояние завершения после части пути, проигрыша или победы. Начинается новый запуск; полностью решённый пользовательский старт сразу побеждает снова. `on_complete` получает один результат за запуск. Авторские карты не решены полностью на старте.

Координаты `(x,y)` от 0 до 7: x вправо, y вниз. Клетка 64 пикселя, окно 512×512. В геометрии `#` — стена, `.` — пол, `>` — Spawn с начальным направлением RIGHT. Ящики и цели — отдельные слои: таблицы задают все цветные позиции, включая цели под ящиками или героем. Цвета в API: `brown` — коричневый, `red` — красный, `blue` — синий, `green` — зелёный, `gray` — серый.

## Каталог упражнений

### 1. Сначала дальняя цель

**Задание:** Доставьте оба цвета в узкую верхнюю полосу.

**Подсказка:** Проверьте, не закроет ли окончательная ближняя доставка дальнюю цель.

```text
########
#....###
#.>....#
#....###
#....###
#....###
#....###
########
```

**Цели (все расстановки):** red (6,2); blue (5,2).

| Расстановка | Начальные ящики |
| --- | --- |
| `main` | red (3,2); blue (3,4) |

[Демо для запуска](../../demo/codomir/sokoban/map1.py).

### 2. Освободить дверной проём

**Задание:** Переместите оба цвета между комнатами, не перекрыв дверной проём.

**Подсказка:** Продумайте, где стоять для следующего толчка через проход шириной в две клетки.

```text
########
#...#..#
#...#..#
#..>...#
#......#
#...#..#
#...#..#
########
```

**Цели (все расстановки):** red (5,2); blue (6,4).

| Расстановка | Начальные ящики |
| --- | --- |
| `main` | red (4,3); blue (3,4) |

[Демо для запуска](../../demo/codomir/sokoban/map2.py).

### 3. Снять с цели и вернуть

**Задание:** Проведите синий через коридор и верните красный.

**Подсказка:** Яркий ящик можно двигать, пока другая цель не заполнена.

```text
########
#..#...#
#..#...#
#.>....#
#..#...#
#..#...#
########
########
```

**Цели (все расстановки):** red (3,3); blue (6,3).

| Расстановка | Начальные ящики |
| --- | --- |
| `main` | red (3,3); blue (2,4) |

[Демо для запуска](../../demo/codomir/sokoban/map3.py).

### 4. Три цвета в тесной комнате

**Задание:** Доставьте красный, синий и зелёный вокруг препятствий.

**Подсказка:** Перед занятием цели продумайте сторону толчка на каждом повороте.

```text
########
#......#
#..#...#
#>.....#
#....#.#
#......#
########
########
```

**Цели (все расстановки):** red (4,2); blue (4,5); green (2,2).

| Расстановка | Начальные ящики |
| --- | --- |
| `main` | red (2,3); blue (4,3); green (3,4) |

[Демо для запуска](../../demo/codomir/sokoban/map4.py).

### 5. Временная боковая парковка

**Задание:** Освободите путь красному, затем верните синий и доставьте зелёный.

**Подсказка:** Проверьте, можно ли сдвинуть синий с цели в сторону и позднее вернуть.

```text
########
#.....##
#...#..#
#.>....#
#......#
#...#.##
#...#..#
########
```

**Цели (все расстановки):** red (6,3); blue (5,3); green (2,2).

| Расстановка | Начальные ящики |
| --- | --- |
| `main` | red (3,3); blue (5,3); green (2,4) |

[Демо для запуска](../../demo/codomir/sokoban/map5.py).

### 6. Обойти центральный остров

**Задание:** Доставьте три цвета, меняя сторону толчка обходом острова.

**Подсказка:** Найдите пеший обход центральных стен.

```text
########
#......#
#...>..#
#..##..#
#..##..#
#......#
#......#
########
```

**Цели (все расстановки):** red (2,1); blue (6,4); green (2,6).

| Расстановка | Начальные ящики |
| --- | --- |
| `main` | red (3,2); blue (5,3); green (2,4) |

[Демо для запуска](../../demo/codomir/sokoban/map6.py).

### 7. Доставка между комнатами

**Задание:** Перевезите красный в верхнюю комнату, синий в нижнюю и поставьте зелёный.

**Подсказка:** Оставьте место, чтобы зайти за ящик в соединении комнат.

```text
########
#...####
#....###
#....>##
##.....#
####...#
####...#
########
```

**Цели (все расстановки):** red (2,1); blue (6,5); green (4,6).

| Расстановка | Начальные ящики |
| --- | --- |
| `main` | red (5,4); blue (4,3); green (5,5) |

[Демо для запуска](../../demo/codomir/sokoban/map7.py).

### 8. Пересекающиеся маршруты

**Задание:** Завершите три доставки с пересекающимися маршрутами.

**Подсказка:** Свободная цель ещё не означает доступ к стороне толчка.

```text
########
##....##
##....##
#......#
#..>...#
##....##
##....##
########
```

**Цели (все расстановки):** red (2,2); blue (5,3); green (3,5).

| Расстановка | Начальные ящики |
| --- | --- |
| `main` | red (4,2); blue (3,3); green (2,2) |

[Демо для запуска](../../demo/codomir/sokoban/map8.py).

### 9. Четыре цвета на погрузочной площадке

**Задание:** Расставьте четыре цвета вокруг колонн площадки.

**Подсказка:** Сохраняйте доступ за оставшиеся ящики.

```text
########
##....##
#......#
#..#...#
#...#>.#
#......#
##....##
########
```

**Цели (все расстановки):** brown (2,2); red (5,2); blue (2,5); gray (5,5).

| Расстановка | Начальные ящики |
| --- | --- |
| `main` | brown (2,5); red (4,2); blue (4,5); gray (5,3) |

[Демо для запуска](../../demo/codomir/sokoban/map9.py).

### 10. Финальный склад с узкой разгрузочной полосой

**Задание:** Завершите четыре доставки, сохранив доступ вдоль разгрузочной полосы.

**Подсказка:** Сравнивайте окончательные доставки красного и синего, а не первое занятие цели.

```text
########
#.....##
#......#
#.....##
#....>##
#.....##
#.....##
########
```

**Цели (все расстановки):** red (6,2); blue (5,2); brown (2,5); gray (4,5).

| Расстановка | Начальные ящики |
| --- | --- |
| `main` | red (5,3); blue (2,2); brown (3,3); gray (3,4) |

[Демо для запуска](../../demo/codomir/sokoban/map10.py).

## Что означают числа

Выполненные команды считают шаги, повороты и толчки с развёрнутыми циклами. Число строк описывает написанную программу. Минимум толчков не учитывает ходьбу и повороты и не доказывает минимум обычных команд. Эталоны учат планам и не обязаны достигать минимумов. Поиск обычных команд для карт 9 и 10 ограничен временем; точный минимум там не заявляется.

| Карта | Команд эталона | Точный минимум команд | Точный минимум толчков |
| --- | --- | --- | --- |
| 1 | 38 | 22 | 7 |
| 2 | 23 | 13 | 5 |
| 3 | 54 | 50 | 11 |
| 4 | 44 | 28 | 8 |
| 5 | 45 | 37 | 7 |
| 6 | 59 | 38 | 8 |
| 7 | 81 | 79 | 14 |
| 8 | 50 | 33 | 8 |
| 9 | 61 | Не установлен | 8 |
| 10 | 65 | Не установлен | 10 |

## Читаем план по настоящим толчкам

Номера команд считают повороты, шаги и толчки. Полные программы ниже в разделе преподавателя. [Отчёт проверки](colored-targets-verification.md) сохраняет реальные состояния и кадры. Это наблюдаемые стратегии эталонов; только для карт 3 и 5 также доказана необходимость сдвига начального правильно стоящего ящика полным поиском с замороженным ящиком.

### 1

Красный заканчивает в (6,2) раньше синего в (5,2). Синий посещает полосу раньше, но окончательная ближняя доставка позже. Так сохраняется доступ к дальней цели: отличайте временное занятие от окончательной доставки.

| Команда | Ящик | Перемещение |
| --- | --- | --- |
| 5 | blue | (3,4) → (4,4) |
| 11 | blue | (4,4) → (4,3) |
| 19 | red | (3,2) → (4,2) |
| 20 | red | (4,2) → (5,2) |
| 21 | red | (5,2) → (6,2) |
| 32 | blue | (4,3) → (4,2) |
| 38 | blue | (4,2) → (5,2) |

![Проверенный манёвр](images/sokoban1-first-delivery.png)

### 3

Красный начинает на (3,3), в одноклеточном соединении. Уберите его, проведите синий к (6,3), затем подойдите к красному справа для возврата на (3,3). С неподвижным красным карта нерешаема.

| Команда | Ящик | Перемещение |
| --- | --- | --- |
| 1 | red | (3,3) → (4,3) |
| 2 | red | (4,3) → (5,3) |
| 8 | red | (5,3) → (5,4) |
| 20 | blue | (2,4) → (2,3) |
| 26 | blue | (2,3) → (3,3) |
| 27 | blue | (3,3) → (4,3) |
| 28 | blue | (4,3) → (5,3) |
| 29 | blue | (5,3) → (6,3) |
| 42 | red | (5,4) → (4,4) |
| 48 | red | (4,4) → (4,3) |
| 54 | red | (4,3) → (3,3) |

![Проверенный манёвр](images/sokoban3-removed.png)

### 5

Синий правильно стоит на (5,3), но занимает путь красного к (6,3). Припаркуйте синий в стороне, доставьте красный и зайдите с противоположной стороны для возврата синего. У зелёного свой путь к (2,2). С неподвижным синим карта нерешаема.

| Команда | Ящик | Перемещение |
| --- | --- | --- |
| 16 | blue | (5,3) → (5,2) |
| 28 | green | (2,4) → (2,3) |
| 29 | green | (2,3) → (2,2) |
| 31 | red | (3,3) → (4,3) |
| 32 | red | (4,3) → (5,3) |
| 33 | red | (5,3) → (6,3) |
| 45 | blue | (5,2) → (5,3) |

![Проверенный манёвр](images/sokoban5-removed.png)

### 7

Красный идёт из нижней комнаты к (2,1), синий из верхнего соединения к (6,5), зелёный заканчивает на (4,6). Промежуточные позиции и обходы восстанавливают доступ со стороны толчка. Это описание эталонного плана, не доказательство обязательности каждого обхода.

| Команда | Ящик | Перемещение |
| --- | --- | --- |
| 3 | blue | (4,3) → (3,3) |
| 9 | blue | (3,3) → (3,4) |
| 23 | red | (5,4) → (4,4) |
| 25 | green | (5,5) → (5,6) |
| 31 | green | (5,6) → (4,6) |
| 37 | red | (4,4) → (4,3) |
| 43 | red | (4,3) → (3,3) |
| 53 | blue | (3,4) → (4,4) |
| 54 | blue | (4,4) → (5,4) |
| 60 | blue | (5,4) → (5,5) |
| 66 | blue | (5,5) → (6,5) |
| 74 | red | (3,3) → (2,3) |
| 80 | red | (2,3) → (2,2) |
| 81 | red | (2,2) → (2,1) |

![Проверенный манёвр](images/sokoban7-win.png)

### 10

Окончательная доставка красного на (6,2) предшествует синему на (5,2). Остальные цвета и временное занятие синей цели должны сохранить доступ для такого порядка. Сравнивайте последнее прибытие на цель, а не первое. Кратчайший путь по обычным командам не заявляется.

| Команда | Ящик | Перемещение |
| --- | --- | --- |
| 13 | blue | (2,2) → (3,2) |
| 23 | brown | (3,3) → (2,3) |
| 35 | brown | (2,3) → (2,4) |
| 36 | brown | (2,4) → (2,5) |
| 38 | gray | (3,4) → (4,4) |
| 44 | gray | (4,4) → (4,5) |
| 48 | red | (5,3) → (5,2) |
| 54 | red | (5,2) → (6,2) |
| 64 | blue | (3,2) → (4,2) |
| 65 | blue | (4,2) → (5,2) |

![Проверенный манёвр](images/sokoban10-red-delivered.png)

## Вопросы и домашнее задание

Почему герой может дойти до ящика, но не толкнуть к цели? На карте 3 объясните, почему яркий красный должен покинуть цель. На карте 5 отметьте, где герой стоит для возврата синего. Дома нарисуйте план карты 7 до запуска и подпишите смены стороны толчка. На карте 10 сравните окончательные прибытия красного и синего. Упростите эталон, отдельно посчитайте строки и команды и проверьте результат, не объявляя минимум.

## Решения и трассы для преподавателя

Оставьте этот раздел закрытым, пока ученики решают каталог. Каждая программа — полное публичное демо. `wait_quit()` оставляет окно открытым. T/F — ответы датчиков по порядку; W — шаг, P — толчок, L/R — поворот влево/вправо. Выполненные команды считают только W/P/L/R. Строки исходника и заголовки циклов — другая метрика: цикл выполняет строку много раз. Датчики ничего не перемещают. Трассы сверяются с настоящим движком; см. [отчёт проверки](colored-targets-verification.md).

### 1

```python
from codomir import player, set_map, maps, wait_quit

set_map(maps.sokoban.map1)

# Task: deliver both boxes to targets of the matching color.
# Hint: keep the near blue target open until the red box reaches the far end.
# Deliver the far target first
player.turn_right()
player.move_forward()
player.move_forward()
player.turn_left()
player.push()
player.turn_right()
for i in range(2):
    player.move_forward()
    player.turn_left()
player.push()
player.turn_left()
for i in range(2):
    player.move_forward()
    player.move_forward()
    player.turn_right()
for i in range(3):
    player.push()
player.turn_right()
player.turn_right()
player.move_forward()
for i in range(2):
    player.move_forward()
    player.turn_left()
    player.move_forward()
player.turn_left()
player.push()
player.turn_left()
for i in range(2):
    player.move_forward()
    player.turn_right()
player.push()

wait_quit()
```

| Расстановка | Проверки | Команд | Толчков | Трасса действий |
| --- | --- | --- | --- | --- |
| `main` | — | 38 | 7 | `R W W L P R W L W L P L W W R W W R P P P R R W W L W W L W L P L W R W R P` |

### 2

```python
from codomir import player, set_map, maps, wait_quit

set_map(maps.sokoban.map2)

# Task: deliver both boxes to targets of the matching color.
# Hint: preserve a route through the doorway so you can push from the needed side.
# Clear the two-cell doorway
player.turn_right()
player.turn_right()
for i in range(2):
    player.move_forward()
    player.turn_left()
for i in range(3):
    player.push()
player.turn_right()
player.turn_right()
player.move_forward()
for i in range(2):
    player.move_forward()
    player.turn_right()
player.push()
player.turn_right()
for i in range(2):
    player.move_forward()
    player.turn_left()
player.push()

wait_quit()
```

| Расстановка | Проверки | Команд | Толчков | Трасса действий |
| --- | --- | --- | --- | --- |
| `main` | — | 23 | 5 | `R R W L W L P P P R R W W R W R P R W L W L P` |

### 3

```python
from codomir import player, set_map, maps, wait_quit

set_map(maps.sokoban.map3)

# Task: move blue through the passage and fill both matching targets.
# Hint: borrow the completed red target, then return red after blue passes.
# Borrow a completed target
player.push()
player.push()
player.turn_left()
for i in range(2):
    player.move_forward()
    player.turn_right()
player.push()
player.turn_right()
for i in range(3):
    player.move_forward()
for i in range(2):
    player.move_forward()
    player.turn_left()
    player.move_forward()
player.turn_left()
player.push()
player.turn_left()
for i in range(2):
    player.move_forward()
    player.turn_right()
for i in range(4):
    player.push()
player.turn_right()
player.turn_right()
for i in range(3):
    player.move_forward()
    player.turn_left()
    player.move_forward()
player.turn_left()
player.push()
player.turn_left()
for i in range(2):
    player.move_forward()
    player.turn_right()
player.push()
player.turn_right()
for i in range(2):
    player.move_forward()
    player.turn_left()
player.push()

wait_quit()
```

| Расстановка | Проверки | Команд | Толчков | Трасса действий |
| --- | --- | --- | --- | --- |
| `main` | — | 54 | 11 | `P P L W R W R P R W W W W L W W L W L P L W R W R P P P P R R W L W W L W W L W L P L W R W R P R W L W L P` |

### 4

```python
from codomir import player, set_map, maps, wait_quit

set_map(maps.sokoban.map4)

# Task: deliver each of the three boxes to the target of its color.
# Hint: keep room to stand behind each box before the next push.
for i in range(2):
    player.turn_left()
    player.move_forward()
    player.turn_right()
    player.move_forward()
player.move_forward()
player.turn_right()
player.move_forward()
player.push()
player.push()
player.turn_right()
player.push()
player.turn_left()
player.move_forward()
player.turn_right()
for i in range(2):
    player.move_forward()
    player.move_forward()
    player.turn_right()
player.push()
player.turn_right()
player.turn_right()
for i in range(2):
    player.move_forward()
    player.turn_left()
    player.move_forward()
player.turn_left()
player.push()
for i in range(2):
    player.push()
    player.turn_right()
for i in range(2):
    player.move_forward()
    player.turn_left()
player.push()

wait_quit()
```

| Расстановка | Проверки | Команд | Толчков | Трасса действий |
| --- | --- | --- | --- | --- |
| `main` | — | 44 | 8 | `L W R W L W R W W R W P P R P L W R W W R W W R P R R W L W W L W L P P R P R W L W L P` |

### 5

```python
from codomir import player, set_map, maps, wait_quit

set_map(maps.sokoban.map5)

# Task: deliver all three colors, including restoring blue to its target.
# Hint: park the blue box off its target to clear the red box's route.
player.turn_right()
player.turn_right()
for i in range(3):
    player.move_forward()
    player.turn_left()
    player.move_forward()
player.turn_right()
player.move_forward()
player.move_forward()
player.turn_left()
player.push()
player.turn_right()
for i in range(2):
    player.turn_right()
    player.move_forward()
player.move_forward()
player.turn_left()
player.move_forward()
player.turn_right()
player.move_forward()
for i in range(2):
    player.turn_right()
    player.push()
    player.push()
player.push()
player.turn_right()
player.turn_right()
for i in range(3):
    player.move_forward()
    player.move_forward()
    player.turn_right()
player.push()

wait_quit()
```

| Расстановка | Проверки | Команд | Толчков | Трасса действий |
| --- | --- | --- | --- | --- |
| `main` | — | 45 | 7 | `R R W L W W L W W L W R W W L P R R W R W W L W R W R P P R P P P R R W W R W W R W W R P` |

### 6

```python
from codomir import player, set_map, maps, wait_quit

set_map(maps.sokoban.map6)

# Task: fill all three targets with boxes of matching colors.
# Hint: Walk around the island to change pushing sides; keep routes open until each delivery.
# Round the central island
player.move_forward()
player.turn_right()
player.push()
player.push()
player.turn_left()
for i in range(3):
    player.move_forward()
    player.turn_right()
    player.move_forward()
player.turn_right()
player.push()
player.turn_right()
for i in range(2):
    player.move_forward()
    player.turn_left()
player.push()
player.turn_left()
for i in range(4):
    player.move_forward()
for i in range(2):
    player.move_forward()
    player.turn_right()
    player.move_forward()
player.turn_right()
player.push()
player.push()
player.turn_left()
for i in range(2):
    for i in range(3):
        player.move_forward()
    player.turn_left()
player.move_forward()
player.push()
player.turn_right()
for i in range(3):
    player.move_forward()
    player.turn_left()
    player.move_forward()
player.turn_left()
player.push()

wait_quit()
```

| Расстановка | Проверки | Команд | Толчков | Трасса действий |
| --- | --- | --- | --- | --- |
| `main` | — | 59 | 8 | `W R P P L W R W W R W W R W R P R W L W L P L W W W W W R W W R W R P P L W W W L W W W L W P R W L W W L W W L W L P` |

### 7

```python
from codomir import player, set_map, maps, wait_quit

set_map(maps.sokoban.map7)

# Task: fill all three targets with boxes of matching colors.
# Hint: Transfer red to the upper room and blue to the lower room while leaving space around green.
# Linked rooms, diagonal transfer
player.turn_right()
player.turn_right()
player.push()
player.turn_right()
for i in range(2):
    player.move_forward()
    player.turn_left()
player.push()
player.turn_left()
player.move_forward()
player.turn_right()
player.move_forward()
for i in range(3):
    player.move_forward()
    player.move_forward()
    player.turn_left()
for i in range(2):
    player.push()
    player.turn_left()
player.move_forward()
player.turn_right()
player.move_forward()
for i in range(2):
    player.turn_right()
    player.push()
    player.turn_right()
    player.move_forward()
    player.turn_left()
    player.move_forward()
player.turn_left()
player.push()
player.turn_right()
player.move_forward()
player.turn_left()
for i in range(2):
    player.move_forward()
    player.move_forward()
    player.turn_left()
player.push()
player.push()
player.turn_left()
for i in range(2):
    player.move_forward()
    player.turn_right()
player.push()
player.turn_right()
for i in range(2):
    player.move_forward()
    player.turn_left()
player.push()
player.turn_right()
for i in range(2):
    player.turn_right()
    player.move_forward()
player.move_forward()
player.turn_left()
player.push()
player.turn_left()
for i in range(2):
    player.move_forward()
    player.turn_right()
player.push()
player.push()

wait_quit()
```

| Расстановка | Проверки | Команд | Толчков | Трасса действий |
| --- | --- | --- | --- | --- |
| `main` | — | 81 | 14 | `R R P R W L W L P L W R W W W L W W L W W L P L P L W R W R P R W L W R P R W L W L P R W L W W L W W L P P L W R W R P R W L W L P R R W R W W L P L W R W R P P` |

### 8

```python
from codomir import player, set_map, maps, wait_quit

set_map(maps.sokoban.map8)

# Task: deliver all three boxes along their crossing routes.
# Hint: keep access to each pushing side while planning the delivery order.
player.turn_right()
player.turn_right()
for i in range(2):
    player.move_forward()
    player.turn_right()
player.push()
player.push()
player.turn_right()
for i in range(2):
    player.turn_right()
    player.move_forward()
for i in range(2):
    player.move_forward()
    player.turn_left()
player.push()
player.turn_left()
for i in range(3):
    player.move_forward()
    player.turn_right()
    player.move_forward()
player.turn_right()
player.push()
player.turn_left()
for i in range(2):
    player.move_forward()
    player.turn_right()
player.push()
player.push()
player.turn_right()
player.turn_right()
player.move_forward()
player.move_forward()
for i in range(2):
    player.move_forward()
    player.turn_right()
    player.move_forward()
player.turn_right()
player.push()
player.push()

wait_quit()
```

| Расстановка | Проверки | Команд | Толчков | Трасса действий |
| --- | --- | --- | --- | --- |
| `main` | — | 50 | 8 | `R R W R W R P P R R W R W W L W L P L W R W W R W W R W R P L W R W R P P R R W W W R W W R W R P P` |

### 9

```python
from codomir import player, set_map, maps, wait_quit

set_map(maps.sokoban.map9)

# Task: Arrange all four colors around the columns.
# Hint: Keep paths open so you can stand behind each remaining box.
player.turn_right()
player.move_forward()
player.turn_right()
player.push()
player.turn_left()
player.move_forward()
player.turn_right()
player.move_forward()
player.move_forward()
player.turn_right()
player.push()
player.push()
player.turn_right()
player.turn_right()
player.move_forward()
for i in range(2):
    player.move_forward()
    player.turn_left()
    player.move_forward()
player.turn_left()
player.push()
player.turn_right()
player.move_forward()
player.turn_left()
player.move_forward()
player.turn_right()
player.push()
player.turn_right()
for i in range(2):
    player.turn_right()
    player.move_forward()
    player.turn_left()
    player.move_forward()
for i in range(2):
    player.move_forward()
    player.move_forward()
    player.turn_left()
    player.move_forward()
player.turn_left()
player.push()
player.push()
player.turn_right()
player.turn_right()
player.move_forward()
player.move_forward()
for i in range(2):
    player.move_forward()
    player.turn_left()
    player.move_forward()
player.turn_left()
player.push()

wait_quit()
```

| Расстановка | Проверки | Команд | Толчков | Трасса действий |
| --- | --- | --- | --- | --- |
| `main` | — | 61 | 8 | `R W R P L W R W W R P P R R W W L W W L W L P R W L W R P R R W L W R W L W W W L W W W L W L P P R R W W W L W W L W L P` |

### 10

```python
from codomir import player, set_map, maps, wait_quit

set_map(maps.sokoban.map10)

# Task: Deliver four colors, finishing red before the final blue delivery.
# Hint: Blue may visit its target early; move it aside to finish red first.
player.turn_right()
for i in range(2):
    player.move_forward()
    player.turn_right()
    for i in range(3):
        player.move_forward()
player.turn_right()
player.push()
player.turn_left()
player.move_forward()
player.turn_right()
for i in range(2):
    player.move_forward()
    player.move_forward()
    player.turn_right()
player.push()
player.turn_right()
player.turn_right()
for i in range(3):
    player.move_forward()
    player.turn_left()
    player.move_forward()
player.push()
for i in range(2):
    player.push()
    player.turn_left()
for i in range(2):
    player.move_forward()
    player.turn_right()
player.push()
player.turn_left()
player.move_forward()
player.turn_left()
player.push()
player.turn_left()
for i in range(2):
    player.move_forward()
    player.turn_right()
player.push()
for i in range(2):
    player.turn_right()
    player.move_forward()
player.move_forward()
for i in range(2):
    player.move_forward()
    player.turn_right()
player.push()
player.push()

wait_quit()
```

| Расстановка | Проверки | Команд | Толчков | Трасса действий |
| --- | --- | --- | --- | --- |
| `main` | — | 65 | 10 | `R W R W W W W R W W W R P L W R W W R W W R P R R W L W W L W W L W P P L P L W R W R P L W L P L W R W R P R W R W W W R W R P P` |

## Запуск и проверка новых карт

Из корня репозитория с установленными зависимостями:

```powershell
.venv/Scripts/python.exe demo/codomir/sokoban/map1.py
```

Закройте окно перед следующим демо. Для повтора вызовите `player.reset()` и снова выполните решающие команды. Проверка без окна из checkout:

```powershell
$env:SDL_VIDEODRIVER = 'dummy'
$env:SDL_AUDIODRIVER = 'dummy'
.venv/Scripts/python.exe -m pytest tests/test_codomir_targets.py tests/test_targets_validator.py tests/test_targets_tmx.py -p no:cacheprovider --basetemp=artifacts/targets-lesson-check
```

Для `--basetemp` используйте отдельную временную папку без нужных файлов. Удалите переменные командами `Remove-Item Env:SDL_VIDEODRIVER` и `Remove-Item Env:SDL_AUDIODRIVER`, чтобы снова видеть окно. Для тестов нужен checkout, не только установленный пакет.
