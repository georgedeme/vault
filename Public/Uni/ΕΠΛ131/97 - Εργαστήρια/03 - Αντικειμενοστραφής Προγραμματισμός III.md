---
publish: true
---
# 03 - Αντικειμενοστραφής Προγραμματισμός III

Αναλυτικές λύσεις για το εργαστήριο **Αντικειμενοστραφής Προγραμματισμός ΙΙΙ** ([[Uni/ΕΠΛ131/99 - Material/Labs/Lab-objects3.pdf|Lab-objects3.pdf]]): ταξινόμηση πίνακα `Point[]` (ενθυλάκωση & σχεδιασμός) και υλοποίηση της αμετάβλητης κλάσης `Complex`.

---

## Άσκηση 1 — Ταξινόμηση πίνακα αντικειμένων `Point`

> [!note] Εκφώνηση
> Χρησιμοποιώντας την κλάση `Point`, γράψτε μια μέθοδο που ταξινομεί έναν πίνακα αντικειμένων `Point` παίρνοντας δύο παραμέτρους: τον πίνακα και μία παράμετρο τύπου `Boolean` (`true` → ταξινόμηση με βάση το `x`, `false` → με βάση το `y`).
> 1. Η πιο εύκολη λύση, όχι όμως και η καλύτερη, είναι να γράψουμε τη μέθοδο μέσα στην κλάση `Point`. Εξηγήστε το γιατί.
> 2. Τι πρέπει να κάνουμε εάν χρειαστεί να γράψουμε τη μέθοδο έξω από την κλάση `Point` σε ένα άλλο αρχείο; Δημιουργήστε τις απαραίτητες μεθόδους.

> [!warning] ⚠️ Σημείωση: `Boolean` vs `boolean`
> Η εκφώνηση γράφει `Boolean` (wrapper class με κεφαλαίο Β). Στη Java προτιμούμε τον βασικό τύπο **`boolean`**, γιατί μια αναφορά `Boolean` μπορεί να είναι `null` και να πετάξει `NullPointerException` στο `if (byX)`.

### 1. Γιατί μέσα στην `Point` είναι πιο εύκολο — αλλά ΟΧΙ η καλύτερη λύση;

- **Γιατί είναι πιο εύκολο:** Στη Java η ορατότητα `private` ισχύει **σε επίπεδο κλάσης** (class-level, βλ. [[Uni/ΕΠΛ131/12 - Δημιουργία Αντικειμένων/02 - Static, Ενθυλάκωση και this|Ενότητα XII §2]]). Άρα μια μέθοδος μέσα στην κλάση `Point` μπορεί να διαβάσει **απευθείας** τα `private` πεδία `points[i].x` και `points[j].y` χωρίς να χρειάζονται getters.
- **Γιατί ΔΕΝ είναι καλή σχεδίαση:**
  1. **Single Responsibility Principle (SRP) & Συνοχή (Cohesion)** ([[Uni/ΕΠΛ131/05 - Αρχές Ορθού Προγραμματισμού/03 - Σχεδιασμός Μονάδων|Ενότητα V §3]]): η κλάση `Point` έχει **μία** ευθύνη — να μοντελοποιεί **ένα** σημείο $(x, y)$ στο επίπεδο. Η ταξινόμηση μιας **συλλογής** από σημεία δεν είναι ευθύνη ενός μεμονωμένου σημείου.
  2. **Lean Interface (λιτή διεπαφή)** ([[Uni/ΕΠΛ131/11 - Χρήση Αντικειμένων/01 - Αφηρημένοι Τύποι Δεδομένων και Αντικείμενα|Ενότητα XI §1]]): αν βάλουμε τη `sort` μέσα στην `Point`, αύριο θα θελήσουμε ταξινόμηση κατά απόσταση από την αρχή, φιλτράρισμα, εύρεση κυρτού περιβλήματος κ.λπ., «φουσκώνοντας» την `Point` με λειτουργίες που δεν της ανήκουν.
  3. **Δεν εξαρτάται από συγκεκριμένο αντικείμενο (`this`):** η μέθοδος δέχεται έναν ολόκληρο πίνακα `Point[]`, άρα αναγκαστικά θα ήταν `static` — σημάδι ότι ανήκει σε βοηθητική/πελατειακή κλάση (όπως η `SortLib` της Ενότητας VIII).

### 2. Τι χρειάζεται για να γραφτεί σε εξωτερικό αρχείο;

Εφόσον τα πεδία `x` και `y` είναι `private`, καμία εξωτερική κλάση δεν μπορεί να γράψει `points[i].x` (σφάλμα μεταγλώττισης). Επομένως, πρέπει να προσθέσουμε στην `Point` **`public` μεθόδους ανακτητές (getters)**:
- `public double getX()`
- `public double getY()`
*(και προαιρετικά `public String toString()` για καθαρή εκτύπωση).*

### 3. Πλήρης υλοποίηση (`Point.java` & `PointSorter.java`)

#### `Point.java`

```java
public class Point {
    private double x;
    private double y;

    public Point(double x, double y) {
        this.x = x;
        this.y = y;
    }

    // Απαραίτητοι public getters για πρόσβαση από εξωτερικές κλάσεις
    public double getX() {
        return x;
    }

    public double getY() {
        return y;
    }

    public String toString() {
        return "(" + x + ", " + y + ")";
    }
}
```

#### `PointSorter.java` (εξωτερική κλάση ταξινόμησης)

Χρησιμοποιούμε **Insertion Sort** (από τη `SortLib` της [[Uni/ΕΠΛ131/08 - Συναρτήσεις/06 - Βιβλιοθήκες DrawGraph και SortLib|Ενότητας VIII §6]]): για κάθε στοιχείο `key = points[i]`, μετακινούμε δεξιά όσα προηγούμενα στοιχεία είναι μεγαλύτερά του κατά `x` (αν `byX == true`) ή κατά `y` (αν `byX == false`).

```java
public class PointSorter {

    public static void sort(Point[] points, boolean byX) {
        if (points == null) return;

        for (int i = 1; i < points.length; i++) {
            Point key = points[i];
            int j = i - 1;

            while (j >= 0 && compare(points[j], key, byX) > 0) {
                points[j + 1] = points[j];
                j--;
            }
            points[j + 1] = key;
        }
    }

    // Ιδιωτική βοηθητική μέθοδος: αποφεύγει επανάληψη κώδικα (DRY)
    private static double compare(Point a, Point b, boolean byX) {
        if (byX) {
            return a.getX() - b.getX();
        } else {
            return a.getY() - b.getY();
        }
    }

    public static void main(String[] args) {
        Point[] pts = { new Point(3, 1), new Point(1, 4), new Point(2, 2) };

        sort(pts, true);
        System.out.print("By X: ");
        for (Point p : pts) System.out.print(p + " ");
        System.out.println(); // (1.0, 4.0) (2.0, 2.0) (3.0, 1.0)

        sort(pts, false);
        System.out.print("By Y: ");
        for (Point p : pts) System.out.print(p + " ");
        System.out.println(); // (3.0, 1.0) (2.0, 2.0) (1.0, 4.0)
    }
}
```

> [!tip] Πώς δουλεύει στη μνήμη η ταξινόμηση αντικειμένων;
> Δεν αντιγράφουμε συντεταγμένες ούτε δημιουργούμε νέα αντικείμενα `Point`! Το `points` είναι πίνακας από **αναφορές** (διευθύνσεις). Οι εντολές `points[j + 1] = points[j];` και `points[j + 1] = key;` απλώς **αναδιατάσσουν τους δείκτες** — τα αντικείμενα `Point` στο Heap μένουν ακίνητα. Επίσης, επειδή η `sort` τροποποιεί τα περιεχόμενα του πίνακα μέσω της αναφοράς `points` (πέρασμα δια τιμής της διεύθυνσης), η αλλαγή είναι ορατή στη `main` χωρίς να χρειάζεται `return`.

---

## Άσκηση 2 — Κλάση `Complex` (Μιγαδικοί Αριθμοί)

> [!note] Εκφώνηση
> Υλοποιήστε την κλάση `Complex` για μιγαδικούς αριθμούς $a + bi$ ($i^2 = -1$) με τις πράξεις:
> - `plus(Complex b)`: $(a_0 + b_0 i) + (a_1 + b_1 i) = (a_0 + a_1) + (b_0 + b_1)i$
> - `minus(Complex b)`: $(a_0 + b_0 i) - (a_1 + b_1 i) = (a_0 - a_1) + (b_0 - b_1)i$
> - `times(Complex b)`: $(a_0 + b_0 i)(a_1 + b_1 i) = (a_0 a_1 - b_0 b_1) + (b_0 a_1 + a_0 b_1)i$
> - `magnitude()`: $\lvert a + bi \rvert = \sqrt{a^2 + b^2}$
> - `real()`: $\operatorname{Re}(a + bi) = a$
> - `imaginary()`: $\operatorname{Im}(a + bi) = b$

### Σχεδιαστικές επιλογές

1. **Αμεταβλητότητα (Immutability):** Οι αριθμοί (όπως και τα `String`, `Color`, `Charge`) πρέπει να είναι **αμετάβλητοι**. Δηλώνουμε `private final double re, im;` και οι μέθοδοι `plus`, `minus`, `times` **δεν** τροποποιούν το `this` — επιστρέφουν **νέο** αντικείμενο `Complex`. Έτσι, όταν γράφεις `Complex c = a.plus(b);`, το `a` δεν αλλοιώνεται!
2. **Πρόσβαση σε `b.re`, `b.im`:** Μέσα στην κλάση `Complex`, επιτρέπεται να διαβάσουμε απευθείας `b.re` και `b.im` (αφού `b` είναι της ίδιας κλάσης `Complex`).
3. **Υπολογισμός πλάτους (`Math.hypot`):** Το `Math.hypot(re, im)` υπολογίζει $\sqrt{\text{re}^2 + \text{im}^2}$ όπως το `Math.sqrt(re * re + im * im)`, αλλά αποφεύγει υπερχείλιση/υπορροή (`Infinity`/`0.0`) σε πολύ μεγάλους ή πολύ μικρούς `double`.
4. **Καθαρή `toString()`:** Χειρίζεται ξεχωριστά τις 4 περιπτώσεις:
   - `im == 0` → `"3.0"` (καθαρά πραγματικός)
   - `re == 0` → `"2.0i"` (καθαρά φανταστικός)
   - `im < 0` → `"3.0 - 2.0i"` (όχι `"3.0 + -2.0i"`!)
   - `im > 0` → `"3.0 + 2.0i"`

### Πλήρης υλοποίηση (`Complex.java`)

```java
public class Complex {
    private final double re; // πραγματικό μέρος (a)
    private final double im; // φανταστικό μέρος (b)

    public Complex(double real, double imag) {
        this.re = real;
        this.im = imag;
    }

    // Πρόσθεση: (a0 + a1) + (b0 + b1)i
    public Complex plus(Complex b) {
        double real = this.re + b.re;
        double imag = this.im + b.im;
        return new Complex(real, imag);
    }

    // Αφαίρεση: (a0 - a1) + (b0 - b1)i
    public Complex minus(Complex b) {
        double real = this.re - b.re;
        double imag = this.im - b.im;
        return new Complex(real, imag);
    }

    // Πολλαπλασιασμός: (a0*a1 - b0*b1) + (b0*a1 + a0*b1)i
    public Complex times(Complex b) {
        double real = this.re * b.re - this.im * b.im;
        double imag = this.im * b.re + this.re * b.im;
        return new Complex(real, imag);
    }

    // Πλάτος (μέτρο): sqrt(a^2 + b^2)
    public double magnitude() {
        return Math.hypot(re, im);
    }

    // Ανακτητές (getters)
    public double real() {
        return re;
    }

    public double imaginary() {
        return im;
    }

    // Εξωτερική αναπαράσταση
    public String toString() {
        if (im == 0) return re + "";
        if (re == 0) return im + "i";
        if (im < 0)  return re + " - " + (-im) + "i";
        return re + " + " + im + "i";
    }

    public static void main(String[] args) {
        Complex a = new Complex(3.0, 2.0);
        Complex b = new Complex(1.0, -4.0);

        System.out.println("a     = " + a);           // 3.0 + 2.0i
        System.out.println("b     = " + b);           // 1.0 - 4.0i
        System.out.println("a + b = " + a.plus(b));   // 4.0 - 2.0i
        System.out.println("a - b = " + a.minus(b));  // 2.0 + 6.0i
        System.out.println("a * b = " + a.times(b));  // 11.0 - 10.0i
        System.out.println("|a|   = " + a.magnitude()); // 3.605551275463989
    }
}
```

> [!example]- Έλεγχος του πολλαπλασιασμού με το χέρι
> $$(3 + 2i)(1 - 4i) = 3\cdot 1 + 3(-4i) + 2i\cdot 1 + 2i(-4i) = 3 - 12i + 2i - 8i^2 = (3 + 8) + (-10)i = 11 - 10i$$
> Ακριβώς `11.0 - 10.0i` ✓ (αφού $i^2 = -1 \implies -8i^2 = +8$).

---

## Συχνά Λάθη

> [!warning] Προσοχή
> - **Απευθείας πρόσβαση σε `private` πεδία από άλλο αρχείο:** Το `points[i].x` μέσα στην `PointSorter` δεν μεταγλωττίζεται — πάντα μέσω `points[i].getX()`.
> - **Τροποποίηση του `this` στην `Complex.plus/minus/times`:** Αν γράψεις `this.re += b.re; return this;`, καταστρέφεις το αρχικό αντικείμενο `a` κάθε φορά που κάνεις `a.plus(b)`! Οι πράξεις σε αμετάβλητα αντικείμενα επιστρέφουν **πάντα** `new Complex(...)`.
> - **Λάθος στον πολλαπλασιασμό μιγαδικών:** Το $(a_0 + b_0 i)(a_1 + b_1 i)$ **δεν** είναι $(a_0 a_1) + (b_0 b_1)i$! Εξαιτίας του $i^2 = -1$, το πραγματικό μέρος είναι $a_0 a_1 - b_0 b_1$ και το φανταστικό $b_0 a_1 + a_0 b_1$.
> - **Εκτύπωση αρνητικού φανταστικού μέρους:** Χωρίς `if (im < 0)`, το `3.0 + (-4.0)i` τυπώνεται άσχημα ως `3.0 + -4.0i`.

## Σχετικά

- Ευρετήριο εργαστηρίων: [[Uni/ΕΠΛ131/97 - Εργαστήρια/00 - Ευρετήριο|00 - Ευρετήριο]]
- Επόμενο εργαστήριο: [[Uni/ΕΠΛ131/97 - Εργαστήρια/05 - Αντικειμενοστραφής Προγραμματισμός V|05 - Αντικειμενοστραφής Προγραμματισμός V]]
- Θεωρία: [[Uni/ΕΠΛ131/12 - Δημιουργία Αντικειμένων/02 - Static, Ενθυλάκωση και this|Static, Ενθυλάκωση και this]] · [[Uni/ΕΠΛ131/12 - Δημιουργία Αντικειμένων/05 - Αμετάβλητα Αντικείμενα - Charge και Οπτικοποίηση Δυναμικού|Αμετάβλητα Αντικείμενα]]
