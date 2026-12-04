# Graph Algorithms — notatki i ściąga

Notatki do repozytorium **Algorithms-playground**. Obejmują dziesięć tematów z naszych implementacji w Pythonie: od BFS i DFS, przez najkrótsze ścieżki i minimalne drzewa rozpinające, aż po maksymalny przepływ i Floyd–Warshalla.

Każda sekcja zawiera intuicję, pseudokod, złożoność, zastosowania oraz typowe błędy. Pseudokod wykorzystuje wspólną klasę `Graph` z repozytorium. Nie jest to zestaw pełnych implementacji Pythona — te pozostają w odpowiednich modułach.

## Spis treści

- [0. Reprezentacja grafu i notacja](#0-reprezentacja-grafu-i-notacja)
- [1. BFS — Breadth-First Search](#1-bfs--breadth-first-search)
- [2. DFS — Depth-First Search](#2-dfs--depth-first-search)
- [3. Dijkstra](#3-dijkstra)
- [4. Bellman–Ford](#4-bellmanford)
- [5. Union-Find (DSU)](#5-union-find-dsu)
- [6. Kruskal](#6-kruskal)
- [7. Prim](#7-prim)
- [8. Ford–Fulkerson](#8-fordfulkerson)
- [9. Edmonds–Karp](#9-edmondskarp)
- [10. Floyd–Warshall](#10-floydwarshall)
- [11. Tabela porównawcza](#11-tabela-porównawcza)
- [12. Jak wybrać algorytm?](#12-jak-wybrać-algorytm)
- [13. Testy kontrolne](#13-testy-kontrolne)
- [14. Najważniejsze rzeczy do zapamiętania](#14-najważniejsze-rzeczy-do-zapamiętania)

---

## 0. Reprezentacja grafu i notacja

- $V$ — liczba wierzchołków.
- $E$ — liczba krawędzi oryginalnego grafu (w nieskierowanym grafie każdą liczymy raz).
- $w(u,v)$ — waga krawędzi.
- $d[v]$ — aktualna najlepsza znana odległość od źródła do `v`.
- $c(u,v)$ — przepustowość (*capacity*).
- $F$ — wartość maksymalnego przepływu.
- $\alpha(V)$ — odwrotna funkcja Ackermanna, rosnąca niezwykle wolno.

Złożoność pamięciowa w notatkach oznacza **pamięć pomocniczą wraz z przechowywanym wynikiem**, ale bez wejściowego grafu. Przyjmujemy amortyzowane O(1) dla typowych operacji na słownikach i zbiorach Pythona. Złożoności kopcowe dotyczą implementacji z `heapq` i potencjalnymi duplikatami (lazy heap), o ile nie zaznaczono inaczej.

### 0.1. Nasza klasa `Graph`

```python
# Przykładowy fragment interfejsu — graphs/graph.py

graph.vertices  # lista wierzchołków

graph.adj       # dict: vertex -> list[(neighbor, weight)]

graph.edges     # list[(u, v, weight)]

graph.directed  # bool
```

W grafie nieskierowanym `graph.adj` zawiera krawędź w obu kierunkach, ale `graph.edges` przechowuje każdą dodaną krawędź tylko raz. W skierowanym `graph.adj` zawiera krawędzie wychodzące z wierzchołka.

### 0.2. Którą reprezentację wybrać?

| Reprezentacja | Pamięć | Iteracja po sąsiadach `u` | Sprawdzenie konkretnej krawędzi | Przykładowe zastosowanie |
|---|---:|---:|---:|---|
| Adjacency list | O(V + E) | O(deg(u)) | O(deg(u)) | BFS, DFS, Dijkstra, Prim |
| Edge list (sama lista) | O(E) | O(E) | O(E) | Kruskal, Bellman–Ford |
| Adjacency matrix | O(V²) | O(V) | O(1) | Gęste grafy, Floyd–Warshall |
| Dict of dicts (słowniki sąsiedztwa) | O(V + E) | O(deg(u)) | O(1) średnio | Residual graph, dynamiczne zmiany wag |

`deg(u)` oznacza liczbę sąsiadów/krawędzi wychodzących z `u`. Edge list nie opisuje samodzielnie izolowanych wierzchołków — ich listę trzeba przechowywać osobno.

### 0.3. Wspólny graf testowy

```python
from graphs.graph import Graph

graph = Graph(directed=False)

graph.add_edge("A", "B", 4)
graph.add_edge("A", "C", 2)
graph.add_edge("B", "C", 1)
graph.add_edge("B", "D", 5)
graph.add_edge("C", "D", 8)
graph.add_edge("C", "E", 10)
graph.add_edge("D", "E", 2)
graph.add_edge("D", "F", 6)
graph.add_edge("E", "F", 3)

# Opcjonalnie: graph.visualize()
```

```mermaid
graph LR
    A ---|4| B
    A ---|2| C
    B ---|1| C
    B ---|5| D
    C ---|8| D
    C ---|10| E
    D ---|2| E
    D ---|6| F
    E ---|3| F
```

Dijkstra od `A`: `A=0, B=3, C=2, D=8, E=10, F=13`. Kruskal i Prim: koszt MST = **13**. To, że najkrótsza ścieżka A–F i MST mają akurat identyczny koszt w tym przykładzie, jest przypadkiem — rozwiązują różne problemy.

---

## 1. BFS — Breadth-First Search

**Plik:** `graphs/traversal/bfs.py`  
**Paradygmat:** przeszukiwanie wszerz  
**Struktura danych:** kolejka FIFO (`collections.deque`).

### Intuicja

Zaczynamy od wierzchołka źródłowego i odwiedzamy jego bezpośrednich sąsiadów. Dopiero potem odwiedzamy sąsiadów sąsiadów itd. BFS eksploruje graf warstwami według odległości mierzonej liczbą krawędzi.

Dla naszego grafu od `A`:

| Warstwa | Wierzchołki | Liczba krawędzi od A |
|---|---|---:|
| 0 | A | 0 |
| 1 | B, C | 1 |
| 2 | D, E | 2 |
| 3 | F | 3 |

Przykładowa kolejność przetwarzania: `A B C D E F`.

### Pseudokod

```text
BFS(G, start):
    visited = {start}
    queue = FIFO_QUEUE(start)
    distance[start] = 0
    parent[start] = NONE

    while queue is not empty:
        u = queue.pop_front()
        process(u)

        for each (v, weight) in G.adj[u]:
            if v not in visited:
                visited.add(v)
                parent[v] = u
                distance[v] = distance[u] + 1
                queue.push_back(v)

    return distance, parent
```

`parent` i `distance` są opcjonalne, jeśli chcemy tylko wypisać kolejność odwiedzania.

### Dlaczego działa?

Kolejka FIFO zapewnia przetwarzanie w niemalejącej odległości od źródła. Gdy po raz pierwszy odkrywamy wierzchołek `v`, nie może istnieć krótsza ścieżka pod względem liczby krawędzi, której BFS wcześniej nie rozważył.

### Złożoność

- Czas: **O(V + E)** przy liście sąsiedztwa, O(V²) przy macierzy.
- Pamięć: **O(V)** — kolejka, `visited`, opcjonalnie `parent` i `distance`.
- Odwiedzane są tylko wierzchołki osiągalne ze źródła. Pełne przeszukanie niespójnego grafu wymaga zewnętrznej pętli po wierzchołkach.

### Kiedy używać?

- Najkrótsza ścieżka w grafie nieważonym lub przy jednakowych dodatnich wagach.
- Minimalna liczba ruchów: labirynt, plansza, transformacje stanów.
- Sprawdzanie osiągalności, spójności i dwudzielności grafu.
- Level-order traversal drzewa.
- Jako podprocedura w Edmondsie–Karpie i algorytmie Kahna.

Przykładowe zadania LeetCode: 994 Rotting Oranges, 127 Word Ladder, 1091 Shortest Path in Binary Matrix.

### Typowe pułapki

- Oznaczaj `visited` **przy dodawaniu do kolejki**, nie dopiero przy zdejmowaniu. W trójkącie A–B–C–A w przeciwnym razie B może ponownie dodać C, które już czeka w kolejce.
- `list.pop(0)` to O(V) w najgorszym przypadku. `deque.popleft()` to O(1).
- BFS ignorujący wagi nie znajduje ogólnie najtańszej ścieżki w grafie ważonym.
- Przy BFS z wielu źródeł dodaj wszystkie źródła do kolejki na początku z odległością 0.

> Do zapamiętania: **BFS = FIFO + odwiedzanie warstwami + najkrótsza liczba krawędzi.**

---

## 2. DFS — Depth-First Search

**Plik:** `graphs/traversal/dfs.py`  
**Paradygmat:** przeszukiwanie w głąb  
**Struktura danych:** stos LIFO albo stos wywołań rekurencyjnych.

### Intuicja

Wybieramy sąsiada i schodzimy możliwie głęboko, zanim wrócimy do wcześniejszego wierzchołka (*backtracking*). W klasycznym rekurencyjnym DFS aktualne wywołanie nie kończy się, dopóki nie przetworzymy jego nieodwiedzonych sąsiadów.

Dla naszego grafu rekurencyjny DFS (w kolejności dodawania krawędzi) zwraca `A B C D E F`. Kolejność nie jest unikalna — zależy od kolejności sąsiadów.

### Pseudokod — rekurencyjny

```text
DFS(G, start):
    visited = empty set
    DFS_VISIT(start)

DFS_VISIT(u):
    visited.add(u)
    process(u)

    for each (v, weight) in G.adj[u]:
        if v not in visited:
            DFS_VISIT(v)
```

Aby przeszukać cały graf, zamiast pojedynczego wywołania `DFS_VISIT(start)` iterujemy po wszystkich wierzchołkach i wywołujemy `DFS_VISIT` dla każdego jeszcze nieodwiedzonego.

### Pseudokod — iteracyjny, zachowujący kolejność rekurencji

```text
DFS_ITERATIVE(G, start):
    visited = empty set
    stack = [start]

    while stack is not empty:
        u = stack.pop()

        if u in visited:
            continue

        visited.add(u)
        process(u)

        for each (v, weight) in REVERSE(G.adj[u]):
            if v not in visited:
                stack.push(v)
```

Odwracamy kolejność sąsiadów, ponieważ stos działa według LIFO. Oznaczenie przy `pop()` pozwala dotrzeć do wierzchołka przez aktualnie eksplorowaną gałąź, nawet jeśli wcześniej został dodany na stos inną drogą.

Istnieje też wersja z oznaczaniem `visited` przy `push()`. Jest poprawna do sprawdzania osiągalności i odwiedza każdy wierzchołek raz, ale może nie tworzyć klasycznego drzewa DFS. Przykład: w trójkącie A–B–C–A od razu oznacza B i C jako odkryte przez A, zamiast odkrywać jeden przez drugi.

Jeśli potrzebujemy zarówno dokładnej semantyki rekurencji, jak i O(V) pamięci pomocniczej, używamy stosu ramek `(vertex, iterator_sąsiadów)` i odkrywamy po jednym sąsiedzie naraz. Wtedy ramkę zdejmujemy po wyczerpaniu jej sąsiadów.

### Trzy kolory (akademicka wersja DFS)

| Kolor | Znaczenie |
|---|---|
| WHITE | Wierzchołek jeszcze nieodkryty |
| GRAY | Odkryty i aktywny na ścieżce rekurencji |
| BLACK | W pełni przetworzony |

W grafie skierowanym krawędź do wierzchołka GRAY oznacza cykl (*back edge*). W nieskierowanym trzeba ignorować krawędź powrotną do rodzica; przy wielokrawędziach potrzebna jest identyfikacja konkretnej krawędzi.

### Złożoność

- Czas: **O(V + E)** przy liście sąsiedztwa, O(V²) przy macierzy.
- Pamięć: **O(V)** dla rekurencji, ramek stosu lub wersji oznaczającej przy `push()`.
- W prostej wersji z oznaczaniem przy `pop()` stos może zawierać duplikaty: **O(V + E)** pamięci w najgorszym przypadku.

### Kiedy używać?

- Osiągalność i składowe spójności (graf nieskierowany).
- Wykrywanie cykli, sortowanie topologiczne, SCC.
- Przeszukiwanie drzewa i backtracking.
- Wyszukiwanie ścieżki powiększającej w Fordzie–Fulkersonie.

Przykładowe zadania LeetCode: 200 Number of Islands, 133 Clone Graph, 207 Course Schedule.

### Typowe pułapki

- Nie mieszaj oznaczania przy `push()` z pomijaniem wszystkich odwiedzonych przy `pop()`. Jeżeli oznaczysz źródło przed pętlą, a potem natychmiast je pominiesz, DFS nic nie zrobi.
- Rekurencja w Pythonie może skończyć się `RecursionError` przy długiej ścieżce.
- Sam `visited` nie wystarcza do ogólnej detekcji cyklu w grafie skierowanym — trzeba rozróżnić aktywną ścieżkę od zakończonych wywołań.
- DFS nie gwarantuje najkrótszej ścieżki.

> Do zapamiętania: **DFS = LIFO / rekurencja + eksploracja w głąb + backtracking.**

---

## 3. Dijkstra

**Plik:** `graphs/shortest_path/dijkstra.py`  
**Problem:** Single-Source Shortest Path (SSSP)  
**Paradygmat:** greedy  
**Struktura danych:** min-heap (`heapq`).

### Intuicja

To odpowiednik przeszukiwania warstwami, ale warstwy są definiowane przez całkowity koszt, a nie liczbę krawędzi. Zawsze wybieramy wierzchołek o najmniejszej aktualnie znanej odległości.

Dla grafu z nieujemnymi wagami, gdy pobieramy aktualny wpis wierzchołka z min-heapa, jego odległość jest już optymalna. Dalsze przejścia przez graf nie mogą zmniejszyć kosztu przez ujemną krawędź, bo takich krawędzi nie ma.

### Relaksacja krawędzi

$$d[v] \gets \min(d[v], d[u] + w(u,v))$$

Jeżeli przez `u` da się dotrzeć do `v` taniej, aktualizujemy odległość i opcjonalnie rodzica `v`.

### Pseudokod

```text
DIJKSTRA(G, start, end = NONE):
    d[v] = INFINITY for every v
    d[start] = 0
    pq = MIN_HEAP((0, start))

    while pq is not empty:
        dist, u = pq.pop_min()

        if dist > d[u]:
            continue

        if end is not NONE and u == end:
            return dist

        for each (v, w) in G.adj[u]:
            candidate = dist + w

            if candidate < d[v]:
                d[v] = candidate
                parent[v] = u
                pq.push((candidate, v))

    if end is not NONE:
        return INFINITY

    return d
```

`parent` można pominąć, gdy interesują nas wyłącznie odległości. Wariant z `visited` przy pobieraniu z kopca również jest poprawny dla nieujemnych wag.

### Przykład

Z A do B bezpośredni koszt wynosi 4, ale przez C koszt wynosi `2 + 1 = 3`. W kopcu pojawią się oba wpisy `(4, B)` i `(3, B)`. Po przetworzeniu aktualnego `(3, B)` stary wpis `(4, B)` zostanie pominięty.

Najkrótsza ścieżka od A do F w naszym grafie:

```text
A -> C -> B -> D -> E -> F
2 + 1 + 5 + 2 + 3 = 13
```

### Dlaczego ujemne wagi łamią Dijkstrę?

```mermaid
graph LR
    A -->|2| B
    A -->|5| C
    C -->|-4| B
```

B zostanie pobrane z kopca z odległością 2 przed C (odległość 5). Tymczasem rzeczywista najlepsza ścieżka A → C → B ma koszt `5 - 4 = 1`. Założenie, że pobrany wierzchołek jest już ostatecznie rozstrzygnięty, nie obowiązuje.

**Dlaczego nie dodać stałej do wszystkich wag?** Gdy dodamy `c = 5`, koszt bezpośredni stanie się 7, a koszt przez C będzie wynosił `10 + 1 = 11`. Zmieniliśmy optymalną ścieżkę. Ogólnie dla ścieżki P z k krawędziami:

$$w'(P) = w(P) + kc$$

Ścieżki o różnej liczbie krawędzi dostają różne kary. Istnieje poprawne przeważanie krawędzi za pomocą potencjałów (algorytm Johnsona), ale zwykłe przesunięcie o stałą nie wystarcza.

### Złożoność

- Czas: **O(V + E log(E + 1))** dla lazy heap; standardowo **O((V + E) log V)** w grafie prostym, dla V ≥ 2.
- Pamięć: **O(V + E)** — słownik odległości oraz kopiec z możliwymi duplikatami.
- Wariant bez kopca, liniowo wybierający najmniejsze `d[u]`: O(V² + E), czyli O(V²) w grafie prostym. Może być konkurencyjny dla gęstych grafów.

### Kiedy używać?

- Trasy, routing, minimalny koszt lub czas dotarcia przy nieujemnych wagach.
- Najkrótsza ścieżka w grafie stanów, gdzie ruchy mają różne nieujemne koszty.
- Gdy potrzebujemy odległości od jednego źródła, a nie wszystkich par.

Przykładowe zadania LeetCode: 743 Network Delay Time, 1631 Path With Minimum Effort (wariant z inną relaksacją).

### Typowe pułapki

- Nie kończ po dodaniu `end` do kopca. Zakończenie jest poprawne po jego pobraniu z aktualnym kosztem.
- Nie oznaczaj wierzchołka jako ostatecznie odwiedzonego przy pierwszym `heappush()`.
- `heapq` nie ma operacji decrease-key — dodaj poprawiony wpis i pomijaj nieaktualne.
- Dijkstra nie ma ogólnej gwarancji poprawności dla ujemnych wag, nawet bez ujemnego cyklu.
- Dla dowolnych, nieporównywalnych typów wierzchołków dodaj licznik rozstrzygający remisy w krotkach kopca. Nasze etykiety typu `str` można porównywać bez tego.

> Do zapamiętania: **Dijkstra = min-heap + relaksacja kosztu całej ścieżki + nieujemne wagi.**

---

## 4. Bellman–Ford

**Plik:** `graphs/shortest_path/bellman_ford.py`  
**Problem:** Single-Source Shortest Path  
**Paradygmat:** dynamic programming / iteracyjna relaksacja  
**Struktura danych:** słownik odległości, lista krawędzi lub lista sąsiedztwa.

### Intuicja

Nie wybieramy zachłannie najtańszego wierzchołka. Zamiast tego relaksujemy wszystkie krawędzie w kolejnych rundach.

Po `k` pełnych rundach algorytm uwzględnia co najmniej wszystkie ścieżki o maksymalnie `k` krawędziach (aktualizacja in-place może propagować informacje jeszcze szybciej). Bez osiągalnych ujemnych cykli istnieje najkrótsza ścieżka prosta o najwyżej V−1 krawędziach.

### Pseudokod

```text
BELLMAN_FORD(G, start):
    d[v] = INFINITY for every v
    d[start] = 0

    repeat V - 1 times:
        changed = FALSE

        for each directed arc (u, v, w):
            if d[u] + w < d[v]:
                d[v] = d[u] + w
                parent[v] = u
                changed = TRUE

        if not changed:
            break

    for each directed arc (u, v, w):
        if d[u] + w < d[v]:
            report NEGATIVE_CYCLE

    return d
```

W naszym `Graph` iteracja po wszystkich `graph.adj[u]` uwzględnia oba kierunki grafu nieskierowanego. Jeżeli używamy `graph.edges`, musimy w takim grafie relaksować każdą krawędź w obu kierunkach.

### Wykrywanie ujemnego cyklu

Dodatkowa runda po V−1 iteracjach sprawdza, czy da się jeszcze poprawić jakąkolwiek odległość. Jeśli tak, ze źródła osiągalny jest cykl o ujemnej sumie wag.

```text
A -> B  (2)
A -> C  (5)
C -> B (-4)
B -> D  (3)
```

Najkrótsza odległość od A do D = `5 - 4 + 3 = 4`.

Dodanie `B -> C (1)` tworzy cykl B → C → B o koszcie −3. Można okrążać go dowolnie wiele razy, dlatego koszt dotarcia do wierzchołków osiągalnych z cyklu jest nieograniczony od dołu (−∞).

Ważne: cykl nieosiągalny ze źródła nie jest wykrywany przez standardowy SSSP. Ujemny cykl osiągalny ze źródła nie musi też wpływać na konkretny cel, jeśli z cyklu nie ma ścieżki do celu. Nasza prosta implementacja zgłasza każdy osiągalny cykl i nie rozróżnia tych przypadków.

### Złożoność

- Czas: **O(VE)** dla głównych rund relaksacji w klasycznej implementacji iterującej bezpośrednio po krawędziach; dokładniej O(V + VE) łącznie z inicjalizacją.
- Nasz wariant z zewnętrzną pętlą po `graph.vertices` w każdej rundzie: **O(V(V + E))**. Dla spójnych grafów nieskierowanych i ogólnie gdy E = Ω(V), redukuje się to do O(VE).
- Pamięć: **O(V)**, zakładając korzystanie z istniejących krawędzi wejścia.
- Early stopping przy braku zmian może znacząco skrócić obliczenia, ale nie zmienia worst case.

### Kiedy używać?

- Najkrótsze ścieżki od jednego źródła z możliwymi ujemnymi wagami.
- Detekcja osiągalnych ujemnych cykli.
- Problemy z limitem liczby krawędzi/przesiadek — z osobną kopią odległości na każdą rundę.
- Detekcja potencjalnego arbitrażu walutowego: po transformacji kursów `w = -log(rate)` ujemny cykl odpowiada iloczynowi kursów większemu od 1. W praktyce trzeba uwzględnić koszty transakcyjne i wykonalność.

Przykładowe zadanie LeetCode: 787 Cheapest Flights Within K Stops (wariant z ograniczeniem liczby krawędzi i snapshotem poprzedniej rundy).

### Typowe pułapki

- Nie pomijaj ostatniego sprawdzenia ujemnego cyklu.
- W grafie nieskierowanym ujemna krawędź pozwala wracać tam i z powrotem, tworząc ujemny zamknięty spacer. Zwykły problem shortest paths dopuszczający powtórzenia nie ma wtedy skończonego minimum dla dotkniętych par.
- Przy `float('inf')` dodanie skończonej wagi daje nadal `inf`. Przy sztucznej, skończonej wartości INF trzeba uważać na relaksację z nieosiągalnego wierzchołka.
- Jeżeli zadanie ogranicza liczbę krawędzi, relaksacja in-place może użyć więcej krawędzi w jednej rundzie. Wtedy czytaj z poprzedniej kopii tablicy, a zapisuj do nowej.

> Do zapamiętania: **Bellman–Ford = V−1 rund relaksacji wszystkich krawędzi + dodatkowa runda na negative cycle.**

---

## 5. Union-Find (DSU)

**Plik:** `graphs/mst/union_find.py`  
**Pełna nazwa:** Disjoint Set Union  
**Typ:** struktura danych, nie algorytm przeszukiwania grafu.

### Intuicja

Przechowujemy rozłączne zbiory elementów jako las drzew. Każdy element wskazuje na rodzica, a korzeń jest reprezentantem całego zbioru. Na początku każdy element jest osobnym zbiorem.

Dwie podstawowe operacje:

- `find(x)` — znajdź reprezentanta zbioru elementu x.
- `union(x, y)` — połącz dwa zbiory, jeśli ich reprezentanci są różni.

Jeśli `find(x) == find(y)`, elementy należą do tego samego zbioru.

### Optymalizacja 1: Path compression

Podczas `find()` przepinamy wszystkie wierzchołki na odwiedzanej ścieżce bezpośrednio do korzenia.

```text
Przed find(D):  D -> C -> B -> A (root)
Po find(D):     D -> A, C -> A, B -> A
```

### Optymalizacja 2: Union by size / rank

W `union()` podpinamy mniejsze drzewo pod większe (size) albo drzewo o niższej randze pod to o wyższej randze (rank). W ten sposób zapobiegamy tworzeniu wysokich łańcuchów.

`size` to liczba elementów w zbiorze. `rank` jest miarą wysokości/jej ograniczenia, a po kompresji ścieżki nie musi być rzeczywistą wysokością. Nie trzeba stosować jednocześnie size i rank — wybieramy jedną z metod.

### Pseudokod

```text
MAKE_SET(vertices):
    for each v:
        parent[v] = v
        size[v] = 1

FIND(x):
    if parent[x] != x:
        parent[x] = FIND(parent[x])
    return parent[x]

UNION(x, y):
    rx = FIND(x)
    ry = FIND(y)

    if rx == ry:
        return FALSE

    if size[rx] < size[ry]:
        swap(rx, ry)

    parent[ry] = rx
    size[rx] += size[ry]
    return TRUE
```

Zwracanie `True/False` z `union()` jest wygodne, ale nie jest wymagane. W naszej pierwotnej implementacji Kruskala oddzielnie wywołujemy `find()` przed `union()`.

### Złożoność

- Inicjalizacja: **O(V)**.
- Bez optymalizacji pojedyncze `find`/`union`: O(V) worst case.
- Union by size/rank bez path compression: O(log V) worst case.
- Obie optymalizacje: **O(α(V)) amortyzowane na operację**; nie oznacza to O(1) worst case dla pojedynczej operacji.
- Pamięć: **O(V)**.

Jeśli pozostawimy wyłącznie path compression z pierwszej wersji kodu, nie możemy przypisywać tej implementacji gwarancji O(α(V)). Do niej potrzebujemy również union by size/rank (lub odpowiedniego równoważnego sposobu łączenia).

### Kiedy używać?

- Kruskal i szybkie wykrywanie, czy dodanie krawędzi w grafie nieskierowanym utworzy cykl.
- Dynamiczna spójność przy dodawaniu krawędzi.
- Liczenie komponentów, grupowanie rekordów o wspólnych identyfikatorach.
- Problemy typu „czy x i y należą do tej samej grupy?”.

Przykładowe zadania LeetCode: 547 Number of Provinces, 684 Redundant Connection, 721 Accounts Merge.

### Typowe pułapki

- Łącz **korzenie**, nie dowolne wierzchołki.
- Przy `union(x, y)` dla elementów w tym samym zbiorze nie zwiększaj `size`.
- Rozmiar jest wiarygodny dla korzenia — używaj `size[find(x)]`.
- DSU nie obsługuje efektywnie dowolnego usuwania krawędzi ani odtwarzania rzeczywistej ścieżki między elementami.
- Rekurencyjne `find()` bez union by size/rank może dostać bardzo głębokie drzewo i przekroczyć limit rekurencji Pythona.

> Do zapamiętania: **DSU = reprezentanci zbiorów + find/union + kompresja ścieżek.**

---

## 6. Kruskal

**Plik:** `graphs/mst/kruskal.py`  
**Problem:** Minimum Spanning Tree (MST)  
**Paradygmat:** greedy  
**Struktura danych:** posortowana lista krawędzi i Union-Find.

### Co to jest MST?

Drzewo rozpinające grafu nieskierowanego i spójnego to podgraf, który zawiera wszystkie wierzchołki, jest spójny i nie ma cykli. Ma dokładnie V−1 krawędzi.

Minimum Spanning Tree jest takim drzewem o najmniejszej możliwej sumie wag. Nie musi być unikalne, jeśli istnieją remisy wag. Nie jest tym samym co drzewo najkrótszych ścieżek z Dijkstry: MST minimalizuje koszt całej infrastruktury, a Dijkstra odległości od wybranego źródła.

### Intuicja

Zaczynamy od V osobnych komponentów. Rozpatrujemy krawędzie od najtańszej do najdroższej. Dodajemy krawędź wtedy i tylko wtedy, gdy łączy dwa różne komponenty. Union-Find pozwala to sprawdzić bez uruchamiania BFS/DFS.

### Pseudokod

```text
KRUSKAL(G):
    uf = UNION_FIND(G.vertices)
    edges = SORT(G.edges, key = weight)
    mst = []
    cost = 0

    for each (u, v, w) in edges:
        if uf.FIND(u) != uf.FIND(v):
            uf.UNION(u, v)
            mst.append((u, v, w))
            cost += w

            if len(mst) == V - 1:
                break

    return mst, cost
```

### Dlaczego działa?

Własność przekroju (*cut property*): jeśli rozdzielimy wierzchołki na dwa zbiory przekrojem respektującym dotychczasowe krawędzie MST, najlżejsza krawędź przecinająca ten przekrój jest bezpiecznym wyborem — istnieje MST zawierające dotychczasowe krawędzie oraz tę krawędź. Kruskal wybiera właśnie takie krawędzie, łącząc komponenty.

### Przykład

| Krawędź | Waga | Decyzja | Koszt |
|---|---:|---|---:|
| B–C | 1 | Dodaj | 1 |
| A–C | 2 | Dodaj | 3 |
| D–E | 2 | Dodaj | 5 |
| E–F | 3 | Dodaj | 8 |
| A–B | 4 | Pomiń (cykl) | 8 |
| B–D | 5 | Dodaj | 13 |

Po dodaniu pięciu krawędzi dla sześciu wierzchołków możemy zakończyć algorytm.

### Złożoność

- Sortowanie: O(E log E).
- Union-Find: O(E α(V)) amortyzowane przy obu optymalizacjach, plus O(V) inicjalizacji.
- Całość: **O(V + E log(E + 1))**; standardowo **O(E log E)** dla spójnego grafu z co najmniej dwiema krawędziami, czyli także O(E log V) dla grafu prostego.
- Pamięć: **O(V + E)** w naszej wersji z `sorted()` tworzącym osobną listę oraz DSU i wynikiem MST.

### Kiedy używać?

- Minimalny koszt połączenia wszystkich lokalizacji (kable, drogi, sieci).
- Rzadkie grafy, szczególnie gdy krawędzie są już podane jako lista.
- Single-linkage clustering (usuwanie najdroższych krawędzi MST).
- Gdy chcemy minimalnego lasu rozpinającego w grafie niespójnym.

Przykładowe zadanie LeetCode: 1584 Min Cost to Connect All Points (możliwy także Prim).

### Typowe pułapki

- Używaj `graph.edges`, nie listy krawędzi z obu kierunków, żeby nie wykonywać niepotrzebnej pracy.
- MST dotyczy grafów nieskierowanych. Dla skierowanych istnieje inny problem — minimum spanning arborescence.
- Ujemne wagi są dozwolone. Nie szukamy tu najkrótszych spacerów, więc nie ma problemu ujemnych cykli znanego z SSSP.
- Jeśli graf jest niespójny, wynik jest minimalnym lasem rozpinającym. Jeśli wymagamy MST, sprawdź liczbę krawędzi wyniku (`V−1` dla V > 0).
- `sorted()` już zwraca listę — `list(sorted(...))` jest zbędne.

> Do zapamiętania: **Kruskal = sortowanie wszystkich krawędzi + DSU + dodawanie bez cykli.**

---

## 7. Prim

**Plik:** `graphs/mst/prim.py`  
**Problem:** Minimum Spanning Tree  
**Paradygmat:** greedy  
**Struktura danych:** min-heap i `visited`.

### Intuicja

Zaczynamy od dowolnego wierzchołka. W każdym kroku dołączamy najtańszą krawędź łączącą aktualnie budowane drzewo z wierzchołkiem spoza niego.

W przeciwieństwie do Kruskala przez cały czas rozbudowujemy **jedno** drzewo. W przeciwieństwie do Dijkstry nie sumujemy kosztu dotarcia od źródła w kluczu kopca.

### Pseudokod (lazy Prim)

```text
PRIM(G, start):
    visited = empty set
    pq = MIN_HEAP((0, start, NONE))
    mst = []
    cost = 0

    while pq is not empty:
        weight, u, parent = pq.pop_min()

        if u in visited:
            continue

        visited.add(u)

        if parent is not NONE:
            mst.append((parent, u, weight))
            cost += weight

        for each (v, w) in G.adj[u]:
            if v not in visited:
                pq.push((w, v, u))

    return mst, cost
```

Sztuczny wpis `(0, start, None)` pozwala uruchomić algorytm. Nie reprezentuje prawdziwej krawędzi, więc nie dodajemy go do MST. `parent` w kopcu umożliwia zwrócenie rzeczywistych krawędzi, a nie tylko kosztu.

### Dlaczego działa?

Zbiór `visited` i jego dopełnienie tworzą przekrój. Najtańsza krawędź przecinająca ten przekrój jest bezpieczna na mocy cut property. Kopiec pozwala efektywnie znaleźć taką krawędź. Wpisy prowadzące do już odwiedzonych wierzchołków pomijamy.

### Przykład

| Krok | Wybrana krawędź | Koszt krawędzi | Łączny koszt |
|---:|---|---:|---:|
| 1 | Start w A | 0 | 0 |
| 2 | A–C | 2 | 2 |
| 3 | C–B | 1 | 3 |
| 4 | B–D | 5 | 8 |
| 5 | D–E | 2 | 10 |
| 6 | E–F | 3 | 13 |

### Złożoność

- Czas: **O(E log(E + 1) + 1)** dla osiągalnego komponentu w naszej wersji lazy heap; standardowo **O(E log V)** w spójnym grafie prostym dla V ≥ 2.
- Pamięć: **O(V + E)** — kopiec może zawierać do O(E) wpisów, a `visited` i MST mają O(V) elementów.
- Wariant eager Prim z indeksowanym kopcem: O((V + E) log V), O(V) pamięci pomocniczej.
- Wariant bez kopca z tablicą najlepszych wag i liniowym wyborem następnego wierzchołka: O(V² + E), czyli O(V²) w grafie prostym. Szczególnie przydatny dla gęstych grafów i grafów kompletnych generowanych w locie.

### Kiedy używać?

- MST, zwłaszcza gdy mamy już listę sąsiedztwa.
- Gęsty graf, dla którego nie chcemy materializować i sortować wszystkich krawędzi.
- Minimalny koszt połączenia punktów — np. graf kompletny z Manhattan distance liczoną na żądanie (LeetCode 1584).

### Prim vs Dijkstra — najważniejsza różnica w kodzie

```python
# Dijkstra: priorytet = całkowity koszt ścieżki od źródła
candidate = dist + weight

# Prim: priorytet = koszt pojedynczej krawędzi
candidate = weight
```

Oba algorytmy mogą używać niemal identycznej pętli z `heapq`, ale optymalizują inne funkcje celu.

### Typowe pułapki

- Nie sumuj poprzedniego kosztu ścieżki w priorytecie kopca.
- Oznaczaj wierzchołek przy pobraniu z kopca, nie przy jego pierwszym dodaniu.
- Nie licz sztucznego wpisu startowego jako krawędzi MST.
- Graf niespójny: standardowa wersja od `start` obejmie tylko jego komponent. Aby otrzymać minimalny las, uruchom ją dla wszystkich jeszcze nieodwiedzonych komponentów.
- Ujemne wagi są dozwolone. Prim nie jest Dijkstrą.

> Do zapamiętania: **Prim = min-heap najtańszych krawędzi wychodzących z aktualnego drzewa.**

---

## 8. Ford–Fulkerson

**Plik:** `graphs/max_flow/ford_fulkerson.py`  
**Problem:** Maximum Flow  
**Metoda:** augmenting paths (ścieżki powiększające)  
**Struktura danych:** graf residualny i DFS (w naszej wersji).

### Definicja problemu

Mamy graf skierowany z nieujemnymi przepustowościami, źródłem `S` (*source*) i ujściem `T` (*sink*), gdzie S ≠ T. Chcemy przesłać maksymalną liczbę jednostek z S do T.

Warunki:

1. Capacity constraint: $0 \le f(u,v) \le c(u,v)$ dla każdej oryginalnej krawędzi.
2. Flow conservation: dla każdego pośredniego wierzchołka suma przepływu wchodzącego równa się sumie wychodzącego.
3. Wartość przepływu to netto wypływ ze źródła, równy netto wpływowi do ujścia.

### Przykład

```mermaid
graph LR
    S -->|5| A
    S -->|3| B
    A -->|2| B
    A -->|3| T
    B -->|4| T
```

Górne ograniczenie: minimum z łącznej przepustowości wychodzącej z S i wchodzącej do T, czyli `min(8, 7) = 7`.

Jeden możliwy rozkład przepływu:

| Ścieżka | Przepływ |
|---|---:|
| S → A → T | 3 |
| S → B → T | 3 |
| S → A → B → T | 1 |
| **Suma** | **7** |

Osiągnęliśmy górne ograniczenie, więc wiemy, że wynik jest maksymalny.

### Graf residualny (residual graph)

Graf residualny opisuje, ile przepływu możemy **jeszcze przesłać albo cofnąć**. Dla pojedynczej oryginalnej krawędzi u → v o przepustowości c, bez osobnej krawędzi przeciwnej, po przesłaniu f jednostek mamy:

- residual capacity u → v = c − f,
- residual capacity v → u = f.

Przykład: capacity(S,A) = 5, flow(S,A) = 3. W grafie residualnym S → A ma 2, a A → S ma 3. Druga krawędź nie oznacza nowego fizycznego połączenia — pozwala anulować wcześniejszy przepływ.

W naszym Pythonie najwygodniejsza reprezentacja:

```python
residual = {
    "S": {"A": 5, "B": 3},
    "A": {"S": 0, "B": 2, "T": 3},
    "B": {"S": 0, "A": 0, "T": 4},
    "T": {"A": 0, "B": 0},
}
```

Budowanie dla ogólnego skierowanego grafu (także z równoległymi i przeciwnie skierowanymi krawędziami):

```python
from collections import defaultdict

residual = defaultdict(lambda: defaultdict(int))

for u, v, capacity in graph.edges:
    residual[u][v] += capacity
    residual[v].setdefault(u, 0)
```

Sumujemy przepustowości równoległe i nie nadpisujemy istniejącej przepustowości przeciwnej zerem. Przy rzeczywistych krawędziach w obie strony ta reprezentacja agreguje zdolność do przesłania i cofnięcia przepływu; poprawnie oblicza wartość maksymalnego przepływu, ale nie rozróżnia przepływów na każdej z równoległych krawędzi osobno. Do tego potrzebna jest np. reprezentacja z obiektami krawędzi i indeksami krawędzi odwrotnych.

### Dlaczego potrzebujemy krawędzi odwrotnych?

Rozważmy osobny graf, w którym każda poniższa krawędź ma capacity = 1:

```mermaid
graph LR
    S --> A
    S --> B
    A --> B
    A --> T
    B --> T
```

Załóżmy, że najpierw wybraliśmy ścieżkę S → A → B → T i przesłaliśmy 1. Bez możliwości cofania przepływu nie znajdziemy kolejnej ścieżki: S → A oraz B → T są już zajęte.

W residual graph powstaje jednak krawędź B → A o przepustowości 1. Możemy teraz przesłać kolejną jednostkę ścieżką S → B → A → T. Przejście B → A anuluje wcześniejszy przepływ A → B, a końcowy przepływ biegnie dwiema ścieżkami S → A → T i S → B → T. Wynik wynosi 2, nie 1.

### Pseudokod

```text
FORD_FULKERSON(G, source, sink):
    residual = BUILD_RESIDUAL_GRAPH(G)
    max_flow = 0

    while TRUE:
        parent = empty map
        if not DFS_PATH(residual, source, sink, parent):
            break

        bottleneck = INFINITY
        v = sink
        while v != source:
            u = parent[v]
            bottleneck = min(bottleneck, residual[u][v])
            v = u

        v = sink
        while v != source:
            u = parent[v]
            residual[u][v] -= bottleneck
            residual[v][u] += bottleneck
            v = u

        max_flow += bottleneck

    return max_flow
```

DFS wyszukuje dowolną ścieżkę S → T, przechodząc tylko po krawędziach o dodatniej przepustowości residualnej. Zapisuje `parent[v] = u` przy odkryciu v, aby można było odtworzyć ścieżkę. Oznaczenie źródła jako odwiedzonego już na początku zapobiega cofnięciu do niego w trakcie wyszukiwania.

Bottleneck to najmniejsza przepustowość residualna na znalezionej ścieżce. W każdej augmentacji jest dodatni.

### Dlaczego działa? Max-flow min-cut theorem

Przekrój (s, t) dzieli wierzchołki na zbiory X i Y, gdzie S należy do X, a T do Y. Przepustowość przekroju to suma oryginalnych przepustowości krawędzi od X do Y.

Każdy poprawny przepływ jest ograniczony przepustowością dowolnego takiego przekroju. Jeżeli nie istnieje już ścieżka S → T w grafie residualnym, wybieramy X jako zbiór wierzchołków osiągalnych z S w tym grafie. Otrzymujemy przekrój, którego przepustowość jest równa wartości skonstruowanego przepływu.

**Maksymalny przepływ = minimalna przepustowość przekroju.** To daje certyfikat optymalności, nie tylko heurystykę.

### Złożoność

- Dla całkowitych przepustowości każda augmentacja zwiększa przepływ co najmniej o 1, więc jest ich najwyżej F.
- Standardowy czas: **O(EF)** dla F > 0, przy liniowym wyszukiwaniu ścieżek w residual graph (istotny komponent ma O(E) wierzchołków).
- Dokładniej dla naszej wersji z leniwą inicjalizacją: O(E + (E + 1)(F + 1)), uwzględniając ostatnie nieudane wyszukiwanie i budowę grafu. Można też podać ogólne O((V + E)(F + 1)).
- Pamięć: **O(V + E)** — graf residualny, stos, `visited`, `parent`.
- Zależność od liczbowej wartości F oznacza czas pseudowielomianowy, a nie wielomianowy względem bitowej długości wejścia.
- Przy całkowitych przepustowościach algorytm kończy się. Dla wymiernych można teoretycznie sprowadzić je do całkowitych przez wspólny mianownik. Dla dowolnych niewymiernych przepustowości i dowolnego wyboru ścieżek zakończenie ani zbieżność do maksimum nie są ogólnie gwarantowane.

### Kiedy używać?

- Maksymalny transport przez sieć z ograniczeniami przepustowości.
- Maksymalny matching w grafie dwudzielnym po redukcji do max flow.
- Przydzielanie osób do zadań, zasobów do odbiorców, planowanie przepustowości.
- Min-cut, podział sieci oraz modele z ograniczeniami pojemności.
- Nauka mechanizmu augmentacji, gdy przepustowości są małe i całkowite.

### Typowe pułapki

- Aktualizuj oba kierunki: `residual[u][v] -= bottleneck` oraz `residual[v][u] += bottleneck`.
- Nie przechodź przez krawędzie o zerowej residual capacity.
- W każdej iteracji wyszukiwania potrzebujemy nowego `visited` i aktualnego `parent`.
- Pamiętaj o `v = u` przy odtwarzaniu ścieżki. Bez tego pętla nigdy się nie zakończy.
- `defaultdict(defaultdict(int))` jest błędne — fabryka domyślnej wartości musi być wywoływalna, np. `lambda: defaultdict(int)`.
- Nie myl sumy przepustowości na ścieżce z bottleneckiem (minimum).
- Zakładamy S ≠ T oraz nieujemne przepustowości. Dla wartości zmiennoprzecinkowych dodatkowo trzeba uważać na błędy numeryczne.

### Czy można użyć binary search na wyniku?

Tak, wykonalność przepływu jest monotoniczna: jeśli da się przesłać x jednostek, da się przesłać także mniej. Zakres poszukiwań to od 0 do minimum z sumy przepustowości wychodzących ze źródła i wchodzących do ujścia. Dla całkowitych capacity można wykonać binary search, ale sprawdzenie `feasible(x)` samo wymaga znalezienia przepływu — zwykle nie ma sensu od nowa rozwiązywać max flow przy każdym kroku.

Pokrewna technika: *capacity scaling*. Zaczynamy od dużego progu Δ (potęgi dwójki), korzystamy tylko z krawędzi residualnych o przepustowości co najmniej Δ, a po wyczerpaniu takich ścieżek zmniejszamy Δ o połowę. Klasyczny wariant dla całkowitych przepustowości ma czas O(E² log(U + 1)), gdzie U to maksymalna przepustowość pojedynczej krawędzi (po agregacji, jeśli ją stosujemy).

> Do zapamiętania: **Ford–Fulkerson = dowolna ścieżka powiększająca + bottleneck + aktualizacja obu kierunków residual graph.**

---

## 9. Edmonds–Karp

**Plik:** `graphs/max_flow/edmonds_karp.py`  
**Problem:** Maximum Flow  
**Metoda:** szczególny przypadek Forda–Fulkersona  
**Struktura danych:** graf residualny i kolejka BFS (`deque`).

### Intuicja

Ford–Fulkerson nie narzuca sposobu wyboru ścieżek powiększających. Edmonds–Karp wybiera za każdym razem ścieżkę z najmniejszą liczbą krawędzi w grafie residualnym, korzystając z BFS.

Nie szukamy ścieżki o największym bottlenecku ani najmniejszej sumie wag. Minimalizujemy **liczbę krawędzi**. Pozostałe kroki algorytmu pozostają identyczne.

### Pseudokod BFS dla residual graph

```text
BFS_PATH(residual, source, sink, parent):
    visited = {source}
    queue = FIFO_QUEUE(source)

    while queue is not empty:
        u = queue.pop_front()

        for each (v, capacity) in residual[u]:
            if v not in visited and capacity > 0:
                visited.add(v)
                parent[v] = u

                if v == sink:
                    return TRUE

                queue.push_back(v)

    return FALSE
```

W pseudokodzie Forda–Fulkersona wystarczy zastąpić `DFS_PATH` przez `BFS_PATH`. W naszej implementacji można nawet wydzielić wspólną funkcję max flow, przyjmującą sposób wyszukiwania ścieżki jako argument.

### Dlaczego BFS poprawia gwarancje złożoności?

Po każdej augmentacji najkrótsze odległości w grafie residualnym od źródła (mierzone liczbą krawędzi) nie maleją. Na każdej ścieżce co najmniej jedna krawędź staje się nasycona. Zanim ta sama skierowana krawędź ponownie stanie się krytyczna, musi zostać odblokowana przepływem w odwrotnym kierunku, co zwiększa odpowiednie odległości BFS o co najmniej dwa. Dlatego każda krawędź może być krytyczna najwyżej O(V) razy.

Liczba augmentacji jest więc O(VE), niezależnie od liczbowej wartości przepustowości. Nie zakładamy, że BFS zawsze będzie w praktyce szybszy od DFS — gwarantujemy lepsze ograniczenie worst case względem rozmiaru wejścia.

### Złożoność

- BFS w residual graph: O(V + E), a na istotnej części grafu z krawędziami O(E) przy leniwym inicjalizowaniu `visited`/`parent`.
- Liczba augmentacji: O(VE).
- Standardowy czas: **O(VE²)**, z dodatkowym kosztem inicjalizacji, jeśli jawnie tworzymy wpisy dla wszystkich izolowanych wierzchołków.
- Pamięć: **O(V + E)**.
- Gwarantowana wielomianowa liczba operacji także dla rzeczywistych przepustowości w modelu dokładnej arytmetyki.

### Kiedy używać?

- Ten sam zakres problemów co Ford–Fulkerson, ale gdy zależy nam na wielomianowej gwarancji niezależnej od wartości przepustowości.
- Małe i średnie instancje max flow, kiedy liczy się prostota implementacji.
- Jako punkt wyjścia przed Dinikiem, push–relabel i min-cost max-flow.

Przykładowe zadania LeetCode związane z matchingiem/flow: 1820 Maximum Number of Accepted Invitations, 1947 Maximum Compatibility Score Sum (ten drugi problem jest ważonym przydziałem — zwykły max flow nie wystarcza do optymalizacji sumy punktów; można zastosować bitmask DP, algorytm węgierski lub min-cost flow).

### Typowe pułapki

- `list.pop(0)` przesuwa elementy listy. Zamiast tego używaj `deque.popleft()`.
- `visited` oznaczaj przy dodawaniu do kolejki — chcemy najkrótszej ścieżki BFS.
- Szukamy ścieżki w **aktualnym** residual graph, a nie oryginalnym grafie.
- Ford–Fulkerson i Edmonds–Karp mogą znaleźć różne rozkłady przepływu o identycznej maksymalnej wartości.

> Do zapamiętania: **Edmonds–Karp = Ford–Fulkerson z BFS zamiast dowolnego wyboru ścieżki.**

---

## 10. Floyd–Warshall

**Plik:** `graphs/shortest_path/floyd_warshall.py`  
**Problem:** All-Pairs Shortest Path (APSP)  
**Paradygmat:** dynamic programming  
**Struktura danych:** macierz odległości (w naszym kodzie słownik słowników).

### Intuicja

Dijkstra i Bellman–Ford zaczynają od jednego źródła. Floyd–Warshall jednocześnie oblicza odległości dla wszystkich uporządkowanych par wierzchołków `(i, j)`.

Dla każdej pary zadajemy pytanie: czy lepiej przejść z i do j przez pewien pośredni wierzchołek k?

$$d[i][j] \gets \min(d[i][j], d[i][k] + d[k][j])$$

To relaksacja **dwóch fragmentów ścieżki**, a nie pojedynczej krawędzi.

### Inicjalizacja

- `d[i][i] = 0` (pusta ścieżka).
- `d[i][j] = weight`, jeśli istnieje bezpośrednia krawędź (minimum dla równoległych krawędzi).
- Pozostałe pary: `d[i][j] = ∞`.
- Wagi krawędzi dodajemy przez `min(d[u][v], weight)`, aby uwzględnić m.in. ewentualne ujemne pętle własne.

### Pseudokod

```text
FLOYD_WARSHALL(G):
    for each i in G.vertices:
        for each j in G.vertices:
            d[i][j] = 0 if i == j else INFINITY

    for each u in G.vertices:
        for each (v, w) in G.adj[u]:
            d[u][v] = min(d[u][v], w)

    for each k in G.vertices:
        for each i in G.vertices:
            for each j in G.vertices:
                d[i][j] = min(d[i][j], d[i][k] + d[k][j])

    for each i in G.vertices:
        if d[i][i] < 0:
            report NEGATIVE_CYCLE

    return d
```

### Dlaczego `k` musi być w zewnętrznej pętli?

Niech $D^{(k)}[i][j]$ oznacza najkrótszą odległość od i do j z możliwością użycia jako wierzchołków pośrednich tylko pierwszych k wierzchołków w ustalonej kolejności.

Są dwie możliwości: optymalna ścieżka nie używa nowego wierzchołka k albo przez niego przechodzi. Bez ujemnych cykli istnieje optymalna ścieżka prosta, więc wystarczy rozważyć jego pojedyncze użycie:

$$D^{(k)}[i][j] = \min\left(D^{(k-1)}[i][j], D^{(k-1)}[i][k]+D^{(k-1)}[k][j]\right)$$

Po V rundach wszystkie wierzchołki są dopuszczalne jako pośrednie. Można aktualizować jedną macierz in-place: bez ujemnych cykli `d[k][k] = 0`, więc odległości do i od k nie zmieniają się w trakcie jego rundy. Pętle i oraz j można zamienić miejscami, ale k musi pozostać na zewnątrz w standardowej implementacji.

### Przykład

```mermaid
graph LR
    A -->|1| B
    A -->|4| C
    B -->|2| C
    B -->|5| D
    C -->|1| D
```

Macierz początkowa:

| Z / do | A | B | C | D |
|---|---:|---:|---:|---:|
| A | 0 | 1 | 4 | ∞ |
| B | ∞ | 0 | 2 | 5 |
| C | ∞ | ∞ | 0 | 1 |
| D | ∞ | ∞ | ∞ | 0 |

Gdy k = B, poprawiamy A → C z 4 na 3, a A → D z ∞ na 6. Gdy k = C, poprawiamy B → D z 5 na 3 i A → D z 6 na 4.

Macierz końcowa:

| Z / do | A | B | C | D |
|---|---:|---:|---:|---:|
| A | 0 | 1 | 3 | 4 |
| B | ∞ | 0 | 2 | 3 |
| C | ∞ | ∞ | 0 | 1 |
| D | ∞ | ∞ | ∞ | 0 |

### Ujemne cykle

Po zakończeniu algorytmu istnienie dowolnego i, dla którego `d[i][i] < 0`, oznacza ujemny cykl. Floyd–Warshall może wykryć go w dowolnym komponencie grafu, w przeciwieństwie do Bellmana–Forda uruchamianego z jednego źródła.

Nasza implementacja zgłasza wyjątek, gdy znajdzie dowolny ujemny cykl. W bardziej rozbudowanej wersji można oznaczyć jako −∞ tylko te pary `(i, j)`, dla których istnieje k z ujemną przekątną, do którego i może dotrzeć i z którego można dotrzeć do j. Pozostałe pary zachowują poprawne odległości.

### Złożoność

- Czas: **O(V³ + E)**, standardowo **O(V³)** w grafie prostym.
- Pamięć: **O(V²)** — macierz odległości. Nie trzeba przechowywać osobnej macierzy dla każdego k.
- Każde zapytanie o już obliczoną odległość: O(1) przy tablicy lub średnio O(1) przy słownikach.

### Kiedy używać?

- Potrzebujemy odległości między wszystkimi parami wierzchołków, a graf jest stosunkowo mały.
- Gęste grafy oraz wiele zapytań o najkrótszą ścieżkę między różnymi parami.
- Ujemne wagi, o ile nie ma ujemnych cykli wpływających na daną parę.
- Transitive closure (wariant Warshalla z operacjami OR oraz AND zamiast min i dodawania).

Przykładowe zadania LeetCode: 1334 Find the City With the Smallest Number of Neighbors at a Threshold Distance, 2976 Minimum Cost to Convert String I.

### Typowe pułapki

- Nie zapomnij wypełnić macierzy wagami istniejących krawędzi — same 0 i ∞ pozostaną niezmienione.
- Nie zmieniaj kolejności pętli tak, aby k przestało być najbardziej zewnętrzne.
- Dla grafu nieskierowanego uwzględnij oba kierunki (nasze `graph.adj` już to zapewnia).
- Macierz `d` daje odległości, nie ścieżki. Aby odtwarzać ścieżki, przechowuj dodatkowo macierz `next`, inicjalizując `next[u][v] = v` dla krawędzi i aktualizując `next[i][j] = next[i][k]` przy ścisłej poprawie odległości. Nie odtwarzaj ścieżek dotkniętych ujemnymi cyklami.
- O(V³) szybko staje się kosztowne: dla V = 1000 to miliard iteracji, co w czystym Pythonie jest bardzo drogie.

> Do zapamiętania: **Floyd–Warshall = macierz odległości + trzy pętle (k, i, j) + DP przez pośredni wierzchołek.**

---

## 11. Tabela porównawcza

| Algorytm | Czas (standardowy) | Pamięć pomocnicza z wynikiem | Problem | Główna struktura |
|---|---:|---:|---|---|
| BFS | O(V + E) | O(V) | Traversal, unweighted SSSP | Queue |
| DFS rekurencyjny / z ramkami | O(V + E) | O(V) | Traversal, connectivity | Stack |
| DFS iteracyjny, lazy pop | O(V + E) | O(V + E) | Traversal | Stack |
| Dijkstra, lazy heap | O((V + E) log V) | O(V + E) | SSSP, w ≥ 0 | Min-heap |
| Bellman–Ford, edge list | O(VE) | O(V) | SSSP, w dowolne | Edge list, distances |
| Union-Find, obie optymalizacje | O(α(V)) amortyzowane / operacja | O(V) | Disjoint sets | Parent, size/rank |
| Kruskal | O(E log E) | O(V + E) | MST | Sorted edges + DSU |
| Prim, lazy heap | O(E log V) | O(V + E) | MST | Min-heap + visited |
| Ford–Fulkerson (DFS) | O(EF) | O(V + E) | Max flow | Residual graph + DFS |
| Edmonds–Karp | O(VE²) | O(V + E) | Max flow | Residual graph + BFS |
| Floyd–Warshall | O(V³) | O(V²) | APSP | Distance matrix |

**Założenia tabeli:** listy sąsiedztwa, grafy proste przy uproszczonych logarytmach kopcowych, spójność dla standardowych ograniczeń MST, całkowite przepustowości dla Forda–Fulkersona, typowe O(1) operacje na strukturach haszujących. Uwzględnienie inicjalizacji, izolowanych wierzchołków, E = 0 lub multigrafów może dawać dokładniejsze postaci opisane w odpowiednich sekcjach. Bellman–Ford w naszej wersji z pętlą po wierzchołkach ma O(V(V+E)), a nie bezwarunkowo O(VE).

### Najkrótsze ścieżki — porównanie

| Własność | BFS | Dijkstra | Bellman–Ford | Floyd–Warshall |
|---|---|---|---|---|
| Jedno źródło | Tak | Tak | Tak | Oblicza wszystkie |
| Wszystkie pary w jednym uruchomieniu | Nie | Nie | Nie | Tak |
| Ignorowanie wag | Tak | Nie | Nie | Nie |
| Ujemne wagi | Nie dotyczy | Brak gwarancji | Tak | Tak |
| Wykrywa ujemny cykl | Nie | Nie | Osiągalny ze źródła | W całym grafie |
| Wcześniejsze zakończenie po osiągnięciu celu | Tak | Tak, po aktualnym pop | Nie ogólnie | Nie dotyczy |

### MST — porównanie

| Własność | Kruskal | Prim |
|---|---|---|
| Co wybieramy? | Globalnie najtańszą krawędź łączącą różne komponenty | Najtańszą krawędź wychodzącą z aktualnego drzewa |
| Jak unikamy cykli? | Union-Find | Visited |
| Wynik w grafie niespójnym | Minimum spanning forest | MST komponentu źródła |
| Ujemne wagi | Tak | Tak |

### Maximum flow — porównanie

| Własność | Ford–Fulkerson (DFS) | Edmonds–Karp |
|---|---|---|
| Wybór ścieżki | Dowolna, np. DFS | Najkrótsza w liczbie krawędzi, BFS |
| Aktualizacja przepustowości | Identyczna | Identyczna |
| Zależność czasu od wartości F | Tak | Nie |
| Gwarancja wielomianowa względem V i E | Nie w ogólności | Tak |

---

## 12. Jak wybrać algorytm?

```text
Czy szukam ścieżki o minimalnym koszcie?
    TAK:
        Od jednego źródła / jednej pary:
            Graf nieważony lub jednakowe dodatnie wagi -> BFS
            Wagi nieujemne                         -> Dijkstra
            Możliwe ujemne wagi                   -> Bellman–Ford
        Od wszystkich do wszystkich:
            Mały / gęsty graf                     -> Floyd–Warshall
            Rzadki graf z nieujemnymi wagami       -> Dijkstra z każdego źródła
            Rzadki graf z ujemnymi wagami          -> rozważ Johnsona

Czy szukam najtańszego połączenia wszystkich wierzchołków?
    TAK, graf nieskierowany:
        Mam listę krawędzi, rzadki graf            -> Kruskal
        Mam listę sąsiedztwa lub gęsty graf        -> Prim

Czy tylko sprawdzam osiągalność, komponenty, strukturę grafu?
    TAK:
        Warstwy / minimalna liczba kroków          -> BFS
        Backtracking / cykle / topological sort   -> DFS
        Dynamiczne łączenie komponentów            -> Union-Find

Czy szukam maksymalnego przepływu między S i T?
    TAK:
        Prosta wersja, małe capacity              -> Ford–Fulkerson
        Gwarantowany czas wielomianowy             -> Edmonds–Karp
        Większe instancje                         -> rozważ Dinica
```

Dodatkowe przypadki warte zapamiętania (nieimplementowane podczas tej sesji):

- **0–1 BFS:** wagi wyłącznie 0 lub 1, `deque`, koszt O(V+E).
- **Shortest paths in a DAG:** sortowanie topologiczne i relaksacja, także dla ujemnych wag, O(V+E).
- **Topological sort:** Kahn (BFS z indegree) lub DFS z kolejnością zakończeń.
- **SCC:** Kosaraju / Tarjan — silnie spójne składowe grafu skierowanego.
- **Dinic:** szybsze w wielu zastosowaniach max flow, level graph + blocking flow.

### Kontekst praktyczny — przykłady z quant/dev

| Problem | Możliwe narzędzie | Zastrzeżenie |
|---|---|---|
| Najtańsze przejście pomiędzy stanami / węzłami sieci | Dijkstra | Koszt musi spełniać założenia algorytmu |
| Szukanie cyklu potencjalnego arbitrażu w sieci kursów | Bellman–Ford | Logarytmy kursów, rzeczywiste koszty, wykonalność |
| Szkielet sieci zależności instrumentów | MST | Potrzebna sensowna symetryczna miara odległości, nie dowolna korelacja w roli kosztu |
| Grupowanie powiązanych rekordów / komponentów | Union-Find | DSU samo nie wyznacza siły zależności |
| Alokacja zasobów z limitami przepustowości | Max flow | Przy kosztach lub zysku użyj odpowiedniego modelu min-cost flow lub innej optymalizacji |

W finansach i systemach tradingowych algorytm jest rozwiązaniem dopiero po poprawnym zdefiniowaniu grafu, wag, ograniczeń i funkcji celu.

---

## 13. Testy kontrolne

Poniższe wyniki służą do samodzielnego testowania implementacji. Dla funkcji, które obecnie drukują wynik zamiast go zwracać, można porównać tekst lub zmienić API tak, by oddzielić obliczenia od `print()`.

| Test | Oczekiwany wynik |
|---|---|
| BFS na wspólnym grafie od A | A B C D E F (kolejność dodawania z sekcji 0) |
| DFS rekurencyjny od A | A B C D E F |
| DFS z oznaczaniem przy push (nasza pierwotna wersja) | A C E F D B |
| Dijkstra od A do F | 13 |
| Bellman–Ford od A do F | 13 |
| Kruskal i Prim na wspólnym grafie | 5 krawędzi, koszt 13 |
| Prim bez krawędzi E–F | Koszt 16 |
| Bellman–Ford: A→B=2, A→C=5, C→B=−4, B→D=3 | A→D = 4 |
| Dodanie B→C=1 do poprzedniego grafu | Osiągalny negative cycle |
| Ford–Fulkerson i Edmonds–Karp z sekcji 8 | Max flow = 7 |
| Graf z capacity 1 i możliwością cofnięcia z sekcji 8 | Max flow = 2 |
| Floyd–Warshall z sekcji 10 | A→D = 4, D→A = ∞ |

### Edge cases do osobnych testów

- Pusty graf: zdefiniuj oczekiwane API; np. Floyd–Warshall zwraca `{}`, Kruskal `([], 0)`, a algorytmy wymagające źródła zgłaszają błąd, gdy źródła nie ma.
- Izolowany wierzchołek: BFS/DFS nie odkryją sąsiadów; odległości do innych są nieskończone.
- `start == end`: odległość 0, jeśli problem shortest paths nie jest dotknięty osiągalnym ujemnym cyklem; w max flow źródło i ujście powinny być różne.
- Wagi 0, ujemne wagi i ujemne cykle (tylko tam, gdzie algorytm je obsługuje).
- Równoległe krawędzie i krawędzie w obu kierunkach.
- Graf niespójny: różnica między drzewem a lasem rozpinającym; BFS/DFS od pojedynczego źródła.
- Brak ścieżki S→T: max flow = 0.
- Porównanie Dijkstry, Bellmana–Forda i Floyd–Warshalla na losowych grafach bez ujemnych wag.
- Porównanie kosztów Prim/Kruskal oraz przepływów Ford–Fulkerson/Edmonds–Karp na tych samych wejściach. Zestawy krawędzi lub rozkłady przepływu nie muszą być identyczne.

### Uruchamianie modułów w repozytorium

Z głównego katalogu (przy założeniu nazw plików z naszych implementacji):

```bash
uv run python -m graphs.traversal.bfs
uv run python -m graphs.traversal.dfs
uv run python -m graphs.shortest_path.dijkstra
uv run python -m graphs.shortest_path.bellman_ford
uv run python -m graphs.mst.kruskal
uv run python -m graphs.mst.prim
uv run python -m graphs.max_flow.ford_fulkerson
uv run python -m graphs.max_flow.edmonds_karp
uv run python -m graphs.shortest_path.floyd_warshall
```

---

## 14. Najważniejsze rzeczy do zapamiętania

1. **BFS:** kolejka FIFO. Oznacz `visited` przy enqueue. Najkrótsza liczba krawędzi.
2. **DFS:** stos LIFO lub rekurencja. Rozróżnij odkrycie wierzchołka od pełnego przetworzenia.
3. **Dijkstra:** min-heap z całkowitym kosztem od źródła. Nieujemne wagi. Pomijaj stare wpisy.
4. **Bellman–Ford:** relaksuj wszystkie skierowane krawędzie V−1 razy; ostatnia runda wykrywa ujemny cykl osiągalny ze źródła.
5. **Union-Find:** łącz korzenie, kompresuj ścieżki, używaj size lub rank.
6. **Kruskal:** sortuj wszystkie krawędzie, dodawaj je, jeśli łączą różne komponenty.
7. **Prim:** wybieraj najtańszą pojedynczą krawędź wychodzącą z drzewa, nie koszt ścieżki od źródła.
8. **Ford–Fulkerson:** szukaj augmenting path, oblicz bottleneck, aktualizuj forward i reverse residual capacity.
9. **Edmonds–Karp:** ten sam mechanizm przepływu, ale BFS daje gwarancję O(VE²).
10. **Floyd–Warshall:** zainicjalizuj macierz wagami, a potem trzy pętle w kolejności k, i, j.

### Trzy formuły, które warto umieć odtworzyć z pamięci

**Relaksacja krawędzi (Dijkstra, Bellman–Ford):**

$$d[v] \gets \min(d[v], d[u]+w(u,v))$$

**Aktualizacja residual graph (Ford–Fulkerson, Edmonds–Karp):**

$$r[u][v] \gets r[u][v]-\Delta,\qquad r[v][u] \gets r[v][u]+\Delta$$

**Relaksacja przez wierzchołek pośredni (Floyd–Warshall):**

$$d[i][j] \gets \min(d[i][j], d[i][k]+d[k][j])$$

---

*Cel: umieć rozpoznać problem, dobrać algorytm, uzasadnić jego poprawność i złożoność, a następnie samodzielnie zaimplementować go bez podglądania rozwiązania.*
