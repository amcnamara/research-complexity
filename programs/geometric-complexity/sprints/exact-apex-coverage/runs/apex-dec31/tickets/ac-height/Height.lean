import Std

/-!
Exact arithmetic for the two-bit example. Coordinates are ordered a, 1, 2, 12.
The parameter n clears the denominator of (1, 3, -1 - 1/n).
The wire pairs are listed in one orientation, including nonmaximizing pairs.
-/
namespace ApexHeight

inductive Word where
  | empty | first | second | both

structure Slope where
  h : Int
  s : Int
  t : Int
  p : Int
  deriving DecidableEq

def apex : Slope := ⟨1, 0, 0, 0⟩

def base : Word → Slope
  | .empty  => ⟨0, 0, 0, 0⟩
  | .first  => ⟨0, 1, 0, 0⟩
  | .second => ⟨0, 0, 1, 0⟩
  | .both   => ⟨0, 1, 1, 1⟩

def add (u v : Slope) : Slope :=
  ⟨u.h + v.h, u.s + v.s, u.t + v.t, u.p + v.p⟩

def diff (u v : Slope) : Slope :=
  ⟨u.h - v.h, u.s - v.s, u.t - v.t, u.p - v.p⟩

def A := add apex (base .second)
def B := add (base .both) (base .second)
def D := add (base .both) (base .both)

def dot (a i j ij : Int) (u : Slope) : Int :=
  u.h * a + u.s * i + u.t * j + u.p * ij

def price (n a : Int) := dot a n (3*n) (-n-1)
def score (n : Int) (w : Word) := price n 0 (base w)

-- Four control segments and the three pairs of the triangle.
-- The inner maximum repeats BD. All additions in this example are points.
inductive Edge where
  | segment (w : Word) | ab | ad | bd

def pair : Edge → Slope × Slope
  | .segment w => (apex, base w)
  | .ab => (A, B)
  | .ad => (A, D)
  | .bd => (B, D)

def Regular (n : Int) : Prop :=
  (∀ u v, score n u = score n v → u = v) ∧
  (∀ w i, price n (score n w) (pair i).1 = price n (score n w) (pair i).2 →
    diff (pair i).1 (pair i).2 = diff apex (base w))

theorem regular (n : Int) (hn : 3 ≤ n) : Regular n := by
  constructor
  · intro u v
    cases u <;> cases v <;> simp [score, price, dot, base] <;> omega
  · intro w i
    cases i with
    | segment v =>
      cases w <;> cases v <;>
        simp [pair, score, price, dot, base, apex, diff] <;> omega
    | ab | ad | bd =>
      cases w <;> simp [pair, score, price, dot, base, apex, diff, A, B, D, add] <;> omega

-- Each control segment ties at its entire word hyperplane.
theorem segmentTie (i j ij : Int) (w : Word) :
    let a := dot 0 i j ij (base w)
    dot a i j ij apex = dot a i j ij (base w) ∧ apex ≠ base w := by
  cases w <;> simp [dot, base, apex]

-- The active pair is AB with first-coordinate jump one. D is strictly lower.
theorem falsePositive (n : Int) (hn : 3 ≤ n) :
    let a := score n .both
    Regular n ∧
    a + 1 = score n .second ∧
    price n a A = price n a B ∧ price n a D < price n a B ∧
    diff A B = diff apex (base .both) ∧ (diff A B).h = 1 ∧
    (∀ r, r < a → price n r A < price n r B ∧ price n r D < price n r B) ∧
    (∀ r, a < r → price n r B < price n r A ∧ price n r D < price n r A) := by
  refine ⟨regular n hn, ?_⟩
  simp [score, price, dot, base, apex, diff, A, B, D, add]
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  all_goals intros <;> omega

-- A true wall dominates X and Z. Genericity excludes BD and AD, even below the top.
theorem noNewWitness (a x z : Int) (hx : x ≤ a) (hz : z ≤ a) (hbd : x ≠ z)
    (had : a + z ≠ x + x) :
    x + z ≠ x + x ∧
    ((x + z < a + z ∧ x + x < a + z) ∨
     (a + z < x + x ∧ x + z < x + x)) := by
  omega

private theorem smallMultiple (n m r : Int) (hn : 0 < n)
    (lo : -n < r) (hi : r < n) (hm : m * n = r) : m = 0 ∧ r = 0 := by
  by_cases hp : 1 ≤ m
  · have h := Int.mul_le_mul_of_nonneg_right hp (Int.le_of_lt hn)
    simp at h
    omega
  by_cases hq : m ≤ -1
  · have h := Int.mul_le_mul_of_nonneg_right hq (Int.le_of_lt hn)
    simp at h
    omega
  have hz : m = 0 := by omega
  simp [hz] at hm
  omega

-- A padding difference has coordinates (h,b,0,h). No two distinct slopes
-- of that form can tie at any of the four heights under this bound.
theorem noPaddingTie (n h b : Int) (w : Word) (hn : 3 ≤ n)
    (lo : -n < 2*h) (hi : 2*h < n)
    (eq : h * (score n w + (-n-1)) + b*n = 0) : h = 0 ∧ b = 0 := by
  have one (m : Int) (he : m*n = h) := smallMultiple n m h
    (by omega) (by omega) (by omega) he
  have two (m : Int) (he : m*n = h+h) := smallMultiple n m (h+h)
    (by omega) (by omega) (by omega) he
  cases w <;>
    simp [score, price, dot, base, Int.mul_add, Int.mul_sub, Int.mul_neg,
      Int.mul_left_comm h 3 n] at eq
  · have := one (b-h) (by rw [Int.sub_mul]; omega)
    omega
  · have := one b (by omega)
    omega
  · have := one (b+h+h) (by simp only [Int.add_mul]; omega)
    omega
  · have := two (b+h+h) (by simp only [Int.add_mul]; omega)
    omega

end ApexHeight

#print axioms ApexHeight.regular
#print axioms ApexHeight.segmentTie
#print axioms ApexHeight.falsePositive
#print axioms ApexHeight.noNewWitness
#print axioms ApexHeight.noPaddingTie
