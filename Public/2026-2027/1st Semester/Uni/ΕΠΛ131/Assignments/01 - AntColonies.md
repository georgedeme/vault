---
publish: true
---
# 01 - AntColonies (Ant, Cell, CellGrid)

Πλήρης υλοποίηση σε Java των αντικειμένων **`Cell`**, **`CellGrid`** και **`Ant`** για την άσκηση προσομοίωσης αποικιών μυρμηγκιών (`AntColonies.java`) του **ΕΠΛ 131**.

> [!note] Τι δίνεται ήδη στο περίγραμμα
> Τα πεδία, οι κατασκευαστές και η `draw()` της `CellGrid` δίνονται ήδη στα αρχεία-περιγράμματα. Οι κώδικες παρακάτω περιλαμβάνουν **όλες** τις απαιτούμενες μεθόδους της διεπαφής (API) — συμπεριλαμβανομένων των **`toString()`** και των τριών κλάσεων.

---

## 1. `Cell.java`

Κάθε κελί διατηρεί δυναμικά τους πίνακες `antIds` (ταυτότητες μυρμηγκιών πάνω στο κελί) και `times` (χρονικά σημεία κάθε μονάδας μυρωδιάς), χωρίς χρήση `ArrayList` — με χειροκίνητη αύξηση/μείωση πίνακα (όπως στη `TabLib` της [[06 - Πίνακες με Στοιχεία Συμβολοσειρές|Ενότητας VI]]).

```java
public class Cell {
    private boolean hasNest; // κατά πόσο έχει πάνω του φωλιά
    private int foodAmount;  // πόσους σπόρους έχει επί του παρόντος
    private int scentAmount; // πλήθος μονάδων μυρωδιάς που δεν έχουν εξατμιστεί
    private int[] times;     // χρονικά σημεία κατά τα οποία χρίστηκε
    private int[] antIds;    // ταυτότητες των μυρμηγκιών στο σημείο αυτό

    public Cell() {
        hasNest = false;
        foodAmount = 0;
        scentAmount = 0;
        // Οι πίνακες μένουν null μέχρι να προστεθεί μυρωδιά ή μυρμήγκι (εξοικονόμηση μνήμης)
        times = null;
        antIds = null;
    }

    public boolean hasFood() {
        return foodAmount > 0;
    }

    public void getFood() {
        // Αφαιρούμε 1 σπόρο μόνο αν υπάρχει, ώστε να μην γίνει ποτέ αρνητικός
        if (foodAmount > 0) {
            foodAmount--;
        }
    }

    // Υπερφόρτωση (overloading): προσθήκη 1 σπόρου (π.χ. όταν ένα μυρμήγκι αφήνει σπόρο στη φωλιά)
    public void putFood() {
        foodAmount++;
    }

    // Προσθήκη συγκεκριμένου πλήθους σπόρων (π.χ. αρχικοποίηση πηγής τροφής)
    public void putFood(int food) {
        if (food > 0) {
            foodAmount += food;
        }
    }

    public boolean hasAnts() {
        // Ελέγχουμε πρώτα antIds != null για αποφυγή NullPointerException (short-circuit &&)
        return antIds != null && antIds.length > 0;
    }

    public void putNest() {
        hasNest = true;
    }

    public boolean withNest() {
        return hasNest;
    }

    public int getScent() {
        return scentAmount;
    }

    public void addAnt(int antID) {
        if (antIds == null) {
            // Πρώτο μυρμήγκι στο κελί: δημιουργία πίνακα μεγέθους 1
            antIds = new int[1];
            antIds[0] = antID;
        } else {
            // Χειροκίνητη επέκταση πίνακα κατά 1 θέση (οι πίνακες στη Java έχουν σταθερό μέγεθος)
            int[] newArr = new int[antIds.length + 1];
            for (int i = 0; i < antIds.length; i++) {
                newArr[i] = antIds[i];
            }
            newArr[antIds.length] = antID; // προσθήκη του νέου ID στο τέλος
            antIds = newArr;
        }
    }

    public void removeAnt(int antID) {
        if (antIds == null) return;

        // 1. Γραμμική αναζήτηση για να βρούμε τη θέση (idx) του antID στον πίνακα
        int idx = -1;
        for (int i = 0; i < antIds.length; i++) {
            if (antIds[i] == antID) {
                idx = i;
                break;
            }
        }
        if (idx == -1) return; // το μυρμήγκι δεν βρέθηκε στο κελί

        // 2. Συρρίκνωση του πίνακα κατά 1 θέση
        if (antIds.length == 1) {
            // Ήταν το μοναδικό μυρμήγκι: επαναφορά σε null αντί για άδειο πίνακα
            antIds = null;
        } else {
            int[] newArr = new int[antIds.length - 1];
            int k = 0; // δείκτης εγγραφής στον νέο (μικρότερο) πίνακα
            for (int i = 0; i < antIds.length; i++) {
                if (i != idx) { // αντιγράφουμε όλα τα στοιχεία εκτός από το idx
                    newArr[k++] = antIds[i];
                }
            }
            antIds = newArr;
        }
    }

    public void addScent(int time) {
        scentAmount++;
        // Αποθηκεύουμε τη χρονική στιγμή κάθε μονάδας μυρωδιάς για να ελέγχουμε πότε εξατμίζεται
        if (times == null) {
            times = new int[1];
            times[0] = time;
        } else {
            int[] newTimes = new int[times.length + 1];
            for (int i = 0; i < times.length; i++) {
                newTimes[i] = times[i];
            }
            newTimes[times.length] = time;
            times = newTimes;
        }
    }

    public void updateScent(int curTime, int elapsed) {
        if (times == null) return;

        // 1ο πέρασμα: μετράμε πόσες μονάδες μυρωδιάς ΔΕΝ έχουν εξατμιστεί ακόμα
        // (εξατμίζεται όταν curTime - times[i] > elapsed, άρα επιβιώνει όσο είναι <= elapsed)
        int keep = 0;
        for (int i = 0; i < times.length; i++) {
            if (curTime - times[i] <= elapsed) {
                keep++;
            }
        }

        if (keep == 0) {
            // Όλες οι μυρωδιές εξατμίστηκαν
            times = null;
            scentAmount = 0;
        } else {
            // 2ο πέρασμα: δημιουργούμε νέο πίνακα ακριβώς μεγέθους keep και αντιγράφουμε όσες επιβιώνουν
            int[] newTimes = new int[keep];
            int k = 0;
            for (int i = 0; i < times.length; i++) {
                if (curTime - times[i] <= elapsed) {
                    newTimes[k++] = times[i];
                }
            }
            times = newTimes;
            scentAmount = keep; // συγχρονισμός με το νέο πλήθος ενεργών μυρωδιών
        }
    }

    public String toString() {
        String s = hasNest ? "Cell that has a nest.\n" : "Cell that does not have a nest.\n";
        // Διαφορετική διατύπωση ανάλογα με το αν οι σπόροι είναι αποθηκευμένοι σε φωλιά ή προς συλλογή
        if (foodAmount == 0) {
            s += "- There are no seeds.\n";
        } else if (hasNest) {
            s += "- The nest has " + foodAmount + " stored seeds.\n";
        } else {
            s += "- The cell has " + foodAmount + " seeds for collection.\n";
        }
        // Οι φωλιές δεν χρίζονται με μυρωδιά, οπότε την εμφανίζουμε μόνο σε μη-φωλιές
        if (!hasNest && scentAmount > 0) {
            s += "- Currently it is annotated with " + scentAmount + " units of scent.\n";
        }
        int nAnts = (antIds == null) ? 0 : antIds.length;
        s += "- At present there are " + nAnts + " ants on it.\n";
        return s;
    }
}
```

---

## 2. `CellGrid.java`

Το καρτεσιανό πεδίο $N \times N$ διαχειρίζεται τον δισδιάστατο πίνακα `Cell[][] grid`.

```java
public class CellGrid {
    private int size;    // το μέγεθός του
    private Cell[][] grid; // τα σημεία που το απαρτίζουν

    public CellGrid(int N) {
        size = N;
        grid = new Cell[N][N]; // δημιουργεί μόνο τον 2D πίνακα αναφορών (όλες null αρχικά)
        // Δημιουργία ξεχωριστού αντικειμένου Cell για κάθε θέση (i, j)
        for (int i = 0; i < N; i++)
            for (int j = 0; j < N; j++)
                grid[i][j] = new Cell();
    }

    public int getSize() {
        return size;
    }

    public Cell getCell(int x, int y) {
        // Έλεγχος ορίων: επιστρέφει null αν οι συντεταγμένες είναι εκτός πλέγματος
        if (x < 0 || x >= size || y < 0 || y >= size) {
            return null;
        }
        return grid[x][y];
    }

    public void putNest(int x, int y, int[] antIds) {
        // Τοποθετεί τη φωλιά στο (x, y) και καταχωρεί όλα τα αρχικά μυρμήγκια της αποικίας
        grid[x][y].putNest();
        if (antIds != null) {
            for (int i = 0; i < antIds.length; i++) {
                grid[x][y].addAnt(antIds[i]);
            }
        }
    }

    public void putFood(int x, int y, int food) {
        grid[x][y].putFood(food);
    }

    public void updateScent(int time, int elapsed) {
        // Ενημερώνει την εξάτμιση μυρωδιάς σε κάθε κελί του πλέγματος
        for (int i = 0; i < size; i++) {
            for (int j = 0; j < size; j++) {
                grid[i][j].updateScent(time, elapsed);
            }
        }
    }

    public boolean allSeedsCollected() {
        for (int i = 0; i < size; i++) {
            for (int j = 0; j < size; j++) {
                // Αγνοούμε τους σπόρους που βρίσκονται ήδη μέσα σε φωλιές (αποθηκευμένοι)
                if (!grid[i][j].withNest() && grid[i][j].hasFood()) {
                    return false; // βρέθηκε έστω και ένα κελί με ασύλλεκτους σπόρους
                }
            }
        }
        return true;
    }

    public String toString() {
        String s = "A " + size + "x" + size + " Terain as follows:\n";
        for (int i = 0; i < size; i++) {
            for (int j = 0; j < size; j++) {
                Cell c = grid[i][j];
                // Εμφανίζουμε αναλυτικά μόνο τα μη-κενά κελιά (φωλιά, τροφή, μυρωδιά ή μυρμήγκια)
                if (c.withNest() || c.hasFood() || c.getScent() > 0 || c.hasAnts()) {
                    s += "Cell(" + i + "," + j + "):\n" + c.toString();
                }
            }
        }
        s += "All other cells are empty.\n";
        return s;
    }

    // Η draw() δίνεται ήδη στο περίγραμμα του μαθήματος (χρησιμοποιεί StdDraw).
}
```

---

## 3. `Ant.java`

Κύρια σημεία της συμπεριφοράς της `move(int time)`:
- **`searchFood(int time)`**:
  1. Βρίσκει τα έγκυρα ορθογώνια γειτονικά κελιά (πάνω, κάτω, αριστερά, δεξιά), **εξαιρώντας** το `(previousX, previousY)` ώστε να αποφεύγονται κύκλοι μπρος–πίσω.
  2. Αν κάποιο/α από αυτά έχουν μυρωδιά (`getScent() > 0`), διαλέγει τυχαία ανάμεσα σε εκείνα με τη **μέγιστη** μυρωδιά· αλλιώς διαλέγει τυχαία από όλα τα έγκυρα γειτονικά.
  3. Ενημερώνει τα κελιά (`removeAnt` από το παλιό, `addAnt` στο νέο) και τις συντεταγμένες (`previousX`, `previousY`, `pos`).
  4. Αν το νέο κελί **δεν** έχει φωλιά (`!nextCell.withNest()`) και έχει σπόρους (`nextCell.hasFood()`), παίρνει 1 σπόρο (`getFood()`) και θέτει `carriesFood = true`.
- **`goBackNest(int time)`**:
  1. Αν το μυρμήγκι βρίσκεται **ήδη** στη φωλιά του (`isAtNest()`), αποθέτει τον σπόρο (`putFood()`), θέτει `carriesFood = false` και μηδενίζει την προηγούμενη θέση (`previousX = -1; previousY = -1;`) ώστε στο επόμενο βήμα να μπορεί να κινηθεί προς οποιαδήποτε κατεύθυνση.
  2. Αλλιώς, χρίζει το **τρέχον** κελί με 1 μονάδα μυρωδιάς (`addScent(time)`), διαλέγει τυχαία ένα από τα (1 ή 2) βήματα συντομότερης διαδρομής προς τη φωλιά `nestPos`, και μετακινείται εκεί.

```java
public class Ant {
    private CellGrid terain;     // το πεδίο στο οποίο βρίσκεται και μπορεί να μετακινηθεί
    private int id;              // η ταυτότητά του
    private int[] pos;           // οι συντεταγμένες της τρέχουσας θέσης του
    private int previousX;       // η συντεταγμένη X της αμέσως προηγούμενης θέσης του
    private int previousY;       // η συντεταγμένη Y της αμέσως προηγούμενης θέσης του
    private int[] nestPos;       // οι συντεταγμένες της φωλιάς του
    private boolean carriesFood;   // κατά πόσο μεταφέρει ένα σπόρο
    private boolean justFoundFood; // αν μόλις βρήκε τροφή στο τρέχον βήμα (για toString)
    private String color;          // το χρώμα του

    public Ant(CellGrid grid, int Id, String col, int[] NestPos) {
        terain = grid;
        id = Id;
        color = new String(col);
        pos = new int[2];
        nestPos = new int[2];
        // Αμυντική αντιγραφή των συντεταγμένων της φωλιάς (αποφυγή aliasing με τον πίνακα NestPos)
        nestPos[0] = NestPos[0];
        nestPos[1] = NestPos[1];
        pos[0] = nestPos[0];
        pos[1] = nestPos[1]; // αρχικά βρίσκεται στη φωλιά του
        previousX = -1;
        previousY = -1;      // εικονικές τιμές: δεν υπάρχει ακόμα προηγούμενη θέση, ώστε να μην αποκλειστεί κανένα κελί
        carriesFood = false;
        justFoundFood = false;
    }

    public boolean isAtNest() {
        return pos[0] == nestPos[0] && pos[1] == nestPos[1];
    }

    public boolean wasAt(int x, int y) {
        return previousX == x && previousY == y;
    }

    public boolean isAt(int x, int y) {
        return pos[0] == x && pos[1] == y;
    }

    public int getId() {
        return id;
    }

    public int[] getPos() {
        // Επιστρέφουμε νέο αντίγραφο (όχι απευθείας το pos) για ενθυλάκωση / αποφυγή aliasing
        return new int[] { pos[0], pos[1] };
    }

    public int[] getNestPos() {
        // Αμυντική αντιγραφή και για τη θέση της φωλιάς
        return new int[] { nestPos[0], nestPos[1] };
    }

    public boolean carries_food() {
        return carriesFood;
    }

    public void move(int time) {
        // Αν δεν κουβαλάει σπόρο ψάχνει για τροφή, αλλιώς επιστρέφει στη φωλιά του
        if (!carriesFood) searchFood(time);
        else goBackNest(time);
    }

    private void searchFood(int time) {
        // Οι 4 ορθογώνιες κατευθύνσεις κίνησης (αριστερά, δεξιά, κάτω, πάνω — όχι διαγώνια)
        int[][] dirs = { { -1, 0 }, { 1, 0 }, { 0, -1 }, { 0, 1 } };
        int n = terain.getSize();
        int[][] valid = new int[4][2]; // το πολύ 4 έγκυρα γειτονικά κελιά [x, y]
        int count = 0;

        // 1. Συλλογή έγκυρων γειτονικών κελιών, εξαιρώντας το (previousX, previousY) για να μην πηγαινοέρχεται
        for (int i = 0; i < 4; i++) {
            int nx = pos[0] + dirs[i][0];
            int ny = pos[1] + dirs[i][1];
            if (nx >= 0 && nx < n && ny >= 0 && ny < n && !wasAt(nx, ny)) {
                valid[count][0] = nx;
                valid[count][1] = ny;
                count++;
            }
        }

        // Εφεδρική περίπτωση αδιεξόδου (π.χ. πολύ μικρό πλέγμα): αν το μόνο γειτονικό είναι το προηγούμενο, επιστρέφει εκεί
        if (count == 0 && terain.getCell(previousX, previousY) != null) {
            valid[0][0] = previousX;
            valid[0][1] = previousY;
            count = 1;
        }
        if (count == 0) return; // π.χ. πλέγμα 1x1 χωρίς κανέναν γείτονα

        // 2. Εύρεση της μέγιστης μυρωδιάς ανάμεσα στα έγκυρα γειτονικά κελιά
        int maxScent = 0;
        for (int i = 0; i < count; i++) {
            int sc = terain.getCell(valid[i][0], valid[i][1]).getScent();
            if (sc > maxScent) {
                maxScent = sc;
            }
        }

        // 3. Φιλτράρισμα υποψήφιων κελιών: αν υπάρχει μυρωδιά, κρατάμε μόνο όσα ισοβαθμούν στη maxScent·
        //    αλλιώς όλα τα έγκυρα γειτονικά είναι ισοπίθανα
        int[][] best = new int[4][2];
        int bestCount = 0;
        if (maxScent > 0) {
            for (int i = 0; i < count; i++) {
                int sc = terain.getCell(valid[i][0], valid[i][1]).getScent();
                if (sc == maxScent) {
                    best[bestCount][0] = valid[i][0];
                    best[bestCount][1] = valid[i][1];
                    bestCount++;
                }
            }
        } else {
            best = valid;
            bestCount = count;
        }

        // Τυχαία ομοιόμορφη επιλογή δείκτη στο [0, bestCount - 1]
        int pick = (int) (Math.random() * bestCount);
        int nextX = best[pick][0];
        int nextY = best[pick][1];

        // 4. Μετακίνηση: αφαίρεση από το παλιό κελί, αποθήκευση προηγούμενης θέσης, προσθήκη στο νέο κελί
        terain.getCell(pos[0], pos[1]).removeAnt(id);
        previousX = pos[0];
        previousY = pos[1];
        pos[0] = nextX;
        pos[1] = nextY;
        Cell nextCell = terain.getCell(pos[0], pos[1]);
        nextCell.addAnt(id);

        // 5. Παίρνει 1 σπόρο ΜΟΝΟ αν το νέο κελί έχει τροφή και ΔΕΝ είναι φωλιά (δεν κλέβει από φωλιές)
        if (!nextCell.withNest() && nextCell.hasFood()) {
            nextCell.getFood();
            carriesFood = true;
            justFoundFood = true; // ενεργοποιείται μόνο για αυτό το βήμα ώστε η toString() να εμφανίσει το ειδικό μήνυμα
        }
    }

    private void goBackNest(int time) {
        justFoundFood = false; // επαναφορά της σημαίας μόλις ξεκινήσει η επιστροφή

        // 1. Αν έφτασε ήδη στη φωλιά του, αφήνει τον σπόρο (δεν μετακινείται ούτε αφήνει μυρωδιά στη φωλιά)
        if (isAtNest()) {
            terain.getCell(pos[0], pos[1]).putFood();
            carriesFood = false;
            // Μηδενίζουμε την προηγούμενη θέση ώστε στο επόμενο βήμα να μπορεί να ξαναβγεί
            // προς την κατεύθυνση από όπου ήρθε (ακολουθώντας τη μυρωδιά πίσω στην τροφή)
            previousX = -1;
            previousY = -1;
            return;
        }

        // 2. Χρίζει το τρέχον κελί με 1 μονάδα μυρωδιάς ΠΡΙΝ απομακρυνθεί (συμπεριλαμβανομένης της πηγής τροφής)
        terain.getCell(pos[0], pos[1]).addScent(time);

        // 3. Υπολογισμός βημάτων συντομότερης διαδρομής (απόσταση Manhattan) προς τη φωλιά nestPos:
        //    υπάρχουν το πολύ 2 τέτοια βήματα — ένα στον άξονα X και ένα στον άξονα Y
        int[][] candidates = new int[2][2];
        int count = 0;
        if (pos[0] < nestPos[0]) {
            candidates[count][0] = pos[0] + 1;
            candidates[count][1] = pos[1];
            count++;
        } else if (pos[0] > nestPos[0]) {
            candidates[count][0] = pos[0] - 1;
            candidates[count][1] = pos[1];
            count++;
        }
        if (pos[1] < nestPos[1]) {
            candidates[count][0] = pos[0];
            candidates[count][1] = pos[1] + 1;
            count++;
        } else if (pos[1] > nestPos[1]) {
            candidates[count][0] = pos[0];
            candidates[count][1] = pos[1] - 1;
            count++;
        }

        // Τυχαία επιλογή ανάμεσα στα (1 ή 2) συντομότερα βήματα
        int pick = (int) (Math.random() * count);
        int nextX = candidates[pick][0];
        int nextY = candidates[pick][1];

        // 4. Μετακίνηση και ενημέρωση των δύο κελιών
        terain.getCell(pos[0], pos[1]).removeAnt(id);
        previousX = pos[0];
        previousY = pos[1];
        pos[0] = nextX;
        pos[1] = nextY;
        terain.getCell(pos[0], pos[1]).addAnt(id);
    }

    public String toString() {
        String prefix = color + " Ant-" + id + " at (" + pos[0] + "," + pos[1] + "). ";
        // Οι 5 καταστάσεις ελέγχονται με σειρά προτεραιότητας (πρώτα αν βρίσκεται στη φωλιά)
        if (isAtNest() && !carriesFood) {
            return prefix + "It is at its nest and does not hold any food.";
        } else if (isAtNest() && carriesFood) {
            // Έχει φτάσει στη φωλιά με σπόρο, αλλά δεν έχει κληθεί ακόμα το βήμα παράδοσης
            return prefix + "It has returned to its nest and has food to deliver.";
        } else if (!carriesFood) {
            return prefix + "It is out looking for food.";
        } else if (justFoundFood) {
            return prefix + "It has found food!";
        } else {
            return prefix + "It is going back to its nest with food.";
        }
    }
}
```

---

## Συχνά Λάθη

> [!warning] Προσοχή στην υλοποίηση
> - **Σπόροι σε φωλιά:** Το μυρμήγκι μπορεί να περάσει από οποιαδήποτε φωλιά κατά την αναζήτηση, αλλά **ποτέ** δεν παίρνει σπόρο από φωλιά — απαραίτητος ο έλεγχος `!nextCell.withNest() && nextCell.hasFood()`.
> - **Ενθυλάκωση πινάκων (`getPos`, `getNestPos`):** Επιστρέφουμε αντίγραφο (`new int[] { ... }`) και όχι απευθείας αναφορά στο `private` πεδίο `pos` / `nestPos`, για αποφυγή aliasing.
> - **Εξάτμιση μυρωδιάς (`updateScent`):** Εξατμίζεται όταν `curTime - times[i] > elapsed` (γνήσια μεγαλύτερο του `elapsed`), και ο `scentAmount` πρέπει να μένει συγχρονισμένος με το `times.length`.
> - **Χρίσμα μυρωδιάς:** Το χρίσμα γίνεται πάνω στο κελί **από το οποίο φεύγει** το μυρμήγκι επιστρέφοντας (συμπεριλαμβανομένης της πηγής τροφής, **όχι** της φωλιάς).
> - **Απελευθέρωση σπόρου στη φωλιά:** Όταν το μυρμήγκι αφήνει τον σπόρο στη φωλιά, επαναφέρουμε `previousX = -1; previousY = -1;` ώστε να μπορεί να ξαναβγεί προς την κατεύθυνση από όπου ήρθε (ακολουθώντας τη μυρωδιά πίσω στην πηγή τροφής!).

## Σχετικά

- [[Public/2026-2027/1st Semester/Uni/ΕΠΛ131/11 - Χρήση Αντικειμένων/00 - Ευρετήριο|Ενότητα XI – Χρήση Αντικειμένων]]
- [[Public/2026-2027/1st Semester/Uni/ΕΠΛ131/12 - Δημιουργία Αντικειμένων/00 - Ευρετήριο|Ενότητα XII – Δημιουργία Αντικειμένων]]
- [[ΕΠΛ131 Διάγραμμα Ύλης|ΕΠΛ131 Διάγραμμα Ύλης]]
