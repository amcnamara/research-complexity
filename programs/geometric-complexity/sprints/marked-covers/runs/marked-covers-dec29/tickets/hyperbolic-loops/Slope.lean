import Std

/-!
Integer lattice calculation for cap.md. In a genuine chart m and q are positive.
A side class is a pair of coefficients for (qm,0), (m,1) in the (s,h) plane.
The image basis is the provisional longitude followed by the meridian.
The period equation is the input from the sum of the signed local charges.
-/

namespace HyperbolicLoops

abbrev Pair := Int × Int

def attach (q k : Int) (x : Pair) : Pair :=
  let u := q * x.1 + x.2
  (u, x.1 - k * u)

def detach (q k : Int) (y : Pair) : Pair :=
  let a := y.2 + k * y.1
  (a, y.1 - q * a)

/-- Height multiplied by qm, with integer samples of the chosen lift f. -/
def height (m q : Int) (f : Int → Int) (s h : Int) :=
  s - m * h + q * m * f s

/-- The period for any combination of disk and time generators. -/
theorem periods (m q k : Int) (f : Int → Int)
    (period : ∀ s c, f (s + m * c) = f s - k * c) (s h a b : Int) :
    let ds := q * m * a + m * b
    (ds, height m q f (s + ds) (h + b) - height m q f s h) =
    (m * (attach q k (a,b)).1, q * m * (attach q k (a,b)).2) := by
  have delta : q * m * a + m * b = m * (q * a + b) := by
    rw [Int.mul_add, ← Int.mul_assoc, Int.mul_comm m q]
  dsimp [height, attach]
  rw [delta, period]
  apply Prod.ext
  · rfl
  · dsimp
    simp only [Int.mul_add, Int.mul_sub, Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
    omega

theorem leftInverse (q k : Int) (x : Pair) :
    detach q k (attach q k x) = x := by
  rcases x with ⟨a,b⟩
  dsimp [detach, attach]
  rw [Int.sub_add_cancel]
  apply Prod.ext <;> dsimp <;> omega

theorem rightInverse (q k : Int) (y : Pair) :
    attach q k (detach q k y) = y := by
  rcases y with ⟨u,v⟩
  dsimp [detach, attach]
  have e : q * (v + k * u) + (u - q * (v + k * u)) = u := by omega
  rw [e]
  apply Prod.ext <;> dsimp <;> omega

def det (x y : Pair) := x.1 * y.2 - x.2 * y.1

/-- Signed boundary determinant and distance determinant with the old meridian. -/
theorem gluing (q k : Int) :
    det (attach q k (1,0)) (attach q k (0,1)) = -1 ∧
    det (attach q k (1,0)) (0,1) = q := by
  simp only [det, attach, Int.mul_one, Int.add_zero, Int.mul_zero, Int.zero_add,
    Int.mul_sub, Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
  omega

/-- In exterior homology the provisional longitude has class k times the meridian. -/
def meridianCoefficient (k : Int) (y : Pair) := k * y.1 + y.2

theorem corrected (q k : Int) (x : Pair) :
    meridianCoefficient k (attach q k x) = x.1 := by
  dsimp [meridianCoefficient, attach]
  omega

theorem omitted (q k : Int) :
    meridianCoefficient k (attach q 0 (1,0)) = 1 + q * k := by
  simp [meridianCoefficient, attach, Int.mul_comm k q, Int.add_comm]

#print axioms periods
#print axioms leftInverse
#print axioms rightInverse
#print axioms gluing
#print axioms corrected
#print axioms omitted
end HyperbolicLoops
