# Условия: заметить ящик и выбрать действие

Урок состоит из двух частей: карты 1–10 ведут героя к монете, карты 11–20 знакомят с цветными целями. Первая часть использует `maps.conditions.map1`–`map10`.
Цель каждой из первых десяти карт — довести **героя до монеты**. Ящики мешают пройти: их можно толкать.
Расстановка ящиков после прохождения помогает проверить программу, но не является отдельной целью игры.

Вы уже знакомы с последовательностью команд и циклом `for i in range(...)`.
На картах 1–3 сначала вспомним то, что проходили, и введем понятие толчка.
На карте 4 свернём повторяющиеся проверки в знакомый цикл; карта 4 повторяет поворот и проход вложенными циклами, карты 5–6 используют простые циклы,
а карты 7–10 — более сложные маршруты, где допустимы вложенные циклы.

## Толкаем ящик

Один `player.push()` сдвигает ящик на клетку и одновременно переводит героя на прежнее
место ящика. В прямом проходе ящик остаётся непосредственно перед героем.
Если сразу выполнить `player.move_forward()`, герой столкнётся с ним.

> Пробуем пройти первую карту, но игрок натыкается на ящик

```python
player.move_forward()
```

> Пробуем толкнуть ящик

```python
player.push()
player.push()
```

> Все получилась!

### Самостоятельное задание

Вторую и третью карту делаем сами.

Третью карту можно сделать короче с помощью циклов, если кто то изначально сделал ее
по аналогии без цикла, то просим сделать с циклами, что бы решение было короче.

Спрашиваем детей, в программе есть большой блок, который дублируется 2 раза.
Что это заблок?

```python
for i in range(2):
    player.turn_right()
    player.push()
    player.push()
    player.push()

wait_quit()
```

Таким образом мы уменьшили программу практически в 2 раза.
Но есть еще одно, пусть и не такое большое повторение.

```python
for i in range(2):
    player.turn_right()
    for j in range(3):
        player.push()

wait_quit()
```

## Что видит персонаж

### Проблематизация

Давайте теперь сделаем 4ую карту. Начните делать ее без циклов.

Даем ребятам сделать самостоятельно без циклов.
А теперь подумаем как сократить код. Но с внедрением циклов
как в первом примере возникает проблема. И по горизонтали и по вертикали
первсонаж двигается по 6 шагов. Но ящик лежит в разных местах,
и мы не знаем когда надо просто идти, а когда толкать.

Но мы уже знаем что в python есть условия, и наверное мы сможем это как то применить.
Давайте вернемся к первой карте. Она очень простая и мы сможем познакомиться
с условием на простом примере.

### Есть ли ящик впереди?

У игрока есть метод, который проверяет, есть ли ящик перед героем.

`player.is_box_ahead()` возвращает значение типа `bool`:

| Значение | Что сейчас находится в соседней клетке перед героем |
| --- | --- |
| `True` | Ящик |
| `False` | Ящика нет |

Вызов только проверяет клетку: он не двигает героя и не толкает ящик.
«Впереди» зависит от направления взгляда. После `player.turn_right()` или
`player.turn_left()` персонаж смотрит уже в новом направлении.

Условие `if` выбирает действие по результату проверки. Выполняется ровно одна ветка:

```python
if player.is_box_ahead():
    player.push()
else:
    player.move_forward()
```

Двоеточие начинает ветку, отступ в четыре пробела показывает её команды.
При `True` выполняется `push()`, при `False` — `move_forward()`.
Этот блок подходит для проходов наших карт: при правильном числе шагов перед героем
будет свободная клетка или ящик с местом для толкания.

**Герой видит наличие ящика с помощью одного метода, но толкаем мы другим отдельным методом.**
За ящиком может быть стена, край карты или другой ящик. Результат `False` тоже не гарантирует
свободный путь: перед героем может быть стена. Поэтому важно изучить маршрут и число шагов.

### Что меняется после толчка

Один `player.push()` сдвигает ящик на клетку и одновременно переводит героя на прежнее
место ящика. В прямом проходе ящик остаётся непосредственно перед героем.
Если сразу выполнить `player.move_forward()`, герой столкнётся с ним.
Перед следующим действием нужно **снова** вызвать датчик.

Например, на карте 2 можно сделать три проверки, которые выполняются последовательно,
но мы можем положить их в цикл:

```python
if player.is_box_ahead():
    player.push()
else:
    player.move_forward()

if player.is_box_ahead():
    player.push()
else:
    player.move_forward()

if player.is_box_ahead():
    player.push()
else:
    player.move_forward()
```
```python
for i in range(3):
    if player.is_box_ahead():
        player.push()
    else:
        player.move_forward()
```

На карте 1 обе проверки дают `True`. После первого толчка ящик
занимает клетку с монетой, но победы ещё нет. После второго герой сам входит
на монету и побеждает. Если убрать ящик, тот же код дважды выберет `else`.
Так условие приспосабливает программу к миру, даже если команд в тексте стало больше.

На карте 2 первая проверка даст `False`, затем две проверки дадут `True`:
первый шаг приближает героя к ящику, а после толчка ящик всё ещё впереди.
На карте 3 перед каждым проходом из трёх шагов нужен поворот направо:
сначала идём вниз, затем влево. Условное решение проверяет клетку на каждом шаге:

```python
player.turn_right()
if player.is_box_ahead():
    player.push()
else:
    player.move_forward()
```

Это фрагмент середины маршрута карты 3. Результат до поворота нельзя использовать
вместо новой проверки после него: соседняя клетка теперь другая.

### Ошибки и новая попытка

Игра заканчивается поражением, если:

- вызвать `player.push()`, когда впереди нет ящика;
- толкать ящик в стену, за край карты или в другой ящик;
- вызвать `player.move_forward()` в ящик, стену или за край карты.

### Полезность условия

На первых картах мы не видим позеность условий. Кода стало только больше.
Но давайте посмотрим на 4ую карту, и поробуем добавить условия туда.

```python
for i in range(2):
    player.turn_left()
    for i in range(6):
        if player.is_box_ahead():
            player.push()
        else:
            player.move_forward()
```

На этом примере мы видим, что ингогда бывают случаи, когда неизвестно заранее, где будут
ящики, и нам надо что бы персонаж видил их. В этом случае мы используем условия.

## Как работать с картами

Сначала прочитайте схему, предскажите результаты датчика и запишите программу.
После запуска сравните предсказание с действиями героя. Решения преподавателя находятся
после каталога; открывайте их после собственной попытки.

Каждая схема ниже имеет ровно 8 строк по 8 клеток. `#` — стена, `.` — пол,
`>` — герой на старте, лицом вправо, `B` — ящик, `F` — монета (клетка Win),
`*` — ящик поверх монеты. Ящик на Win допустим в вариантах; побеждает только герой, пришедший на монету.
Координаты `(x, y)` считаются с нуля от левого верхнего угла; `x` растёт вправо, `y` вниз.
Пустая клетка за концом прохода — карман для ящика: герой останавливается раньше,
на повороте или монете. Карман — обычный пол, не специальная цель.

Для проверки переносимости откройте **копию** TMX в Tiled и меняйте только ящики
в слое `boxes`, сохраняя пол, стены, старт и монету. Загрузите копию через
`set_map("path/to/variant.tmx")`, оставив решающую часть программы прежней.
Варианты каждого упражнения перечислены ниже. Выбирайте действие по датчику,
а не по номеру шага `i`: после перестановки ящика номер шага до встречи изменится.

## Каталог упражнений

### Карта 1. Первый выбор: толкнуть или шагнуть

```text
########
########
########
>BF.####
########
########
########
########
```

**Учебная цель:** Выбирать действие по наличию ящика.

**Задание:** Пройдите карту двумя `push()`. Затем замените их двумя последовательными блоками `if/else`, без циклов.

**Подсказка:** После толчка ящик остаётся перед героем.

**Проверка условным решением:** Уберите ящик; затем в отдельной копии поставьте его на монету `(2, 3)`. Используйте неизменное условное решение.

### Карта 2. Проверь ещё раз после толчка

```text
########
########
########
>.BF.###
########
########
########
########
```

**Учебная цель:** Проверять наличие ящика заново после шага и толчка.

**Задание:** Пройдите карту командами `move_forward()`, `push()`, `push()`. Затем замените их тремя последовательными блоками `if/else`, без циклов.

**Подсказка:** Сначала нужно пройти одну пустую клетку. После каждого толчка ящик остаётся перед героем.

**Проверка условным решением:** Проверьте варианты без ящика, с ящиком рядом со стартом `(1, 3)` и с ящиком на монете `(3, 3)`. Используйте неизменное условное решение.

### Карта 3. Новое направление после поворота

```text
########
#####>##
#####B##
#####.##
#.F.B.##
#####.##
########
########
```

**Учебная цель:** Проверять соседнюю клетку заново после смены направления.

**Задание:** Дважды повторите: поверните направо и толкните ящик три раза. Маршрут идёт вниз, затем влево; публичное демо использует вложенные циклы `for`. Затем замените толчки шестью последовательными блоками `if/else`, сохранив оба правых поворота; в этом условном решении циклов нет.

**Подсказка:** Герой начинает лицом вправо. После первого поворота «впереди» — снизу, после второго — слева.

**Проверка условным решением из раздела для преподавателя:** уберите первый ящик, второй или оба; затем отдельно перенесите первый на угол `(5, 4)`, оставив второй на месте. Перед каждым запуском предскажите ветки.

### Карта 4. Поворот налево

```text
#######.
.F.B....
#######.
#######.
#######.
#######B
#######.
#######>
```

**Учебная цель:** Повторять поворот и проход из шести шагов вложенными циклами, проверяя клетку на каждом шаге.

**Задание:** Дважды повторите: поверните налево и пройдите шесть клеток. Герой стартует в `(7, 7)` лицом вправо: сначала идёт вверх до `(7, 1)`, затем влево до монеты `(1, 1)`. Проверку выполняйте во внутреннем цикле.

**Подсказка:** Считайте продвижения героя: толчок тоже продвигает его на одну клетку.

**Проверка тем же кодом:** поставьте первый ящик в `(7, 6)`, затем в отдельной копии в `(7, 2)`. Другие ящики оставьте на месте. Перед каждым запуском предскажите ветки.

**Разбор после предсказания:** фактическая трасса первого внутреннего цикла на основной расстановке. Итерации пронумерованы с 1; в `range` счётчик начинается с 0.

| Итерация | `is_box_ahead()` | Выбранное действие |
| --- | --- | --- |
| 1 | `False` | `player.move_forward()` |
| 2 | `True` | `player.push()` |
| 3 | `True` | `player.push()` |
| 4 | `True` | `player.push()` |
| 5 | `True` | `player.push()` |
| 6 | `True` | `player.push()` |

В одном и том же цикле встречаются обе ветки: сначала герой идёт по свободным клеткам, затем толкает. Проверка выполняется заново на каждой итерации.

### Карта 5. Три прохода

```text
>..B....
######.#
######B#
######.#
######.#
.FB....#
######.#
########
```

**Учебная цель:** Разбить маршрут на три прохода и проверять датчик внутри каждого цикла.

**Задание:** Пройдите участки длиной 6, 5 и 5 клеток с правыми поворотами. Используйте простые циклы, проверяя клетку на каждой итерации.

**Подсказка:** На углу заканчивается один проход и начинается следующий.

**Проверка тем же кодом:** поставьте первый ящик в `(1, 0)`, затем в отдельной копии в `(5, 0)`. Другие ящики оставьте на месте. Перед каждым запуском предскажите ветки.

**Разбор после предсказания:** фактическая трасса первого простого цикла на основной расстановке. Итерации пронумерованы с 1; в `range` счётчик начинается с 0.

| Итерация | `is_box_ahead()` | Выбранное действие |
| --- | --- | --- |
| 1 | `False` | `player.move_forward()` |
| 2 | `False` | `player.move_forward()` |
| 3 | `True` | `player.push()` |
| 4 | `True` | `player.push()` |
| 5 | `True` | `player.push()` |
| 6 | `True` | `player.push()` |

В одном и том же цикле встречаются обе ветки: сначала герой идёт по свободным клеткам, затем толкает. Проверка выполняется заново на каждой итерации.

### Карта 6. П-образный склад

```text
>.B.....
######.#
######.#
######.#
######B#
######.#
.F.B...#
######.#
```

**Учебная цель:** Выбрать число повторений отдельно для каждого прямого прохода.

**Задание:** Пройдите участки длиной 6, 6 и 5 клеток с правыми поворотами. Используйте простые циклы без вложенности.

**Подсказка:** Последний проход короче первых двух.

**Проверка тем же кодом:** поставьте первый ящик в `(1, 0)`, затем в отдельной копии в `(5, 0)`. Другие ящики оставьте на месте. Перед каждым запуском предскажите ветки.

**Разбор после предсказания:** фактическая трасса первого простого цикла на основной расстановке. Итерации пронумерованы с 1; в `range` счётчик начинается с 0.

| Итерация | `is_box_ahead()` | Выбранное действие |
| --- | --- | --- |
| 1 | `False` | `player.move_forward()` |
| 2 | `True` | `player.push()` |
| 3 | `True` | `player.push()` |
| 4 | `True` | `player.push()` |
| 5 | `True` | `player.push()` |
| 6 | `True` | `player.push()` |

В одном и том же цикле встречаются обе ветки: сначала герой идёт по свободным клеткам, затем толкает. Проверка выполняется заново на каждой итерации.

### Карта 7. Склад с левыми поворотами

```text
######.#
.F..B..#
######.#
######.#
######B#
######.#
######.#
>...B...
```

**Учебная цель:** Повторить одинаковые по длине проходы с поворотами с помощью вложенного цикла.

**Задание:** Пройдите участки длиной 6, 6 и 5 клеток с левыми поворотами. Объедините два одинаковых участка внешним циклом.

**Подсказка:** Вместе с длинным проходом повторяется и поворот в его конце.

**Проверка тем же кодом:** поставьте первый ящик в `(1, 7)`, затем в отдельной копии в `(5, 7)`. Другие ящики оставьте на месте. Перед каждым запуском предскажите ветки.

**Разбор после предсказания:** фактическая трасса первого вызова внутреннего цикла (внешняя итерация `i = 0`) на основной расстановке. Итерации пронумерованы с 1; в `range` счётчик начинается с 0.

| Итерация | `is_box_ahead()` | Выбранное действие |
| --- | --- | --- |
| 1 | `False` | `player.move_forward()` |
| 2 | `False` | `player.move_forward()` |
| 3 | `False` | `player.move_forward()` |
| 4 | `True` | `player.push()` |
| 5 | `True` | `player.push()` |
| 6 | `True` | `player.push()` |

В одном и том же цикле встречаются обе ветки: сначала герой идёт по свободным клеткам, затем толкает. Проверка выполняется заново на каждой итерации.

### Карта 8. Внутрь спирали

```text
>..B....
######.#
#.####B#
#F####.#
#.####.#
#B####.#
..B....#
######.#
```

**Учебная цель:** Сочетать повторяющиеся проходы и более короткие участки спирали.

**Задание:** Пройдите спираль: 6, 6, 5 и 3 клетки, повороты вправо. Повторяющуюся пару участков можно объединить внешним циклом.

**Подсказка:** У внутреннего прохода своя длина; не заходите в карман за монетой.

**Проверка тем же кодом:** поставьте первый ящик в `(1, 0)`, затем в отдельной копии в `(5, 0)`. Другие ящики оставьте на месте. Перед каждым запуском предскажите ветки.

**Разбор после предсказания:** фактическая трасса первого вызова внутреннего цикла (внешняя итерация `i = 0`) на основной расстановке. Итерации пронумерованы с 1; в `range` счётчик начинается с 0.

| Итерация | `is_box_ahead()` | Выбранное действие |
| --- | --- | --- |
| 1 | `False` | `player.move_forward()` |
| 2 | `False` | `player.move_forward()` |
| 3 | `True` | `player.push()` |
| 4 | `True` | `player.push()` |
| 5 | `True` | `player.push()` |
| 6 | `True` | `player.push()` |

В одном и том же цикле встречаются обе ветки: сначала герой идёт по свободным клеткам, затем толкает. Проверка выполняется заново на каждой итерации.

### Карта 9. Последний карман

```text
>.B.....
######.#
#.####.#
#.BF.#.#
#B####B#
#.####.#
...B...#
######.#
```

**Учебная цель:** Довести героя до внутренней монеты, сохраняя правило выбора действия.

**Задание:** Пройдите спираль: 6, 6, 5, 3 и 2 клетки, повороты вправо. Остановитесь, когда на монету встанет герой.

**Подсказка:** Ящик на монете ещё не означает победу.

**Проверка тем же кодом:** поставьте первый ящик в `(1, 0)`, затем в отдельной копии в `(5, 0)`. Другие ящики оставьте на месте. Перед каждым запуском предскажите ветки.

**Разбор после предсказания:** фактическая трасса первого вызова внутреннего цикла (внешняя итерация `i = 0`) на основной расстановке. Итерации пронумерованы с 1; в `range` счётчик начинается с 0.

| Итерация | `is_box_ahead()` | Выбранное действие |
| --- | --- | --- |
| 1 | `False` | `player.move_forward()` |
| 2 | `True` | `player.push()` |
| 3 | `True` | `player.push()` |
| 4 | `True` | `player.push()` |
| 5 | `True` | `player.push()` |
| 6 | `True` | `player.push()` |

В одном и том же цикле встречаются обе ветки: сначала герой идёт по свободным клеткам, затем толкает. Проверка выполняется заново на каждой итерации.

### Карта 10. Зеркальная спираль

```text
######.#
...B...#
#B####.#
#.####.#
#.BF.#.#
#.####B#
######.#
>...B...
```

**Учебная цель:** Перенести знакомый алгоритм на зеркальный маршрут с левыми поворотами.

**Задание:** Пройдите зеркальную спираль: 6, 6, 5, 3 и 2 клетки, повороты налево. Сохраните проверку внутри циклов.

**Подсказка:** Зеркало меняет повороты, а смысл проверки датчика остаётся прежним.

**Проверка тем же кодом:** поставьте первый ящик в `(1, 7)`, затем в отдельной копии в `(5, 7)`. Другие ящики оставьте на месте. Перед каждым запуском предскажите ветки.

**Разбор после предсказания:** фактическая трасса первого вызова внутреннего цикла (внешняя итерация `i = 0`) на основной расстановке. Итерации пронумерованы с 1; в `range` счётчик начинается с 0.

| Итерация | `is_box_ahead()` | Выбранное действие |
| --- | --- | --- |
| 1 | `False` | `player.move_forward()` |
| 2 | `False` | `player.move_forward()` |
| 3 | `False` | `player.move_forward()` |
| 4 | `True` | `player.push()` |
| 5 | `True` | `player.push()` |
| 6 | `True` | `player.push()` |

В одном и том же цикле встречаются обе ветки: сначала герой идёт по свободным клеткам, затем толкает. Проверка выполняется заново на каждой итерации.

## Преподавателю: решения и сравнение длины

Ниже приведены полные программы для основной расстановки. Условные программы
совпадают с решающей частью `demo/codomir/conditions/mapN.py` и проходят также
перечисленные варианты без изменения кода. Линейные решения относятся к основной
расстановке: после перестановки ящика их последовательность может стать неверной.

Длину считаем по непустым строкам учебной части: команда, заголовок `for`,
заголовок `if` и строка `else` дают по одной строке. Импорты, комментарии,
`set_map(...)` и `wait_quit()` не считаются. Каждый вызов записан на своей строке.
Это длина записи программы, а не число выполненных движений.

Кратчайшая линейная программа использует только команды, без условий и циклов;
её длина проверяется поиском кратчайшего пути в модели состояния.
Контрольная программа `for` без `if` тоже решает основную расстановку;
её минимальность среди всех программ с циклами не заявляется.

| Карта | Кратчайшее линейное | Условное | Контрольное `for` без `if` |
| --- | --- | --- | --- |
| 1 | 2 | 8 | — |
| 2 | 3 | 12 | — |
| 3 | 8 | 26 | 4 |
| 4 | 14 | 7 | 9 |
| 5 | 18 | 17 | 13 |
| 6 | 19 | 17 | 13 |
| 7 | 19 | 12 | 13 |
| 8 | 23 | 18 | 16 |
| 9 | 26 | 24 | 20 |
| 10 | 26 | 24 | 19 |

На картах 1–3 условия намеренно длиннее линейного решения: предмет изучения —
выбор и переносимость. На картах 4–10 условные решения короче **линейных**.
Это не означает, что они короче любой программы без `if`: например, на карте 5
контроль с `for` занимает 13 строк против 17 условных. Условия полезны тем,
что выбирают действие по фактическому расположению ящика; цикл повторяет эту проверку.

### Решения карты 1

**Условное: 8 строк.**

```python
from codomir import player, set_map, wait_quit, maps

set_map(maps.conditions.map1)

if player.is_box_ahead():
    player.push()
else:
    player.move_forward()

if player.is_box_ahead():
    player.push()
else:
    player.move_forward()

wait_quit()
```

**Кратчайшее линейное (публичное демо): 2 строк.**

```python
from codomir import player, set_map, wait_quit, maps

set_map(maps.conditions.map1)

player.push()
player.push()

wait_quit()
```

**Типичные ошибки:** Идти вперёд в ящик вместо толчка; остановиться, когда ящик оказался на монете.

### Решения карты 2

**Условное: 12 строк.**

```python
from codomir import player, set_map, wait_quit, maps

set_map(maps.conditions.map2)

if player.is_box_ahead():
    player.push()
else:
    player.move_forward()

if player.is_box_ahead():
    player.push()
else:
    player.move_forward()

if player.is_box_ahead():
    player.push()
else:
    player.move_forward()

wait_quit()
```

**Кратчайшее линейное (публичное демо): 3 строк.**

```python
from codomir import player, set_map, wait_quit, maps

set_map(maps.conditions.map2)

player.move_forward()
player.push()
player.push()

wait_quit()
```

**Типичные ошибки:** Толкать сразу со старта, где впереди пусто; после толчка идти сквозь ящик.

### Решения карты 3

**Условное: 26 строк.**

```python
from codomir import player, set_map, wait_quit, maps

set_map(maps.conditions.map3)

player.turn_right()

if player.is_box_ahead():
    player.push()
else:
    player.move_forward()

if player.is_box_ahead():
    player.push()
else:
    player.move_forward()

if player.is_box_ahead():
    player.push()
else:
    player.move_forward()

player.turn_right()

if player.is_box_ahead():
    player.push()
else:
    player.move_forward()

if player.is_box_ahead():
    player.push()
else:
    player.move_forward()

if player.is_box_ahead():
    player.push()
else:
    player.move_forward()

wait_quit()
```

**Кратчайшее линейное: 8 строк.**

```python
from codomir import player, set_map, wait_quit, maps

set_map(maps.conditions.map3)

player.turn_right()
player.push()
player.push()
player.push()
player.turn_right()
player.push()
player.push()
player.push()

wait_quit()
```

**Публичное демо: 4 строки с вложенными циклами.**

```python
from codomir import player, set_map, wait_quit, maps

set_map(maps.conditions.map3)

for i in range(2):
    player.turn_right()
    for i in range(3):
        player.push()

wait_quit()
```

**Типичные ошибки:** Не повернуть на углу или считать, что датчик после поворота смотрит вправо; забыть повторно проверить ящик.

### Решения карты 4

**Условное: 7 строк.**

```python
from codomir import player, set_map, wait_quit, maps

set_map(maps.conditions.map4)

for i in range(2):
    player.turn_left()
    for i in range(6):
        if player.is_box_ahead():
            player.push()
        else:
            player.move_forward()

wait_quit()
```

**Кратчайшее линейное: 14 строк.**

```python
from codomir import player, set_map, wait_quit, maps

set_map(maps.conditions.map4)

player.turn_left()
player.move_forward()
player.push()
player.push()
player.push()
player.push()
player.push()
player.turn_left()
player.move_forward()
player.move_forward()
player.move_forward()
player.push()
player.push()
player.push()

wait_quit()
```

**Контроль с `for`, без `if`: 9 строк.**

```python
from codomir import player, set_map, wait_quit, maps

set_map(maps.conditions.map4)

player.turn_left()
player.move_forward()
for i in range(5):
    player.push()
player.turn_left()
for i in range(3):
    player.move_forward()
for i in range(3):
    player.push()

wait_quit()
```

**Типичные ошибки:** Отсчитывать толчки вместо продвижений героя; повернуть вправо вместо левого поворота.

### Решения карты 5

**Условное: 17 строк.**

```python
from codomir import player, set_map, wait_quit, maps

set_map(maps.conditions.map5)

for i in range(6):
    if player.is_box_ahead():
        player.push()
    else:
        player.move_forward()

player.turn_right()

for i in range(5):
    if player.is_box_ahead():
        player.push()
    else:
        player.move_forward()

player.turn_right()

for i in range(5):
    if player.is_box_ahead():
        player.push()
    else:
        player.move_forward()

wait_quit()
```

**Кратчайшее линейное: 18 строк.**

```python
from codomir import player, set_map, wait_quit, maps

set_map(maps.conditions.map5)

player.move_forward()
player.move_forward()
player.push()
player.push()
player.push()
player.push()
player.turn_right()
player.move_forward()
player.push()
player.push()
player.push()
player.push()
player.turn_right()
player.move_forward()
player.move_forward()
player.move_forward()
player.push()
player.push()

wait_quit()
```

**Контроль с `for`, без `if`: 13 строк.**

```python
from codomir import player, set_map, wait_quit, maps

set_map(maps.conditions.map5)

for i in range(2):
    player.move_forward()
for i in range(4):
    player.push()
player.turn_right()
player.move_forward()
for i in range(4):
    player.push()
player.turn_right()
for i in range(3):
    player.move_forward()
for i in range(2):
    player.push()

wait_quit()
```

**Типичные ошибки:** Сделать все три цикла одинаковой длины; забыть второй поворот.

### Решения карты 6

**Условное: 17 строк.**

```python
from codomir import player, set_map, wait_quit, maps

set_map(maps.conditions.map6)

for i in range(6):
    if player.is_box_ahead():
        player.push()
    else:
        player.move_forward()

player.turn_right()

for i in range(6):
    if player.is_box_ahead():
        player.push()
    else:
        player.move_forward()

player.turn_right()

for i in range(5):
    if player.is_box_ahead():
        player.push()
    else:
        player.move_forward()

wait_quit()
```

**Кратчайшее линейное: 19 строк.**

```python
from codomir import player, set_map, wait_quit, maps

set_map(maps.conditions.map6)

player.move_forward()
player.push()
player.push()
player.push()
player.push()
player.push()
player.turn_right()
player.move_forward()
player.move_forward()
player.move_forward()
player.push()
player.push()
player.push()
player.turn_right()
player.move_forward()
player.move_forward()
player.push()
player.push()
player.push()

wait_quit()
```

**Контроль с `for`, без `if`: 13 строк.**

```python
from codomir import player, set_map, wait_quit, maps

set_map(maps.conditions.map6)

player.move_forward()
for i in range(5):
    player.push()
player.turn_right()
for i in range(3):
    player.move_forward()
for i in range(3):
    player.push()
player.turn_right()
for i in range(2):
    player.move_forward()
for i in range(3):
    player.push()

wait_quit()
```

**Типичные ошибки:** Повторить длину первых проходов на последнем и уйти за монету.

### Решения карты 7

**Условное: 12 строк.**

```python
from codomir import player, set_map, wait_quit, maps

set_map(maps.conditions.map7)

for i in range(2):
    for j in range(6):
        if player.is_box_ahead():
            player.push()
        else:
            player.move_forward()
    player.turn_left()
for i in range(5):
    if player.is_box_ahead():
        player.push()
    else:
        player.move_forward()

wait_quit()
```

**Кратчайшее линейное: 19 строк.**

```python
from codomir import player, set_map, wait_quit, maps

set_map(maps.conditions.map7)

player.move_forward()
player.move_forward()
player.move_forward()
player.push()
player.push()
player.push()
player.turn_left()
player.move_forward()
player.move_forward()
player.push()
player.push()
player.push()
player.push()
player.turn_left()
player.move_forward()
player.push()
player.push()
player.push()
player.push()

wait_quit()
```

**Контроль с `for`, без `if`: 13 строк.**

```python
from codomir import player, set_map, wait_quit, maps

set_map(maps.conditions.map7)

for i in range(3):
    player.move_forward()
for i in range(3):
    player.push()
player.turn_left()
for i in range(2):
    player.move_forward()
for i in range(4):
    player.push()
player.turn_left()
player.move_forward()
for i in range(4):
    player.push()

wait_quit()
```

**Типичные ошибки:** Поставить поворот за внешним циклом: тогда он выполнится только один раз.

### Решения карты 8

**Условное: 18 строк.**

```python
from codomir import player, set_map, wait_quit, maps

set_map(maps.conditions.map8)

for i in range(2):
    for j in range(6):
        if player.is_box_ahead():
            player.push()
        else:
            player.move_forward()
    player.turn_right()
for i in range(5):
    if player.is_box_ahead():
        player.push()
    else:
        player.move_forward()
player.turn_right()
for i in range(3):
    if player.is_box_ahead():
        player.push()
    else:
        player.move_forward()

wait_quit()
```

**Кратчайшее линейное: 23 строк.**

```python
from codomir import player, set_map, wait_quit, maps

set_map(maps.conditions.map8)

player.move_forward()
player.move_forward()
player.push()
player.push()
player.push()
player.push()
player.turn_right()
player.move_forward()
player.push()
player.push()
player.push()
player.push()
player.push()
player.turn_right()
player.move_forward()
player.move_forward()
player.move_forward()
player.push()
player.push()
player.turn_right()
player.push()
player.push()
player.push()

wait_quit()
```

**Контроль с `for`, без `if`: 16 строк.**

```python
from codomir import player, set_map, wait_quit, maps

set_map(maps.conditions.map8)

for i in range(2):
    player.move_forward()
for i in range(4):
    player.push()
player.turn_right()
player.move_forward()
for i in range(5):
    player.push()
player.turn_right()
for i in range(3):
    player.move_forward()
for i in range(2):
    player.push()
player.turn_right()
for i in range(3):
    player.push()

wait_quit()
```

**Типичные ошибки:** Использовать шесть повторений на коротких внутренних проходах; пропустить поворот после пяти шагов.

### Решения карты 9

**Условное: 24 строк.**

```python
from codomir import player, set_map, wait_quit, maps

set_map(maps.conditions.map9)

for i in range(2):
    for j in range(6):
        if player.is_box_ahead():
            player.push()
        else:
            player.move_forward()
    player.turn_right()
for i in range(5):
    if player.is_box_ahead():
        player.push()
    else:
        player.move_forward()
player.turn_right()
for i in range(3):
    if player.is_box_ahead():
        player.push()
    else:
        player.move_forward()
player.turn_right()
for i in range(2):
    if player.is_box_ahead():
        player.push()
    else:
        player.move_forward()

wait_quit()
```

**Кратчайшее линейное: 26 строк.**

```python
from codomir import player, set_map, wait_quit, maps

set_map(maps.conditions.map9)

player.move_forward()
player.push()
player.push()
player.push()
player.push()
player.push()
player.turn_right()
player.move_forward()
player.move_forward()
player.move_forward()
player.push()
player.push()
player.push()
player.turn_right()
player.move_forward()
player.move_forward()
player.push()
player.push()
player.push()
player.turn_right()
player.move_forward()
player.push()
player.push()
player.turn_right()
player.push()
player.push()

wait_quit()
```

**Контроль с `for`, без `if`: 20 строк.**

```python
from codomir import player, set_map, wait_quit, maps

set_map(maps.conditions.map9)

player.move_forward()
for i in range(5):
    player.push()
player.turn_right()
for i in range(3):
    player.move_forward()
for i in range(3):
    player.push()
player.turn_right()
for i in range(2):
    player.move_forward()
for i in range(3):
    player.push()
player.turn_right()
player.move_forward()
for i in range(2):
    player.push()
player.turn_right()
for i in range(2):
    player.push()

wait_quit()
```

**Типичные ошибки:** Остановиться, когда ящик занял монету, или сделать лишний шаг после победы.

### Решения карты 10

**Условное: 24 строк.**

```python
from codomir import player, set_map, wait_quit, maps

set_map(maps.conditions.map10)

for i in range(2):
    for j in range(6):
        if player.is_box_ahead():
            player.push()
        else:
            player.move_forward()
    player.turn_left()
for i in range(5):
    if player.is_box_ahead():
        player.push()
    else:
        player.move_forward()
player.turn_left()
for i in range(3):
    if player.is_box_ahead():
        player.push()
    else:
        player.move_forward()
player.turn_left()
for i in range(2):
    if player.is_box_ahead():
        player.push()
    else:
        player.move_forward()

wait_quit()
```

**Кратчайшее линейное: 26 строк.**

```python
from codomir import player, set_map, wait_quit, maps

set_map(maps.conditions.map10)

player.move_forward()
player.move_forward()
player.move_forward()
player.push()
player.push()
player.push()
player.turn_left()
player.move_forward()
player.push()
player.push()
player.push()
player.push()
player.push()
player.turn_left()
player.move_forward()
player.move_forward()
player.push()
player.push()
player.push()
player.turn_left()
player.push()
player.push()
player.push()
player.turn_left()
player.push()
player.push()

wait_quit()
```

**Контроль с `for`, без `if`: 19 строк.**

```python
from codomir import player, set_map, wait_quit, maps

set_map(maps.conditions.map10)

for i in range(3):
    player.move_forward()
for i in range(3):
    player.push()
player.turn_left()
player.move_forward()
for i in range(5):
    player.push()
player.turn_left()
for i in range(2):
    player.move_forward()
for i in range(3):
    player.push()
player.turn_left()
for i in range(3):
    player.push()
player.turn_left()
for i in range(2):
    player.push()

wait_quit()
```

**Типичные ошибки:** Скопировать правые повороты карты 9; изменить правило выбора действия вместо направления маршрута.

## Запуск и проверка

Из корня репозитория с установленными зависимостями запустите демо, например в PowerShell:

```powershell
.venv/Scripts/python.exe demo/codomir/conditions/map1.py
.venv/Scripts/python.exe demo/codomir/conditions/map4.py
```

Замените номер на любой от 1 до 10. Окно остаётся открытым в `wait_quit()`;
закройте его перед следующим запуском. Для наблюдения игры нужен обычный видеодрайвер.

Автоматическая проверка без экрана (переменные задаются до импорта пакетов):

```powershell
$env:SDL_VIDEODRIVER = 'dummy'
$env:SDL_AUDIODRIVER = 'dummy'
New-Item -ItemType Directory -Force artifacts/conditions | Out-Null
.venv/Scripts/python.exe -m pytest tests/test_codomir_conditions.py tests/test_codomir_validator.py -p no:cacheprovider --basetemp=artifacts/conditions/lesson-check
```

`--basetemp` — отдельный временный каталог для pytest; не указывайте каталог с нужными файлами.
После проверки для видимых демо в той же PowerShell-сессии уберите dummy-драйверы:

```powershell
Remove-Item Env:SDL_VIDEODRIVER
Remove-Item Env:SDL_AUDIODRIVER
```

В Linux с существующей `.venv`:

```bash
source .venv/bin/activate
SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy python -m pytest tests/test_codomir_conditions.py tests/test_codomir_validator.py
```

Схемы, варианты и длины хранятся в
[`tests/fixtures/codomir_conditions.json`](../../tests/fixtures/codomir_conditions.json),
правила подсчёта — в [описании манифеста](../../tests/fixtures/codomir_conditions.md).
Исполняемые образцы находятся в [`demo/codomir/conditions/`](../../demo/codomir/conditions/).
Подробности проверки серии и её результаты — в [отчёте проверки](conditions-verification.md).

## Цветные цели: карты 11–20

Вторая часть добавляет десять простых упражнений на `if/else`. Карты 1–10 выше по-прежнему ведут героя к монете; карты 11–20 расставляют цветные ящики по целям. Здесь один-два ящика и пути на 2–18 выполненных команд. Одна неизменная решающая часть проходит все заявленные расстановки. Условия выбирают по текущему миру, а не счётчику цикла. Простые постоянные `for` сокращают повторы; вложенные циклы и условия в эти упражнения не входят. Полезный `if` не обязан сокращать исходник. Для длинных головоломок есть отдельный [урок Sokoban](sokoban_ru.md).

Обведённый тайл с маленьким ящиком — цель, не ромб и не монета. Для победы каждый ящик должен стоять на цели своего цвета, а все цели должны быть заполнены. Герою не нужно заканчивать на особой клетке. Вне своей цели ящик приглушённый, включая цель чужого цвета; на своей цели он яркий. Яркость меняет вид, но не цвет и не подвижность до общей победы. После снятия ящик снова приглушённый.

`player.push()` сдвигает соседний ящик и героя на клетку. Толчок без ящика, в стену/границу или другой ящик приводит к проигрышу без изменения их логических позиций. Шаг в стену/границу или ящик тоже приводит к проигрышу. `player.reset()` восстанавливает выбранный старт, направление RIGHT, цвета и состояние завершения после части пути, проигрыша или победы. Начинается новый запуск; полностью решённый пользовательский старт сразу побеждает снова. `on_complete` получает один результат за запуск. Авторские карты не решены полностью на старте.

### Проверяйте мир заново

`player.is_box_ahead()` проверяет любой соседний ящик; `player.is_box_ahead("red")` — его цвет. `player.is_box_on_target_ahead()` даёт True только для соседнего ящика на цели своего цвета. Пустая цель, пустой пол и ящик чужого цвета дают False. Оба датчика чистые: без движения, поворота, толчка и изменения состояния. «Впереди» относится к текущему направлению. После поворота или толчка проверяйте заново: старый ответ описывает старое состояние. Старые ящики без цвета считаются коричневыми; на картах без целей проверка своей цели даёт False. Неподдерживаемая строка цвета вызывает `ValueError`.

Ветвь может содержать несколько прямых команд, например обход ящика перед толчком. Предскажите оба пути на бумаге и выберите датчиком. На картах 17 и 20 два решения независимы: проверьте T/T, T/F, F/T и F/F, а не только две одинаковые пары.

Координаты `(x,y)` от 0 до 7: x вправо, y вниз. Клетка 64 пикселя, окно 512×512. В геометрии `#` — стена, `.` — пол, `>` — Spawn с начальным направлением RIGHT. Ящики и цели — отдельные слои: таблицы задают все цветные позиции, включая цели под ящиками или героем. Цвета в API: `brown` — коричневый, `red` — красный, `blue` — синий, `green` — зелёный, `gray` — серый.

## Каталог упражнений

### 11. Толкнуть или шагнуть

**Задание:** Выберите толчок или шаг, затем выполните общий последний толчок.

**Подсказка:** Проверьте соседнюю клетку перед первым действием.

```text
########
########
########
#>...###
########
########
########
########
```

**Цели (все расстановки):** brown (4,3).

| Расстановка | Начальные ящики |
| --- | --- |
| `near` | brown (2,3) |
| `far` | brown (3,3) |

[Демо для запуска](../../demo/codomir/conditions/map11.py).

### 12. Проверить после поворота

**Задание:** Поверните вниз и доставьте красный одной программой для обеих позиций.

**Подсказка:** Читайте датчик после поворота.

```text
########
########
##>#####
##.#####
##.#####
##.#####
########
########
```

**Цели (все расстановки):** red (2,5).

| Расстановка | Начальные ящики |
| --- | --- |
| `near` | red (2,3) |
| `far` | red (2,4) |

[Демо для запуска](../../demo/codomir/conditions/map12.py).

### 13. Доставка влево

**Задание:** Развернитесь и выберите первое действие на пути влево.

**Подсказка:** Два левых поворота меняют направление, но не позицию.

```text
########
########
########
#...>###
########
########
########
########
```

**Цели (все расстановки):** blue (1,3).

| Расстановка | Начальные ящики |
| --- | --- |
| `near` | blue (3,3) |
| `far` | blue (2,3) |

[Демо для запуска](../../demo/codomir/conditions/map13.py).

### 14. Глубина бокового подхода

**Задание:** Выберите глубину обхода вниз, чтобы подойти к зелёному снизу.

**Подсказка:** В одной ветви нужен дополнительный шаг вниз и толчок вверх.

```text
########
########
###.####
##>.####
##..####
##..####
########
########
```

**Цели (все расстановки):** green (3,2).

| Расстановка | Начальные ящики |
| --- | --- |
| `near` | green (3,3) |
| `lower` | green (3,4) |

[Демо для запуска](../../demo/codomir/conditions/map14.py).

### 15. Выровнять и завернуть

**Задание:** Выровняйте серый в правом столбце и доставьте вверх.

**Подсказка:** Первый шаг общий; проверяйте клетку после него.

```text
########
########
####.###
#>...###
###..###
########
########
########
```

**Цели (все расстановки):** gray (4,2).

| Расстановка | Начальные ящики |
| --- | --- |
| `left` | gray (3,3) |
| `aligned` | gray (4,3) |

[Демо для запуска](../../demo/codomir/conditions/map15.py).

### 16. Выбрать сторону подхода

**Задание:** Выберите путь к нужной стороне коричневого ящика.

**Подсказка:** Расстановки требуют подходов с разных сторон.

```text
########
##..####
#.>.####
#...####
########
########
########
########
```

**Цели (все расстановки):** brown (3,3).

| Расстановка | Начальные ящики |
| --- | --- |
| `upper` | brown (3,2) |
| `left` | brown (2,3) |

[Демо для запуска](../../demo/codomir/conditions/map16.py).

### 17. Две независимые проверки

**Задание:** Доставьте красный и синий в отдельных коридорах с двумя независимыми проверками.

**Подсказка:** Позиция второго ящика не зависит от первого.

```text
########
########
#>...###
#.######
#....###
########
########
########
```

**Цели (все расстановки):** red (4,2); blue (4,4).

| Расстановка | Начальные ящики |
| --- | --- |
| `2_2` | red (2,2); blue (2,4) |
| `2_3` | red (2,2); blue (3,4) |
| `3_2` | red (3,2); blue (2,4) |
| `3_3` | red (3,2); blue (3,4) |

[Демо для запуска](../../demo/codomir/conditions/map17.py).

### 18. На своей ли цели

**Задание:** Оставьте правильно стоящий красный или переставьте перепутанные цвета.

**Подсказка:** Ящик на цели не обязательно стоит на своей цели.

```text
########
########
###...##
##>...##
##....##
##...###
########
########
```

**Цели (все расстановки):** red (3,3); blue (4,3).

| Расстановка | Начальные ящики |
| --- | --- |
| `matching` | red (3,3); blue (4,4) |
| `wrong_color` | blue (3,3); red (4,4) |

[Демо для запуска](../../demo/codomir/conditions/map18.py).

### 19. Маршрут по цвету

**Задание:** Выберите маршрут по цвету впереди и заполните обе цели.

**Подсказка:** В обеих расстановках впереди есть ящик; спросите именно о зелёном.

```text
########
########
###...##
##>...##
##....##
##...###
########
########
```

**Цели (все расстановки):** green (3,2); gray (4,3).

| Расстановка | Начальные ящики |
| --- | --- |
| `ordered` | green (3,3); gray (4,4) |
| `swapped` | gray (3,3); green (4,4) |

[Демо для запуска](../../demo/codomir/conditions/map19.py).

### 20. Две противоположные ниши

**Задание:** Доставьте красный вверх, синий вниз, проверяя каждый подход отдельно.

**Подсказка:** После первой доставки перейдите к верхней стороне синего.

```text
########
####..##
###...##
##>...##
##..#.##
##..####
########
########
```

**Цели (все расстановки):** red (3,2); blue (5,4).

| Расстановка | Начальные ящики |
| --- | --- |
| `3_2` | red (3,3); blue (5,2) |
| `3_3` | red (3,3); blue (5,3) |
| `4_2` | red (3,4); blue (5,2) |
| `4_3` | red (3,4); blue (5,3) |

[Демо для запуска](../../demo/codomir/conditions/map20.py).

### Расстановки преподавателя из checkout

Экспортируйте любое имя из каталога (`main` также обозначает базовую расстановку):

```powershell
.venv/Scripts/python.exe -m tests.targets_validator --series conditions --map 11 --variant far --output artifacts/map11-far.tmx
```

В копии демо замените только строку `set_map(...)`, затем выполните ту же решающую часть:

```python
set_map("artifacts/map11-far.tmx")
```

Запускайте из корня репозитория. Геометрия, цели, Spawn и решающие команды одинаковы; меняются только начальные ящики. CLI — учебный инструмент checkout, не API wheel. Неизвестное имя — ошибка.

### Вопросы и домашнее задание

Почему пустая цель даёт False? Почему ответ датчика меняется после поворота? Отличите на карте 18 яркий красный от синего на красной цели. Дома предскажите обе проверки для четырёх расстановок карты 20, запустите неизменную программу и сравните трассы. Объясните неудачный толчок и покажите reset после проигрыша.

## Решения и трассы для преподавателя

Оставьте этот раздел закрытым, пока ученики решают каталог. Каждая программа — полное публичное демо. `wait_quit()` оставляет окно открытым. T/F — ответы датчиков по порядку; W — шаг, P — толчок, L/R — поворот влево/вправо. Выполненные команды считают только W/P/L/R. Строки исходника и заголовки циклов — другая метрика: цикл выполняет строку много раз. Датчики ничего не перемещают. Трассы сверяются с настоящим движком; см. [отчёт проверки](colored-targets-verification.md).

### 11

```python
from codomir import player, set_map, maps, wait_quit

set_map(maps.conditions.map11)

# Deliver the brown box to its outlined target.
# Predict the first check: True for the near box, False for the far box.
# Hint: both branches leave one final push to the same target.
if player.is_box_ahead():
    player.push()
else:
    player.move_forward()
player.push()

wait_quit()
```

| Расстановка | Проверки | Команд | Толчков | Трасса действий |
| --- | --- | --- | --- | --- |
| `near` | T | 2 | 2 | `P P` |
| `far` | F | 2 | 1 | `W P` |

### 12

```python
from codomir import player, set_map, maps, wait_quit

set_map(maps.conditions.map12)

# Turn down and deliver the red box to its outlined target.
# Predict the check after turning: True for the near box, False for the far box.
# Hint: check the new direction before choosing a push or a step.
player.turn_right()
if player.is_box_ahead():
    player.push()
else:
    player.move_forward()
player.push()

wait_quit()
```

| Расстановка | Проверки | Команд | Толчков | Трасса действий |
| --- | --- | --- | --- | --- |
| `near` | T | 3 | 2 | `R P P` |
| `far` | F | 3 | 1 | `R W P` |

### 13

```python
from codomir import player, set_map, maps, wait_quit

set_map(maps.conditions.map13)

# Turn left twice and deliver the blue box to its outlined target.
# Predict the check after turning: True for the near box, False for the far box.
# Hint: two left turns face the corridor; both branches leave one final push.
for i in range(2):
    player.turn_left()
if player.is_box_ahead():
    player.push()
else:
    player.move_forward()
player.push()

wait_quit()
```

| Расстановка | Проверки | Команд | Толчков | Трасса действий |
| --- | --- | --- | --- | --- |
| `near` | T | 4 | 2 | `L L P P` |
| `far` | F | 4 | 1 | `L L W P` |

### 14

```python
from codomir import player, set_map, maps, wait_quit

set_map(maps.conditions.map14)

# Deliver the green box to the target in the upper side niche.
# Predict the check: True for the near box, False for the lower box.
# Hint: choose how far down to walk before approaching the box from below.
if player.is_box_ahead():
    player.turn_right()
    player.move_forward()
    player.turn_left()
    player.move_forward()
    player.turn_left()
else:
    player.turn_right()
    player.move_forward()
    player.move_forward()
    player.turn_left()
    player.move_forward()
    player.turn_left()
    player.push()
player.push()

wait_quit()
```

| Расстановка | Проверки | Команд | Толчков | Трасса действий |
| --- | --- | --- | --- | --- |
| `near` | T | 6 | 1 | `R W L W L P` |
| `lower` | F | 8 | 2 | `R W W L W L P P` |

### 15

```python
from codomir import player, set_map, maps, wait_quit

set_map(maps.conditions.map15)

# Deliver the gray box to the target above the right end of the corridor.
# Predict the check after the first step: True for left, False for aligned.
# Hint: align the box before walking around it to push upward.
player.move_forward()
if player.is_box_ahead():
    player.push()
else:
    player.move_forward()
player.turn_right()
player.move_forward()
player.turn_left()
player.move_forward()
player.turn_left()
player.push()

wait_quit()
```

| Расстановка | Проверки | Команд | Толчков | Трасса действий |
| --- | --- | --- | --- | --- |
| `left` | T | 8 | 2 | `W P R W L W L P` |
| `aligned` | F | 8 | 1 | `W W R W L W L P` |

### 16

```python
from codomir import player, set_map, maps, wait_quit

set_map(maps.conditions.map16)

# Deliver the brown box to its outlined target.
# Predict the check: True for upper, False for left.
# Hint: take the upper route for True and the left route for False.
if player.is_box_ahead():
    player.turn_left()
    player.move_forward()
    player.turn_right()
    player.move_forward()
    player.turn_right()
    player.push()
else:
    player.turn_left()
    player.turn_left()
    player.move_forward()
    player.turn_left()
    player.move_forward()
    player.turn_left()
    player.push()

wait_quit()
```

| Расстановка | Проверки | Команд | Толчков | Трасса действий |
| --- | --- | --- | --- | --- |
| `upper` | T | 6 | 1 | `L W R W R P` |
| `left` | F | 7 | 1 | `L L W L W L P` |

### 17

```python
from codomir import player, set_map, maps, wait_quit

set_map(maps.conditions.map17)

# Deliver the red and blue boxes to their matching outlined targets.
# Predict both checks: 2_2 gives True/True; 2_3 gives True/False;
# 3_2 gives False/True; 3_3 gives False/False.
# Hint: check each corridor independently, then share the final push.
if player.is_box_ahead():
    player.push()
else:
    player.move_forward()
player.push()
for i in range(2):
    player.turn_left()
for i in range(2):
    player.move_forward()
player.turn_left()
for i in range(2):
    player.move_forward()
player.turn_left()
if player.is_box_ahead():
    player.push()
else:
    player.move_forward()
player.push()

wait_quit()
```

| Расстановка | Проверки | Команд | Толчков | Трасса действий |
| --- | --- | --- | --- | --- |
| `2_2` | T, T | 12 | 4 | `P P L L W W L W W L P P` |
| `2_3` | T, F | 12 | 3 | `P P L L W W L W W L W P` |
| `3_2` | F, T | 12 | 3 | `W P L L W W L W W L P P` |
| `3_3` | F, F | 12 | 2 | `W P L L W W L W W L W P` |

### 18

```python
from codomir import player, set_map, maps, wait_quit

set_map(maps.conditions.map18)

# Deliver the red and blue boxes to their matching outlined targets.
# Predict the check: matching gives True; wrong_color gives False.
# Hint: leave a correctly placed box alone and choose the route by its target.
if player.is_box_on_target_ahead():
    player.turn_right()
    player.move_forward()
    player.move_forward()
    player.turn_left()
    player.move_forward()
    player.move_forward()
    player.turn_left()
    player.push()
else:
    player.push()
    player.turn_left()
    player.move_forward()
    player.turn_right()
    player.move_forward()
    player.move_forward()
    player.turn_right()
    player.move_forward()
    player.move_forward()
    player.turn_right()
    player.push()
    player.turn_left()
    player.move_forward()
    player.turn_right()
    player.move_forward()
    player.turn_right()
    player.push()

wait_quit()
```

| Расстановка | Проверки | Команд | Толчков | Трасса действий |
| --- | --- | --- | --- | --- |
| `matching` | T | 8 | 1 | `R W W L W W L P` |
| `wrong_color` | F | 17 | 3 | `P L W R W W R W W R P L W R W R P` |

### 19

```python
from codomir import player, set_map, maps, wait_quit

set_map(maps.conditions.map19)

# Deliver the green and gray boxes to their matching outlined targets.
# Predict the check: ordered gives True; swapped gives False.
# Hint: use the nearest box's color to choose the route, then share the final push.
if player.is_box_ahead('green'):
    player.turn_right()
    player.move_forward()
    player.move_forward()
    player.turn_left()
    player.move_forward()
    player.move_forward()
    player.turn_left()
    player.push()
    player.turn_left()
    player.move_forward()
    player.turn_right()
else:
    player.push()
    player.turn_left()
    player.move_forward()
    player.turn_right()
    player.move_forward()
    player.move_forward()
    player.turn_right()
    player.move_forward()
    player.move_forward()
    player.turn_right()
    player.push()
    player.turn_left()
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
| `ordered` | T | 12 | 2 | `R W W L W W L P L W R P` |
| `swapped` | F | 18 | 4 | `P L W R W W R W W R P L W R W R P P` |

### 20

```python
from codomir import player, set_map, maps, wait_quit

set_map(maps.conditions.map20)

# Deliver the red box to the upper niche and the blue box to the lower niche.
# Predict the checks: 3_2 -> True/True, 3_3 -> True/False,
# 4_2 -> False/True, and 4_3 -> False/False.
# Hint: approach the red box from below and the blue box from above.
if player.is_box_ahead():
    player.turn_right()
    player.move_forward()
    player.turn_left()
    player.move_forward()
    player.turn_left()
else:
    player.turn_right()
    player.move_forward()
    player.move_forward()
    player.turn_left()
    player.move_forward()
    player.turn_left()
    player.push()
player.push()
player.turn_right()
player.move_forward()
player.turn_left()
for i in range(2):
    player.move_forward()
player.turn_right()
player.move_forward()
player.turn_right()
if player.is_box_ahead():
    player.push()
else:
    player.move_forward()
player.push()

wait_quit()
```

| Расстановка | Проверки | Команд | Толчков | Трасса действий |
| --- | --- | --- | --- | --- |
| `3_2` | T, T | 16 | 3 | `R W L W L P R W L W W R W R P P` |
| `3_3` | T, F | 16 | 2 | `R W L W L P R W L W W R W R W P` |
| `4_2` | F, T | 18 | 4 | `R W W L W L P P R W L W W R W R P P` |
| `4_3` | F, F | 18 | 3 | `R W W L W L P P R W L W W R W R W P` |

## Запуск и проверка новых карт

Из корня репозитория с установленными зависимостями:

```powershell
.venv/Scripts/python.exe demo/codomir/conditions/map11.py
```

Закройте окно перед следующим демо. Для повтора вызовите `player.reset()` и снова выполните решающие команды. Проверка без окна из checkout:

```powershell
$env:SDL_VIDEODRIVER = 'dummy'
$env:SDL_AUDIODRIVER = 'dummy'
.venv/Scripts/python.exe -m pytest tests/test_codomir_targets.py tests/test_targets_validator.py tests/test_targets_tmx.py -p no:cacheprovider --basetemp=artifacts/targets-lesson-check
```

Для `--basetemp` используйте отдельную временную папку без нужных файлов. Удалите переменные командами `Remove-Item Env:SDL_VIDEODRIVER` и `Remove-Item Env:SDL_AUDIODRIVER`, чтобы снова видеть окно. Для тестов нужен checkout, не только установленный пакет.
