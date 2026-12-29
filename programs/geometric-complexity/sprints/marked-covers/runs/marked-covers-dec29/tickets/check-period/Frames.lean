import Mathlib.Tactic.Group
import Mathlib.Logic.Function.Iterate
import Mathlib.GroupTheory.Perm.Basic

/-!
A strand carries its downward meridian and an arbitrary incoming frame.
The boolean p says whether the two physical orientations are parallel.
Update the frame by the local preferred factor, read downwards.
-/

namespace CheckPeriod

variable {G : Type} [Group G]

abbrev Strand (G : Type) := G × G
abbrev Pair (G : Type) := Strand G × Strand G

def corr (p : Bool) (x : G) : G := if p then x⁻¹ else x

def signed (positive : Bool) (x : G) : G := if positive then x else x⁻¹

/-- s is geometric crossing sign, e and d are under and over directions.
Read the corrected downward step backwards for an upward underpass. -/
theorem oriented (x y : G) (s e d : Bool) :
    let r := s == (e == d)
    let z := signed s y
    let incoming := if e then x else (z⁻¹ * x * z)⁻¹
    corr r incoming * signed r (signed d y) = signed e (corr r x * z) := by
  cases s <;> cases e <;> cases d <;> simp [corr, signed] <;> group

def pos (p : Bool) (u : Pair G) : Pair G :=
  (u.2, u.2.1⁻¹ * u.1.1 * u.2.1, u.1.2 * corr p u.1.1 * u.2.1)

def neg (p : Bool) (u : Pair G) : Pair G :=
  ((u.1.1 * u.2.1 * u.1.1⁻¹, u.2.2 * (corr p u.2.1)⁻¹ * u.1.1⁻¹), u.1)

theorem cancel (p : Bool) (u : Pair G) :
    pos p (neg p u) = u ∧ neg p (pos p u) = u := by
  cases p <;> constructor <;> ext <;> simp [pos, neg, corr] <;> group

def factor (p : Bool) (x : G) : G := if p then (x⁻¹)^2 else 1

/-- The same frame update works for both original strands. -/
def full (p : Bool) (h : G) (u : Strand G) : Strand G :=
  (h⁻¹ * u.1 * h, u.2 * factor p u.1 * h)

theorem square (p : Bool) (u v : Strand G) :
    pos p (pos p (u,v)) =
      (full p (u.1 * v.1) u, full p (u.1 * v.1) v) := by
  cases p <;> ext <;> simp [pos, full, corr, factor] <;> group

def after (p : Bool) (h : G) (u : Strand G) (n : ℕ) : Strand G :=
  ((h^n)⁻¹ * u.1 * h^n, u.2 * (factor p u.1)^n * h^n)

theorem next (p : Bool) (h : G) (u : Strand G) (n : ℕ) :
    full p h (after p h u n) = after p h u (n+1) := by
  ext <;> simp only [full, after, pow_succ]
  · group
  · cases p <;> simp [factor, pow_two] <;> group

theorem products (p : Bool) (u v : Strand G) (n : ℕ) :
    (after p (u.1 * v.1) u n).1 * (after p (u.1 * v.1) v n).1 = u.1 * v.1 := by
  simp only [after, mul_assoc, mul_inv_cancel_left]
  rw [← mul_assoc u.1 v.1]
  group

theorem iterate (p : Bool) (u v : Strand G) (n : ℕ) :
    (pos p)^[2*n] (u,v) =
      (after p (u.1 * v.1) u n, after p (u.1 * v.1) v n) := by
  induction n with
  | zero => simp [after]
  | succ n ih =>
    rw [Nat.mul_succ, Function.iterate_succ_apply', Function.iterate_succ_apply',
      ih, square, products, next, next]

theorem period (p : Bool) (E : ℕ) (law : ∀ g : G, g^E = 1) (u : Pair G) :
    (pos p)^[2*E] u = u := by
  rcases u with ⟨u,v⟩
  rw [iterate]
  simp [after, law]

def crossing (p : Bool) : Equiv.Perm (Pair G) where
  toFun := pos p
  invFun := neg p
  left_inv u := (cancel p u).2
  right_inv u := (cancel p u).1

theorem shift (p : Bool) (E : ℕ) (law : ∀ g : G, g^E = 1) (i j : ℤ) :
    (crossing p : Equiv.Perm (Pair G)) ^ (i + (↑(2*E) : ℤ)*j) = crossing p ^ i := by
  have iden : (crossing p : Equiv.Perm (Pair G)) ^ (2*E) = 1 := by
    apply Equiv.Perm.ext
    intro u
    rw [Equiv.Perm.coe_pow]
    exact period p E law u
  rw [zpow_add, zpow_mul, zpow_natCast, iden, one_zpow, mul_one]

#print axioms oriented
#print axioms cancel
#print axioms square
#print axioms iterate
#print axioms period
#print axioms shift

end CheckPeriod
