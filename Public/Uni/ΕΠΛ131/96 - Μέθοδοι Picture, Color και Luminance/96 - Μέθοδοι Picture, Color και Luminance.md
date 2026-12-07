---
publish: true
---
# 96 - Μέθοδοι Picture, Color και Luminance

Οι μέθοδοι των **`Color`**, **`Luminance`** και **`Picture`** που δίνουν οι διαφάνειες της Ενότητας XI (XI-29, XI-38, XI-50, XI-52, XI-53). Για καθεμία δίνονται ο τύπος που επιστρέφει, τι κάνει και οι παγίδες της. Όλα τα παραδείγματα ελέγχθηκαν με `javac`/`java` 17.

> [!note] Τι καλύπτει
> Μόνο τις μεθόδους των διαφανειών: **8** της `Color`, **3** της `Luminance`, **8** της `Picture`. Η θεωρία (αμεταβλητότητα, φίλτρα `Grayscale`/`Scale`/`ColorSeparation`) είναι στις σημειώσεις [[Uni/ΕΠΛ131/11 - Χρήση Αντικειμένων/03 - Το Αντικείμενο Color και η Κλάση Luminance|03 - Color και Luminance]] και [[Uni/ΕΠΛ131/11 - Χρήση Αντικειμένων/04 - Το Αντικείμενο Picture και Επεξεργασία Εικόνας|04 - Picture]].

## 0. Οι τρεις κλάσεις με μια ματιά

| | `Color` | `Luminance` | `Picture` |
|---|---|---|---|
| Από πού έρχεται | Java (`java.awt`) | κώδικας των διαφανειών (XI-50) | βιβλιοθήκη του βιβλίου (`Picture.java`) |
| Τι χρειάζεται | **`import java.awt.Color;`** | το `Luminance.java` στον ίδιο φάκελο | το `Picture.java` στον ίδιο φάκελο |
| Είδος | <span class="hl-blue">αμετάβλητος</span> τύπος (κανένας μεταλλάκτης) | <span class="hl-blue">βιβλιοθήκη στατικών μεθόδων</span> | <span class="hl-blue">τροποποιήσιμος</span> τύπος (μεταλλάκτης `set`) |
| Πώς καλείς | `new Color(r, g, b)`, `c.getRed()` | `Luminance.lum(c)` | `new Picture(…)`, `pic.get(i, j)` |

| `Color` | `Luminance` | `Picture` |
|---|---|---|
| `Color(int r, int g, int b)` | `double lum(Color c)` | `Picture(String filename)` |
| `int getRed()` | `boolean compatible(Color a, Color b)` | `Picture(int w, int h)` |
| `int getGreen()` | `Color toGray(Color c)` | `int width()` |
| `int getBlue()` | | `int height()` |
| `Color brighter()` | | `Color get(int i, int j)` |
| `Color darker()` | | `void set(int i, int j, Color c)` |
| `String toString()` | | `void show()` |
| `boolean equals(Object o)` | | `void save(String filename)` |

> [!warning] Τα λάθη κλήσης που κόβουν μονάδες
> - `c.lum()` ✗ → η `lum` είναι **στατική** μέθοδος της `Luminance` και παίρνει το χρώμα ως όρισμα: `Luminance.lum(c)`.
> - `pic.width` ✗ → `error: width has private access in Picture`. Είναι μέθοδος: `pic.width()`.
> - `c.setRed(5)` ✗ → `cannot find symbol`. Η `Color` **δεν έχει** μεταλλάκτες.
> - `Color.getRed()` ✗ → η `getRed` είναι μέθοδος **αναφοράς**: θέλει αντικείμενο (`c.getRed()`).
> - Χωρίς `import java.awt.Color;` → `error: cannot find symbol … class Color`. Η `Color` δεν είναι στο `java.lang` όπως η `String` και η `Math`.

---

## 1. `java.awt.Color` (XI-29, XI-31 … XI-33)

| Μέθοδος | Κατηγορία | Επιστρέφει | Τι κάνει |
|---|---|---|---|
| `Color(int r, int g, int b)` | κατασκευαστής | νέο `Color` | χρώμα με συνιστώσες `r, g, b ∈ 0..255` |
| `getRed()` | ανακτητής | `int` `0..255` | ένταση κόκκινου |
| `getGreen()` | ανακτητής | `int` `0..255` | ένταση πράσινου |
| `getBlue()` | ανακτητής | `int` `0..255` | ένταση μπλε |
| `brighter()` | ανακτητής | **νέο** `Color` | πιο φωτεινή εκδοχή: κάθε συνιστώσα `x → min((int)(x / 0.7), 255)` |
| `darker()` | ανακτητής | **νέο** `Color` | πιο σκοτεινή εκδοχή: κάθε συνιστώσα `x → (int)(x · 0.7)` |
| `toString()` | ανακτητής | `String` | `"java.awt.Color[r=255,g=0,b=0]"` |
| `equals(Object o)` | ανακτητής | `boolean` | `true` αν το `o` είναι `Color` με ίδιες τιμές |

> [!important] Όρια τιμών
> Τιμή εκτός `0..255` (π.χ. `-1` ή `256`) πετά **`IllegalArgumentException: Color parameter outside of expected range: Red`** στον χρόνο εκτέλεσης, **όχι** στη μεταγλώττιση. Η λέξη στο τέλος (`Red`/`Green`/`Blue`) λέει ποιο όρισμα έφταιξε. Γι' αυτό για τυχαίο χρώμα γράφουμε `(int)(Math.random() * 256)` (δίνει `0..255`), ποτέ `* 257`.

> [!warning] Αμετάβλητη ⇒ πάντα ανάθεση
> `c.darker();` μόνο του **δεν κάνει τίποτα** στο `c`, γιατί το νέο αντικείμενο πετιέται. Γράφεις **`c = c.darker();`**, ακριβώς όπως `s = s.toUpperCase();` στη `String` ([[Uni/ΕΠΛ131/11 - Χρήση Αντικειμένων/03 - Το Αντικείμενο Color και η Κλάση Luminance#2. Αμεταβλητότητα (Immutability) της `Color` (XI-33)|03 §2]]).

![[Αντικείμενα - brighter και darker.png|800]]

> [!example]- Trick cases `Color` (όλα ελέγχθηκαν)
> | Κώδικας | Αποτέλεσμα | Γιατί |
> |---|---|---|
> | `new Color(0.5, 0.5, 0.5)` | ✗ **compile error**: `no suitable constructor found for Color(double,double,double)` | ο κατασκευαστής θέλει `int` |
> | `new Color(1, 1, 1)` | `(1, 1, 1)`: σχεδόν **μαύρο** | η κλίμακα είναι `0..255`, όχι `0..1` |
> | `new Color(256, 0, 0)` | ✗ `IllegalArgumentException` | εκτός `0..255` |
> | `new Color(100,150,200).darker()` | `(70, 105, 140)` | `(int)(x · 0.7)` |
> | `new Color(100,150,200).brighter()` | `(142, 214, 255)` | `200 / 0.7 = 285.7` → κόβεται στο `255` |
> | `new Color(255, 0, 0).brighter()` | `(255, 0, 0)` | το `255` δεν ανεβαίνει, το `0` μένει `0` |
> | `new Color(0, 0, 0).brighter()` | `(3, 3, 3)` | ειδική περίπτωση, αλλιώς το μαύρο δεν θα φώτιζε ποτέ |
> | `new Color(255, 255, 255).darker()` | `(178, 178, 178)` | `(int)(178.5) = 178` |
> | `new Color(1, 1, 1).darker()` | `(0, 0, 0)` | `(int)(0.7) = 0` |
> | `c.darker().brighter().equals(c)` | **όχι εγγυημένο** | για `(100,150,200)` βγαίνει `true`, αλλά η αποκοπή σε `int` χάνει πληροφορία και το `255` είναι ταβάνι |
> | `c.brighter() == c` | `false` | πάντα **νέο** αντικείμενο, ακόμα κι αν οι τιμές μείνουν ίδιες |
> | `new Color(255,0,0) == new Color(255,0,0)` | `false` | δύο διαφορετικά αντικείμενα |
> | `new Color(255,0,0).equals(new Color(255,0,0))` | `true` | ίδιες τιμές |
> | `new Color(255,0,0).equals("red")` | `false` | μεταγλωττίζεται (`equals(Object)`), αλλά το όρισμα δεν είναι `Color` |
> | `System.out.println(c)` | `java.awt.Color[r=…,g=…,b=…]` | καλείται αυτόματα η `toString()` |
> | `"χρώμα: " + c` | `"χρώμα: java.awt.Color[r=…]"` | η συνένωση με `String` καλεί κι αυτή την `toString()` |

---

## 2. Η βιβλιοθήκη `Luminance` (XI-37, XI-38, XI-49, XI-50)

Όλες οι μέθοδοι είναι `public static` και καλούνται ως `Luminance.μέθοδος(…)`.

| Μέθοδος | Επιστρέφει | Τι κάνει |
|---|---|---|
| `lum(Color c)` | `double` `0.0..255.0` | φωτεινότητα $Y = 0.299\,r + 0.587\,g + 0.114\,b$ |
| `compatible(Color a, Color b)` | `boolean` | `true` αν $\lvert Y(a) - Y(b)\rvert \ge 128.0$ (ευανάγνωστα μαζί) |
| `toGray(Color c)` | **νέο** `Color` | απόχρωση του γκρι `(y, y, y)` με `y = (int) Math.round(lum(c))` |

```java
import java.awt.Color;

public class Luminance {
   public static double lum(Color c) {
      int r = c.getRed();
      int g = c.getGreen();
      int b = c.getBlue();
      return .299*r + .587*g + .114*b;
   }

   public static boolean compatible(Color a, Color b) {
      return Math.abs(lum(a) - lum(b)) >= 128.0;
   }

   public static Color toGray(Color c) {
      int y = (int) Math.round(lum(c));   // Math.round(double) → long, άρα (int)
      Color gray = new Color(y, y, y);
      return gray;
   }
}
```

### Τιμές φωτεινότητας που αξίζει να ξέρεις

| Χρώμα | `lum` | Χρώμα | `lum` |
|---|---|---|---|
| μαύρο `(0, 0, 0)` | `0.0` | πράσινο `(0, 255, 0)` | `149.685` |
| μπλε `(0, 0, 255)` | `29.07` | κίτρινο `(255, 255, 0)` | `225.93` |
| κόκκινο `(255, 0, 0)` | `76.245` (περίπου) | λευκό `(255, 255, 255)` | `255.0` |
| `(9, 90, 166)` | `74.445` → `toGray` = `(74, 74, 74)` | γκρι `(128, 128, 128)` | **`127.99999999999999`** (!) |

![[Αντικείμενα - Κλίμακα Luminance.png|800]]

> [!warning] Παγίδα κινητής υποδιαστολής στο όριο `128.0`
> Με τον κώδικα των διαφανειών, το γκρι `(128, 128, 128)` δίνει `lum = 127.99999999999999` αντί για `128.0` (οι `0.299`, `0.587`, `0.114` δεν αναπαριστώνται ακριβώς στο δυαδικό). Άρα **`compatible(new Color(0,0,0), new Color(128,128,128))` → `false`**, ενώ μαθηματικά η διαφορά είναι ακριβώς `128` και θα έπρεπε να βγει `true`. Ήδη και το `(1, 1, 1)` δίνει `0.9999999999999999`.
> Η `toGray` δεν επηρεάζεται: η `Math.round` διορθώνει το σφάλμα (ελέγχθηκε για όλα τα γκρι `0..255`).

> [!example]- Trick cases `Luminance` (όλα ελέγχθηκαν)
> | Κλήση | Αποτέλεσμα | Γιατί |
> |---|---|---|
> | `compatible(μαύρο, κόκκινο)` | `false` | `76.245 < 128`: το κόκκινο σε μαύρο φόντο **δεν** είναι ευανάγνωστο |
> | `compatible(λευκό, κόκκινο)` | `true` | `255 − 76.245 = 178.755` |
> | `compatible(λευκό, μπλε)` | `true` | `225.93` |
> | `compatible(μαύρο, κίτρινο)` | `true` | `225.93` |
> | `compatible(c, c)` | `false` | διαφορά `0` |
> | `compatible(a, b) == compatible(b, a)` | πάντα `true` | `Math.abs` → συμμετρική |
> | `toGray(toGray(c)).equals(toGray(c))` | `true` | για γκρι `(y,y,y)` η φωτεινότητα είναι `y` (αφού `0.299+0.587+0.114 = 1`) |
> | `toGray(c) == toGray(c)` | `false` | κάθε κλήση φτιάχνει **νέο** `Color` |
> | `int y = Math.round(Luminance.lum(c));` | ✗ compile error: `possible lossy conversion from long to int` | λείπει το `(int)` |
> | `int y = (int) Luminance.lum(c);` | μεταγλωττίζεται, αλλά **κόβει** αντί να στρογγυλοποιεί | `74.9` → `74` αντί για `75` |
> | `Math.round(Luminance.lum(κίτρινο))` | `226` | `225.93` → πλησιέστερος ακέραιος |
> | `Luminance.lum(pic)` | ✗ compile error | θέλει `Color`, όχι `Picture`: `Luminance.lum(pic.get(i, j))` |

---

## 3. `Picture` (XI-29, XI-52, XI-53)

Τα pixel διευθύνονται ως **`(στήλη, γραμμή)`**: το 1ο όρισμα `i` είναι `0..width()-1`, το 2ο `j` είναι `0..height()-1`, και το `(0, 0)` είναι **πάνω αριστερά** (όχι κάτω αριστερά όπως στη `StdDraw`).

| Μέθοδος | Κατηγορία | Επιστρέφει | Τι κάνει |
|---|---|---|---|
| `Picture(String filename)` | κατασκευαστής | νέα `Picture` | φορτώνει εικόνα από αρχείο (π.χ. `.jpg`, `.png`) |
| `Picture(int w, int h)` | κατασκευαστής | νέα `Picture` | κενή εικόνα `w × h` (`w` στήλες, `h` γραμμές) |
| `width()` | ανακτητής | `int` | πλάτος = αριθμός **στηλών** |
| `height()` | ανακτητής | `int` | ύψος = αριθμός **γραμμών** |
| `get(int i, int j)` | ανακτητής | `Color` | χρώμα του pixel `(i, j)` |
| `set(int i, int j, Color c)` | **μεταλλάκτης** | `void` | αλλάζει το χρώμα του pixel `(i, j)` σε `c` |
| `show()` | | `void` | εμφανίζει την εικόνα σε παράθυρο |
| `save(String filename)` | | `void` | αποθηκεύει την εικόνα σε αρχείο · ο **τύπος** καθορίζεται από την **κατάληξη** |

> [!important] Τροποποιήσιμη ⇒ προσοχή στα ψευδώνυμα
> Η `set` είναι μεταλλάκτης, άρα μετά από `Picture q = p;` κάθε `q.set(…)` αλλάζει **και** την `p` (ίδιο αντικείμενο). Για ανεξάρτητο αντίγραφο φτιάχνεις `new Picture(p.width(), p.height())` και αντιγράφεις τα pixels με `get`/`set`.

### Εξαιρέσεις

| Κατάσταση | Εξαίρεση (μήνυμα) |
|---|---|
| `new Picture("x.jpg")` με ανύπαρκτο αρχείο | `IllegalArgumentException: could not read image: 'x.jpg'` |
| `new Picture(0, 5)` ή αρνητικές διαστάσεις | `IllegalArgumentException: width must be positive` |
| `get`/`set` με `i` εκτός `0..width()-1` | `IndexOutOfBoundsException: column index must be between 0 and 2: 3` |
| `get`/`set` με `j` εκτός `0..height()-1` | `IndexOutOfBoundsException: row index must be between 0 and 1: 2` |
| `set(i, j, null)` | `IllegalArgumentException: color argument is null` |
| `save("out")` χωρίς κατάληξη | `IllegalArgumentException: The filename 'out' has no filetype extension, such as .jpg or .png` |
| `save("out.txt")` | `IllegalArgumentException: The filetype 'txt' is not supported` |

![[Αντικείμενα - Picture get, set και Αντίγραφα.png|800]]

> [!example]- Trick cases `Picture` (όλα ελέγχθηκαν)
> | Κώδικας | Αποτέλεσμα | Γιατί |
> |---|---|---|
> | `pic.get(0,0) == pic.get(0,0)` | **`false`** | κάθε `get` φτιάχνει **νέο** `Color` |
> | `pic.get(0,0).equals(pic.get(0,0))` | `true` | ίδιες τιμές |
> | `pic.set(0, 0, c); pic.get(0,0) == c` | `false` | η `set` κρατά την **τιμή** του χρώματος, όχι την αναφορά |
> | `pic.get(0,0).darker();` | το pixel **δεν** αλλάζει | φτιάχνει νέο `Color` που πετιέται · χρειάζεται `pic.set(0, 0, pic.get(0,0).darker());` |
> | `Color x = pic.get(0,0); x = x.darker();` | το pixel **δεν** αλλάζει | το `x` είναι ανεξάρτητο χρώμα · η εικόνα αλλάζει **μόνο** με `set` |
> | `new Picture(3,2).get(0,0).equals(new Color(0,0,0))` | **`false`** | τα pixels μιας κενής `Picture` είναι μαύρα αλλά **διάφανα**, οπότε δεν είναι ίσα με το αδιαφανές `(0,0,0)`. Το `toString()` πάντως τυπώνει `r=0,g=0,b=0`! |
> | `Picture q = p; q.set(…);` | αλλάζει **και** η `p` | ψευδώνυμο: ίδιο αντικείμενο |
> | `p == q` (μετά από `q = p`) | `true` | ίδια διεύθυνση |
> | `pic.set(i, j, c)` και μετά τίποτα | το αρχείο στον δίσκο **δεν** αλλάζει | μόνο με `pic.save(…)` (XI-55) |
> | `pic.save("x.jpg")` και `new Picture("x.jpg")` | τα χρώματα **αλλάζουν ελαφρά** | το JPEG συμπιέζει με απώλειες · το `.png` κρατά ακριβείς τιμές |
> | `for (i < pic.height()) for (j < pic.width()) pic.get(i, j)` | `IndexOutOfBoundsException` σε μη τετράγωνη εικόνα | ανάποδα όρια: `get(στήλη, γραμμή)` |
> | `pic.get(pic.width(), 0)` | `IndexOutOfBoundsException` | ο τελευταίος δείκτης είναι `width() - 1` |
> | `pic.show();` σε βρόχο μετά από κάθε `set` | πολύ αργό | κάλεσε `show()` **μία** φορά, στο τέλος |

> [!warning] ⚠️ Σημείωση: «κοινά αντικείμενα `Color`» στο `Scale`
> Η διαφάνεια XI-30 περιγράφει την `Picture` **σαν** 2D πίνακα από αναφορές σε `Color`, και με αυτό το μοντέλο το `Scale` βάζει στην `target` αναφορές στα ίδια `Color` της `source` ([[Uni/ΕΠΛ131/11 - Χρήση Αντικειμένων/04 - Το Αντικείμενο Picture και Επεξεργασία Εικόνας#4. Φίλτρο 2: Κλιμάκωση `Scale` (XI-58 … XI-61)|04 §4]]). Η πραγματική υλοποίηση αποθηκεύει κάθε pixel ως **αριθμό**: η `set` αντιγράφει την τιμή και η `get` φτιάχνει νέο `Color`. Το αποτέλεσμα είναι το ίδιο, και ακριβώς γι' αυτό η διαφάνεια λέει ότι «η εσωτερική αναπαράσταση δεν μας αφορά» (XI-29). Για εξετάσεις, χρησιμοποίησε το μοντέλο της διαφάνειας.

---

## 4. Μοτίβα χρήσης

Όλα χρησιμοποιούν μόνο τις μεθόδους των διαφανειών.

```java
// Διάσχιση όλων των pixels (σωστή σειρά ορίων)
for (int i = 0; i < pic.width(); i++)
   for (int j = 0; j < pic.height(); j++) {
      Color c = pic.get(i, j);
      // ... υπολόγισε νέο χρώμα ...
      pic.set(i, j, νέοΧρώμα);
   }
```

| Θέλω να… | Κώδικας (μέσα στη διάσχιση) |
|---|---|
| κάνω την εικόνα γκρι (`Grayscale`) | `pic.set(i, j, Luminance.toGray(pic.get(i, j)));` |
| σκουρύνω την εικόνα | `pic.set(i, j, pic.get(i, j).darker());` |
| πάρω αρνητικό (negative) | `Color c = pic.get(i, j); pic.set(i, j, new Color(255 - c.getRed(), 255 - c.getGreen(), 255 - c.getBlue()));` |
| κρατήσω μόνο το κόκκινο κανάλι (`ColorSeparation`) | `R.set(i, j, new Color(pic.get(i, j).getRed(), 0, 0));` |
| κάνω ασπρόμαυρο (threshold) | `pic.set(i, j, Luminance.lum(pic.get(i, j)) >= 128 ? new Color(255,255,255) : new Color(0,0,0));` |
| καθρεφτίσω οριζόντια (σε **νέα** εικόνα) | `target.set(pic.width() - 1 - i, j, pic.get(i, j));` |
| αντιγράψω την εικόνα | `Picture copy = new Picture(pic.width(), pic.height());` και στη διάσχιση `copy.set(i, j, pic.get(i, j));` (**όχι** `copy = pic;`) |
| αποθηκεύσω το αποτέλεσμα | `pic.save("out.png");` (μετά τη διάσχιση) |

> [!tip] Επιτόπου ή σε νέα εικόνα;
> Φίλτρα όπου το νέο pixel εξαρτάται **μόνο από το ίδιο** pixel (`Grayscale`, negative, κανάλι) γίνονται **επιτόπου** με `get`/`set` στην ίδια εικόνα. Φίλτρα που διαβάζουν **άλλα** pixels (καθρέφτισμα, περιστροφή, `Scale`) θέλουν **νέα** `Picture`: αλλιώς διαβάζεις pixels που έχεις ήδη αλλάξει. Π.χ. καθρέφτισμα επιτόπου αντιγράφει το μισό πάνω στο άλλο μισό.

## Συχνά Λάθη

- **`c.darker();` / `pic.get(i,j).darker();` χωρίς ανάθεση ή `set`**: δεν αλλάζει τίποτα (η `Color` είναι αμετάβλητη).
- **`new Color(0.5, 0.5, 0.5)` ή `new Color(1, 1, 1)` για «λευκό»**: η κλίμακα είναι `0..255` ακέραια. Το λευκό είναι `new Color(255, 255, 255)`.
- **Σύγκριση χρωμάτων με `==`**: σχεδόν πάντα `false` (ιδίως με `pic.get`). Χρησιμοποίησε `equals`.
- **Ξεχασμένο `(int)` στο `Math.round(lum(c))`**: η `Math.round(double)` επιστρέφει `long`.
- **`lum(c) >= 128` σε γκρι 128**: δίνει `false` λόγω `127.99999999999999`.
- **Ανάποδα όρια στις διασχίσεις**: `get(i, j)` → `i < width()`, `j < height()`.
- **`Picture copy = pic;` για «αντίγραφο»**: είναι ψευδώνυμο. Αντίγραφο = νέα `Picture` + `get`/`set`.
- **`pic.width` ή `Color.getRed()`**: η πρώτη είναι μέθοδος (θέλει `()`), η δεύτερη θέλει αντικείμενο.
- **Αναμονή να αλλάξει το αρχείο**: χωρίς `pic.save(…)` το αρχείο στον δίσκο μένει ίδιο.

## Σχετικά

- Θεωρία: [[Uni/ΕΠΛ131/11 - Χρήση Αντικειμένων/03 - Το Αντικείμενο Color και η Κλάση Luminance|03 - Το Αντικείμενο Color και η Κλάση Luminance]] · [[Uni/ΕΠΛ131/11 - Χρήση Αντικειμένων/04 - Το Αντικείμενο Picture και Επεξεργασία Εικόνας|04 - Το Αντικείμενο Picture και Επεξεργασία Εικόνας]]
- Αναφορές, `==` και `equals()`: [[Uni/ΕΠΛ131/11 - Χρήση Αντικειμένων/02 - Στατικά Μέλη, Αναφορές και Ισότητα|02 - Στατικά Μέλη, Αναφορές και Ισότητα]]
- Επανάληψη Ενότητας XI: [[Uni/ΕΠΛ131/11 - Χρήση Αντικειμένων/05 - Τυπολόγιο|05 - Τυπολόγιο]] · [[Uni/ΕΠΛ131/11 - Χρήση Αντικειμένων/06 - Ασκήσεις|06 - Ασκήσεις]]
- Μέθοδοι των υπόλοιπων ενοτήτων: [[Uni/ΕΠΛ131/98 - Revision/05 - Συναρτήσεις για Απομνημόνευση|05 - Συναρτήσεις για Απομνημόνευση]]
- Ευρετήριο ενότητας: [[Uni/ΕΠΛ131/11 - Χρήση Αντικειμένων/00 - Ευρετήριο|Ενότητα XI – Χρήση Αντικειμένων]] · [[Uni/ΕΠΛ131/ΕΠΛ131 Διάγραμμα Ύλης|ΕΠΛ131 Διάγραμμα Ύλης]]
