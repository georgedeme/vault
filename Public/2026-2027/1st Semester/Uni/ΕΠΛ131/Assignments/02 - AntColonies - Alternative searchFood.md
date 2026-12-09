---
publish: true
---
# 02 - AntColonies — Εναλλακτικές Προσεγγίσεις για τη `searchFood`

Εναλλακτικές υλοποιήσεις της `searchFood(int time)` για την κλάση `Ant` της [[01 - AntColonies]], χωρίς αλλαγές στη διεπαφή (API) των `Cell`, `CellGrid` και `Ant`.

> [!note] Τι αλλάζει σε σχέση με την [[01 - AntColonies]]
> Στην [[01 - AntColonies]], η `searchFood` χρησιμοποιεί δύο βοηθητικούς 2D πίνακες (`valid[4][2]`, `best[4][2]`) και 3 ξεχωριστά περάσματα για να βρει τα γειτονικά κελιά με τη μέγιστη μυρωδιά. Παρακάτω δίνονται **δύο** διαφορετικές προσεγγίσεις:
> 1. **Ενιαίο πέρασμα με τυχαία σειρά κατευθύνσεων (Fisher–Yates)** — ίδια ακριβώς συμπεριφορά (μέγιστη μυρωδιά με ισοπίθανη επίλυση ισοβαθμιών), αλλά πολύ πιο σύντομος κώδικας χωρίς 2D πίνακες.
> 2. **Σταθμισμένη τυχαία επιλογή (Roulette-Wheel)** — διαφορετική λογική κίνησης, όπου κάθε γειτονικό κελί επιλέγεται με πιθανότητα ανάλογη της μυρωδιάς του.

---

## Βοηθητική μέθοδος `moveTo`

Και οι δύο προσεγγίσεις αξιοποιούν μια κοινή `private` βοηθητική μέθοδο ώστε να μην επαναλαμβάνεται η ενημέρωση των κελιών και συντεταγμένων (μπορεί να χρησιμοποιηθεί και από τη `goBackNest`):

```java
private void moveTo(int nextX, int nextY) {
    terain.getCell(pos[0], pos[1]).removeAnt(id);
    previousX = pos[0];
    previousY = pos[1];
    pos[0] = nextX;
    pos[1] = nextY;
    terain.getCell(pos[0], pos[1]).addAnt(id);
}
```

---

## 1. Ενιαίο Πέρασμα με Ανακάτεμα Κατευθύνσεων (Single-Pass Shuffle)

Αντί να μαζεύουμε πρώτα τα έγκυρα κελιά, μετά να βρίσκουμε το `maxScent` και μετά να ξαναμαζεύουμε όσα ισοβαθμούν, **ανακατεύουμε τυχαία** τις 4 κατευθύνσεις πριν τον βρόχο και κρατάμε το καλύτερο με <span class="hl-blue">γνήσια ανισότητα</span> (`sc > bestScent`).

Επειδή όλες οι διατάξεις των 4 κατευθύνσεων είναι ισοπίθανες, σε περίπτωση ισοβαθμίας (είτε με `scent > 0` είτε όταν όλα έχουν `scent == 0`), κάθε ισοβαθμούν κελί έχει την **ίδια ακριβώς πιθανότητα** να εμφανιστεί πρώτο και να επικρατήσει.

```java
private void searchFood(int time) {
    int[] dx = { -1, 1, 0, 0 };
    int[] dy = { 0, 0, -1, 1 };

    // Τυχαία αναδιάταξη των 4 κατευθύνσεων (Fisher-Yates)
    int[] order = { 0, 1, 2, 3 };
    for (int i = 3; i > 0; i--) {
        int j = (int) (Math.random() * (i + 1));
        int tmp = order[i];
        order[i] = order[j];
        order[j] = tmp;
    }

    int bestX = -1, bestY = -1, bestScent = -1;
    int fallbackX = -1, fallbackY = -1;

    for (int k = 0; k < 4; k++) {
        int dir = order[k];
        int nx = pos[0] + dx[dir];
        int ny = pos[1] + dy[dir];
        Cell c = terain.getCell(nx, ny);
        if (c == null) continue; // εκτός ορίων πεδίου

        if (wasAt(nx, ny)) {
            // Κρατάμε το προηγούμενο κελί μόνο ως εφεδρική λύση
            fallbackX = nx;
            fallbackY = ny;
            continue;
        }

        int sc = c.getScent();
        if (sc > bestScent) {
            bestScent = sc;
            bestX = nx;
            bestY = ny;
        }
    }

    // Αν δεν υπάρχει άλλο έγκυρο γειτονικό (π.χ. αδιέξοδο), επιστρέφουμε πίσω
    if (bestX == -1) {
        if (fallbackX == -1) return; // ακραία περίπτωση πεδίου 1x1
        bestX = fallbackX;
        bestY = fallbackY;
    }

    moveTo(bestX, bestY);

    // Παίρνει σπόρο ΜΟΝΟ αν το κελί έχει τροφή και ΔΕΝ είναι φωλιά
    Cell nextCell = terain.getCell(pos[0], pos[1]);
    if (!nextCell.withNest() && nextCell.hasFood()) {
        nextCell.getFood();
        carriesFood = true;
        justFoundFood = true;
    }
}
```

> [!tip] Γιατί `bestScent = -1` και `sc > bestScent`
> - Αρχικοποιώντας `bestScent = -1`, το **πρώτο** έγκυρο γειτονικό κελί (ακόμα κι αν έχει `sc == 0`) ικανοποιεί `0 > -1` και επιλέγεται.
> - Αν όλα τα έγκυρα γειτονικά έχουν `0` μυρωδιά, κανένα επόμενο δεν ικανοποιεί `0 > 0`, οπότε μένει το πρώτο της τυχαίας διάταξης — δηλαδή <span class="hl-yellow">ισοπίθανη τυχαία επιλογή</span>.
> - Αν υπάρχουν κελιά με μέγιστη μυρωδιά $M > 0$, θα κερδίσει το πρώτο από αυτά που θα συναντήσει ο βρόχος — ξανά ισοπίθανα!
> - Επίσης, η `terain.getCell(nx, ny) == null` αξιοποιεί τον έλεγχο ορίων που υπάρχει ήδη στη `CellGrid`.

> [!warning] Κλασική παγίδα στο ανακάτεμα
> Αν γράψεις `sc >= bestScent` αντί για `sc > bestScent`, πάλι είναι ισοπίθανο (κερδίζει το *τελευταίο* αντί για το *πρώτο* της τυχαίας διάταξης), αλλά αν **ξεχάσεις** το ανακάτεμα, τότε με `>` θα προτιμάται πάντα η πρώτη κατεύθυνση (αριστερά) και με `>=` η τελευταία (πάνω/κάτω), δημιουργώντας συστηματική μεροληψία.

---

## 2. Σταθμισμένη Τυχαία Επιλογή (Roulette-Wheel)

Σε αυτή την προσέγγιση, αντί το μυρμήγκι να διαλέγει **αποκλειστικά** το κελί με τη μέγιστη μυρωδιά, επιλέγει ανάμεσα στα γειτονικά με πιθανότητα ανάλογη της μυρωδιάς τους:

$$P(\text{κελί } i) = \frac{\text{scent}_i}{\sum_j \text{scent}_j}$$

Αν κανένα γειτονικό κελί δεν έχει μυρωδιά (`totalScent == 0`), επιλέγει ισοπίθανα τυχαία.

```java
private void searchFood(int time) {
    int[] dx = { -1, 1, 0, 0 };
    int[] dy = { 0, 0, -1, 1 };

    int[] candX = new int[4];
    int[] candY = new int[4];
    int[] scents = new int[4];
    int count = 0;
    int totalScent = 0;
    int fallbackX = -1, fallbackY = -1;

    for (int i = 0; i < 4; i++) {
        int nx = pos[0] + dx[i];
        int ny = pos[1] + dy[i];
        Cell c = terain.getCell(nx, ny);
        if (c == null) continue;

        if (wasAt(nx, ny)) {
            fallbackX = nx;
            fallbackY = ny;
            continue;
        }

        candX[count] = nx;
        candY[count] = ny;
        scents[count] = c.getScent();
        totalScent += scents[count];
        count++;
    }

    int nextX, nextY;
    if (count == 0) {
        if (fallbackX == -1) return;
        nextX = fallbackX;
        nextY = fallbackY;
    } else if (totalScent == 0) {
        // Καμία μυρωδιά γύρω: ισοπίθανη τυχαία επιλογή
        int pick = (int) (Math.random() * count);
        nextX = candX[pick];
        nextY = candY[pick];
    } else {
        // Τροχός ρουλέτας: ακέραιο r στο [0, totalScent)
        int r = (int) (Math.random() * totalScent);
        int acc = 0;
        int pick = count - 1;
        for (int i = 0; i < count; i++) {
            acc += scents[i];
            if (r < acc) {
                pick = i;
                break;
            }
        }
        nextX = candX[pick];
        nextY = candY[pick];
    }

    moveTo(nextX, nextY);

    Cell nextCell = terain.getCell(pos[0], pos[1]);
    if (!nextCell.withNest() && nextCell.hasFood()) {
        nextCell.getFood();
        carriesFood = true;
        justFoundFood = true;
    }
}
```

> [!example]- Παράδειγμα τροχού ρουλέτας
> Έστω 3 έγκυρα γειτονικά κελιά με μυρωδιές `scents = [0, 3, 2]` (`totalScent = 5`).
> Παράγεται ακέραιο $r \in \{0, 1, 2, 3, 4\}$:
> - `i = 0`: `acc = 0` → `r < 0` είναι πάντα ψευδές (0% πιθανότητα για κελί χωρίς μυρωδιά).
> - `i = 1`: `acc = 3` → `r ∈ {0, 1, 2}` (πιθανότητα $3/5 = 60\%$).
> - `i = 2`: `acc = 5` → `r ∈ {3, 4}` (πιθανότητα $2/5 = 40\%$).

> [!tip] Παραλλαγή εξερεύνησης (Exploration vs. Exploitation)
> Αν θέλεις τα μυρμήγκια να έχουν μια μικρή πιθανότητα να εξερευνούν και κελιά **χωρίς** μυρωδιά ακόμη κι όταν υπάρχει μονοπάτι δίπλα τους, αρκεί να ορίσεις βάρος `weight = 1 + c.getScent()` αντί για `c.getScent()` (τότε `totalWeight` είναι πάντα $> 0$ και δεν χρειάζεται ο κλάδος `totalScent == 0`).

---

## Σύγκριση Προσεγγίσεων

| Κριτήριο | [[01 - AntColonies]] (2D πίνακες) | Προσέγγιση 1 (Single-Pass Shuffle) | Προσέγγιση 2 (Roulette-Wheel) |
| :--- | :--- | :--- | :--- |
| **Συμπεριφορά επιλογής** | Μέγιστη μυρωδιά (άπληστη) | Μέγιστη μυρωδιά (άπληστη, **ίδια**) | Πιθανοτική ανάλογα με τη μυρωδιά |
| **Βοηθητικοί πίνακες** | `dirs[4][2]`, `valid[4][2]`, `best[4][2]` | `dx[4]`, `dy[4]`, `order[4]` | `dx[4]`, `dy[4]`, `candX/Y/scents[4]` |
| **Περάσματα γειτόνων** | 3 περάσματα | 1 πέρασμα | 2 περάσματα |
| **Διάσπαση μονοπατιών** | Ακολουθεί αυστηρά το πιο δυνατό ίχνος | Ακολουθεί αυστηρά το πιο δυνατό ίχνος | Μπορεί να ακολουθήσει και ασθενέστερο ίχνος |

---

## Σχετικά

- [[01 - AntColonies]]
- [[Public/2026-2027/1st Semester/Uni/ΕΠΛ131/11 - Χρήση Αντικειμένων/00 - Ευρετήριο|Ενότητα XI – Χρήση Αντικειμένων]]
- [[Public/2026-2027/1st Semester/Uni/ΕΠΛ131/12 - Δημιουργία Αντικειμένων/00 - Ευρετήριο|Ενότητα XII – Δημιουργία Αντικειμένων]]
