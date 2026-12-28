import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace AxisCheck
open Finset

-- A state is a transcript. Its children may include many possible
-- readings of a single name and the different names may have unrelated
-- total weights. The sum of outgoing weights is the local marker mass.
variable (next : ℕ → Finset ℕ) (w : ℕ → ℕ → ℝ)

def paths : ℕ → ℕ → ℝ
  | 0, _ => 1
  | l+1, x => ∑ y ∈ next x, w x y * paths l y

-- Assumptions only out to the requested depth. Children exclude
-- previous selections. The nearer cell, if any, is fixed before depth 0.
def fits (rel : ℝ → ℝ → Prop) : ℕ → ℕ → ℕ → Prop
  | 0, _, _ => True
  | l+1, n, x => rel (∑ y ∈ next x, w x y) (n : ℝ) ∧
      ∀ y ∈ next x, 0 ≤ w x y ∧ fits rel l (n-1) y

theorem falling (n l : ℕ) :
    (n : ℝ) * ((n-1).descFactorial l : ℝ) = (n.descFactorial (l+1) : ℝ) := by
  cases n with
  | zero => simp
  | succ n => rw [Nat.succ_descFactorial_succ, Nat.cast_mul, Nat.succ_sub_one]

theorem exactMass (l n x : ℕ) (h : fits next w Eq l n x) :
    paths next w l x = (n.descFactorial l : ℝ) := by
  induction l generalizing n x with
  | zero => simp [paths]
  | succ l ih =>
    rw [fits] at h
    rw [paths, ← falling, ← h.1, sum_mul]
    exact sum_congr rfl (fun y hy =>
      congrArg (w x y * ·) (ih (n-1) y (h.2 y hy).2))

theorem tailMass (l n x : ℕ) (h : fits next w (· ≤ ·) l n x) :
    paths next w l x ≤ (n.descFactorial l : ℝ) := by
  induction l generalizing n x with
  | zero => simp [paths]
  | succ l ih =>
    rw [fits] at h
    rw [paths, ← falling]
    refine le_trans ?_ (mul_le_mul_of_nonneg_right h.1 (Nat.cast_nonneg _))
    rw [sum_mul]
    exact sum_le_sum (fun y hy =>
      mul_le_mul_of_nonneg_left (ih (n-1) y (h.2 y hy).2) (h.2 y hy).1)

-- Index the nearer-cell readings by J. Their masses are not required
-- to sum to one. In particular an already known marker can contribute.
theorem nearer (J : Finset ℕ) (mass : ℕ → ℝ) (l n : ℕ)
    (h : ∀ x ∈ J, fits next w Eq l n x) :
    (∑ x ∈ J, mass x * paths next w l x) =
      (∑ x ∈ J, mass x) * ((l.factorial : ℝ) * (n.choose l : ℝ)) := by
  rw [← Nat.cast_mul, ← Nat.descFactorial_eq_factorial_mul_choose, sum_mul]
  exact sum_congr rfl (fun x hx =>
    congrArg (mass x * ·) (exactMass next w l n x (h x hx)))

-- The pop formula requires the shorter constant moment.
theorem pop (long short posLong posShort delta : ℝ)
    (markers : long = short + delta) (position : posLong = posShort + short) :
    posLong - (long - delta) = posShort ∧ posLong - long = posShort - delta := by
  constructor <;> linarith only [markers, position]


-- All equalities concern one fixed external conditioning. The common
-- weights can be obtained separately for each pair of tuple outcomes.
theorem changeIndex (old new : Finset ℕ) (p q f g : ℕ → ℝ) (a : ℕ → ℕ → ℝ)
    (rows : ∀ i ∈ old, ∑ j ∈ new, a i j = p i)
    (cols : ∀ j ∈ new, ∑ i ∈ old, a i j = q j)
    (agree : ∀ i ∈ old, ∀ j ∈ new, a i j ≠ 0 → f i = g j) :
    ∑ i ∈ old, p i * f i = ∑ j ∈ new, q j * g j := by
  calc
    _ = ∑ i ∈ old, ∑ j ∈ new, a i j * g j := by
      refine sum_congr rfl (fun i hi => ?_)
      rw [← rows i hi, sum_mul]
      refine sum_congr rfl (fun j hj => ?_)
      by_cases h : a i j = 0
      · simp [h]
      · rw [agree i hi j hj h]
    _ = _ := by
      rw [sum_comm]
      refine sum_congr rfl (fun j hj => ?_)
      rw [← cols j hj, sum_mul]

-- Only arithmetic, assuming the observation decompositions in the text.
theorem allowance (a j m L : ℕ)
    (charge : a = j + 10 + 10000*(m+10)*(L+1)) :
    j+1+(m+10)*(L+1) ≤ a ∧
    a+(m+20)*(L+1) ≤ 3*a ∧
    3*a+1000*(3*m+31)*(L+1) ≤ 10*a := by
  subst a
  simp only [Nat.add_mul, Nat.mul_add, Nat.mul_one, Nat.mul_assoc]
  omega

theorem linearLevel (a j m L t d : ℕ)
    (charge : a = j + 10 + 10000*(m+10)*(L+1))
    (markers : (m+10)*t ≤ 12*(j+1)) (strip : L+1 ≤ t*(11+2*d)) :
    10*a ≤ 10*(10+120000*(11+2*d))*(j+1) := by
  have h : (m+10)*(L+1) ≤ 12*(j+1)*(11+2*d) := by
    calc
      _ ≤ (m+10)*(t*(11+2*d)) := Nat.mul_le_mul_left _ strip
      _ = (m+10)*t*(11+2*d) := (Nat.mul_assoc _ _ _).symm
      _ ≤ _ := Nat.mul_le_mul_right _ markers
  subst a
  nlinarith only [h]

#print axioms changeIndex
#print axioms allowance
#print axioms linearLevel
#print axioms falling
#print axioms exactMass
#print axioms tailMass
#print axioms nearer
#print axioms pop
end AxisCheck
