import Std

/-!
From six deletion-alternation constraints on the integer plane to absence
of every nonzero translation period. No assumption of a rectangular quotient.
-/
namespace Ruler

inductive Color | A | B | C deriving DecidableEq
open Color

instance (p : Color → Prop) [DecidablePred p] : Decidable (∀ u, p u) :=
  decidable_of_iff (p A ∧ p B ∧ p C) (by
    constructor
    · rintro ⟨a,b,c⟩ u
      cases u <;> assumption
    · intro h; exact ⟨h A, h B, h C⟩)

def ok (u v skip : Color) : Bool := u != v || u == skip

-- Arguments in coordinate order (00,10,01,11).
def square (a b c d : Color) : Bool :=
  ok a b A && ok c d A && ok a c B && ok b d B && ok a d C && ok c b C

-- Position of the undetermined site relative to this square.
inductive Origin | oo | io | oi | ii deriving DecidableEq
open Origin

def across : Origin → Origin
  | oo => io | io => oo | oi => ii | ii => oi
def up : Origin → Origin
  | oo => oi | io => ii | oi => oo | ii => io

def fits (a b c d : Color) : Origin → Bool
  | oo => b == A && c == B && d == C
  | io => a == A && c == C && d == B
  | oi => a == B && b == C && d == A
  | ii => a == C && b == B && c == A

def pick (a b c d : Color) : Origin :=
  if fits a b c d oo then oo else if fits a b c d io then io
  else if fits a b c d oi then oi else ii

theorem found : ∀ a b c d : Color,
    square a b c d → fits a b c d (pick a b c d) := by decide

theorem forced (o : Origin) : ∀ a b c d : Color,
    fits a b c d o → pick a b c d = o := by cases o <;> decide

set_option maxHeartbeats 1000000 in
theorem horizontal : ∀ a b c d e f : Color,
    square a b c d → square b e d f → ok a f B →
    pick b e d f = across (pick a b c d) := by decide +kernel

set_option maxHeartbeats 1000000 in
theorem vertical : ∀ a b c d e f : Color,
    square a b c d → square c d e f → ok a f A →
    pick c d e f = up (pick a b c d) := by decide +kernel

abbrev Plane := Int → Int → Color
inductive Dir : Int → Int → Color → Prop
  | h : Dir 1 0 A
  | v : Dir 0 1 B
  | diag : Dir 1 1 C
  | anti : Dir 1 (-1) C
  | wide : Dir 2 1 B
  | tall : Dir 1 2 A

def Valid (f : Plane) : Prop :=
  ∀ {i j r}, Dir i j r → ∀ (x y n : Int), 0 < n →
    (∀ m : Int, 0 < m → m < n → f (x+m*i) (y+m*j) = r) →
    ok (f x y) (f (x+n*i) (y+n*j)) r

def phase (f : Plane) (x y : Int) :=
  pick (f x y) (f (x+1) y) (f x (y+1)) (f (x+1) (y+1))

variable {f : Plane}

theorem unitStep (h : Valid f) {i j r} (d : Dir i j r) (x y : Int) :
    ok (f x y) (f (x+i) (y+j)) r := by
  simpa using h d x y 1 (by decide) (by intros; omega)

theorem sq (h : Valid f) (x y : Int) :
    square (f x y) (f (x+1) y) (f x (y+1)) (f (x+1) (y+1)) := by
  simp only [square, Bool.and_eq_true]
  exact ⟨⟨⟨⟨⟨by simpa using unitStep h .h x y,
    by simpa using unitStep h .h x (y+1)⟩,
    by simpa using unitStep h .v x y⟩,
    by simpa using unitStep h .v (x+1) y⟩, unitStep h .diag x y⟩,
    by have k := unitStep h .anti x (y+1)
       rwa [show y+1+ -1 = y by omega] at k⟩

theorem goX (h : Valid f) (x y : Int) :
    phase f (x+1) y = across (phase f x y) := by
  apply horizontal _ _ _ _ _ _ (sq h x y) (sq h (x+1) y)
  rw [show x+1+1 = x+2 by omega]
  exact unitStep h .wide x y

theorem goY (h : Valid f) (x y : Int) :
    phase f x (y+1) = up (phase f x y) := by
  apply vertical _ _ _ _ _ _ (sq h x y) (sq h x (y+1))
  rw [show y+1+1 = y+2 by omega]
  exact unitStep h .tall x y

theorem constant {α : Type} (g : Int → α) (step : ∀ i, g (i+1) = g i) (t : Int) :
    g t = g 0 := by
  have both : ∀ n : Nat, g n = g 0 ∧ g (-n) = g 0 := by
    intro n
    induction n with
    | zero => simp
    | succ n ih =>
      constructor
      · rw [Int.natCast_succ, step, ih.1]
      · rw [← step (-(↑(n+1))), show -(↑(n+1) : Int)+1 = -(n:Int) by omega, ih.2]
  by_cases h : 0 ≤ t
  · simpa [Int.toNat_of_nonneg h] using (both t.toNat).1
  · rw [show t = -((-t).toNat : Int) by omega]
    exact (both _).2

theorem anchored (h : Valid f) :
    ∃ a b, phase f a b = oo := by
  cases z : phase f 0 0 with
  | oo => exact ⟨0, 0, z⟩
  | io => exact ⟨0+1, 0, by rw [goX h, z]; rfl⟩
  | oi => exact ⟨0, 0+1, by rw [goY h, z]; rfl⟩
  | ii => exact ⟨0+1, 0+1, by rw [goX h, goY h, z]; rfl⟩

theorem even (h : Valid f) (a b x y : Int) :
    phase f (a+2*x) (b+2*y) = phase f a b := by
  have X := constant (fun i => phase f (a+2*i) (b+2*y)) (by
    intro i
    dsimp
    rw [show a+2*(i+1) = a+2*i+1+1 by omega, goX h, goX h]
    cases phase f (a+2*i) (b+2*y) <;> rfl) x
  have Y := constant (fun j => phase f a (b+2*j)) (by
    intro j
    dsimp
    rw [show b+2*(j+1) = b+2*j+1+1 by omega, goY h, goY h]
    cases phase f a (b+2*j) <;> rfl) y
  simp only [Int.mul_zero, Int.add_zero] at X Y
  exact X.trans Y

theorem filler (h : Valid f) {a b} (p : phase f a b = oo)
    (x y : Int) {i j r} (d : Dir i j r) :
    f (a+2*x+i) (b+2*y+j) = r := by
  have fixed (m n : Int) := found _ _ _ _ (sq h (a+2*m) (b+2*n))
  have block (m n : Int) :
      f (a+2*m+1) (b+2*n) = A ∧ f (a+2*m) (b+2*n+1) = B ∧
      f (a+2*m+1) (b+2*n+1) = C := by
    have u := fixed m n
    unfold phase at *
    have eq := even h a b m n
    unfold phase at eq
    rw [eq, p] at u
    simpa [fits, and_assoc] using u
  cases d with
  | h => rw [Int.add_zero]; exact (block x y).1
  | v => rw [Int.add_zero]; exact (block x y).2.1
  | diag => exact (block x y).2.2
  | anti =>
    rw [show b+2*y+ -1 = b+2*(y-1)+1 by omega]
    exact (block x (y-1)).2.2
  | wide =>
    rw [show a+2*x+2 = a+2*(x+1) by omega]
    exact (block (x+1) y).2.1
  | tall =>
    rw [show b+2*y+2 = b+2*(y+1) by omega]
    exact (block x (y+1)).1

def half (f : Plane) (a b : Int) : Plane :=
  fun x y => f (a+2*x) (b+2*y)

theorem doubleAt (x i n a : Int) :
    a+2*x+(2*n)*i = a+2*(x+n*i) := by
  rw [Int.mul_assoc, Int.mul_add, Int.add_assoc]

theorem oddAt (x i n a : Int) :
    a+2*x+(2*n+1)*i = a+2*(x+n*i)+i := by
  rw [Int.add_mul, Int.one_mul, ← Int.add_assoc, doubleAt]

theorem descend (h : Valid f) {a b} (p : phase f a b = oo) :
    Valid (half f a b) := by
  intro i j r d x y n hn between
  have mid (m : Int) (lo : 0 < m) (hi : m < 2*n) :
      f (a+2*x+m*i) (b+2*y+m*j) = r := by
    by_cases e : m%2 = 0
    · rw [show m = 2*(m/2) by omega, doubleAt, doubleAt]
      exact between (m/2) (by omega) (by omega)
    · rw [show m = 2*(m/2)+1 by omega, oddAt, oddAt]
      exact filler h p _ _ d
  have step := h d (a+2*x) (b+2*y) (2*n) (by omega) mid
  rw [doubleAt, doubleAt] at step
  exact step

def Period (f : Plane) (i j : Int) : Prop :=
  ∀ x y, f (x+i) (y+j) = f x y

theorem evenPeriod (h : Valid f) {a b i j} (p : phase f a b = oo)
    (pr : Period f i j) : i%2 = 0 ∧ j%2 = 0 := by
  have same : phase f (a+i) (b+j) = oo := by
    unfold phase at *
    rw [show a+i+1 = a+1+i by omega, show b+j+1 = b+1+j by omega,
        pr, pr, pr, pr, p]
  have base := (even h a b (i/2) (j/2)).trans p
  by_cases s : i%2 = 0
  · by_cases t : j%2 = 0
    · exact ⟨s,t⟩
    · rw [show a+i = a+2*(i/2) by omega,
          show b+j = b+2*(j/2)+1 by omega, goY h, base] at same
      contradiction
  · rw [show a+i = a+2*(i/2)+1 by omega, goX h] at same
    by_cases t : j%2 = 0
    · rw [show b+j = b+2*(j/2) by omega, base] at same
      contradiction
    · rw [show b+j = b+2*(j/2)+1 by omega, goY h, base] at same
      contradiction

theorem noPeriod {f : Plane} (h : Valid f) {i j : Int} (pr : Period f i j) :
    i = 0 ∧ j = 0 := by
  by_cases zero : i = 0 ∧ j = 0
  · exact zero
  obtain ⟨a, b, p⟩ := anchored h
  obtain ⟨s, t⟩ := evenPeriod h p pr
  have smaller : Period (half f a b) (i/2) (j/2) := by
    intro x y
    unfold half
    rw [show a+2*(x+i/2) = a+2*x+i by omega,
        show b+2*(y+j/2) = b+2*y+j by omega]
    exact pr _ _
  have recResult := noPeriod (f := half f a b) (descend h p) smaller
  omega
termination_by i.natAbs + j.natAbs
decreasing_by omega


-- For each direction take the outgoing signal. An active color needs
-- its predecessor's signal to allow it and its own signal to forbid it.
def Local (f : Plane) : Prop :=
  ∀ {i j r}, Dir i j r →
  ∃ (s : Int → Int → Option Color) (allow : Color → Option Color → Prop),
    ∀ x y, (f x y = r → s x y = s (x-i) (y-j)) ∧
    (f x y ≠ r → allow (f x y) (s (x-i) (y-j)) ∧ ¬ allow (f x y) (s x y))

theorem prior (x m i : Int) : x+m*i-i = x+(m-1)*i := by
  rw [Int.sub_mul, Int.one_mul]
  omega

theorem fromSignals (edges : Local f) : Valid f := by
  intro i j r d x y n hn middle
  obtain ⟨s, allow, rule⟩ := edges d
  by_cases eq : f x y = f (x+n*i) (y+n*j)
  · by_cases skip : f x y = r
    · simp [ok, skip]
    have transfer (m : Nat) (lt : (m : Int) < n) :
        s (x+m*i) (y+m*j) = s x y := by
      induction m with
      | zero => simp
      | succ m ih =>
        have step := (rule _ _).1 (middle (m+1 : Nat) (by omega) lt)
        rw [prior, prior, Int.natCast_succ,
            show (m : Int)+1-1 = m by omega] at step
        rw [Int.natCast_succ]
        exact step.trans (ih (by omega))
    have next := ((rule _ _).2 (eq ▸ skip : f (x+n*i) (y+n*j) ≠ r)).1
    rw [← eq, prior, prior, show n-1 = ((n-1).toNat : Int) by omega,
        transfer _ (by omega)] at next
    exact (((rule _ _).2 skip).2 next).elim
  · simp [ok, eq]

theorem aperiodic (edges : Local f) {i j : Int} (pr : Period f i j) :
    i = 0 ∧ j = 0 := noPeriod (fromSignals edges) pr

#print axioms forced
#print axioms noPeriod
#print axioms aperiodic
end Ruler
