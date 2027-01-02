import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Local identities for projection of a safe symmetric transition. -/
namespace Disclosure
open Finset

def mixed (pp pn np nn : ℝ) : ℝ := pp - pn - np + nn

/-- Two rows of the first child reinserted at either mate.
    The common triple equates the weighted cross entries.
    A zero mixed difference on the minus branch gives exact recovery. -/
theorem recover (pp pn np nn a b c d e f g h u v : ℝ)
    (one : u*a = pp) (two : u*b = pn)
    (three : v*g = np) (four : v*h = nn)
    (sym1 : u*c = v*e) (sym2 : u*d = v*f)
    (zero : mixed e f g h = 0) :
    u * mixed a b c d = mixed pp pn np nn := by
  unfold mixed at *
  have vz : v * (e - f - g + h) = 0 := by rw [zero, mul_zero]
  rw [mul_add, mul_sub, mul_sub, one, two, sym1, sym2, ← three, ← four]
  linarith only [vz]

/-- In a nonnegative profile, a deterministic option saturates every
    corresponding pair coefficient by the two group totals. -/
theorem saturated {I : Type*} (s : Finset I) (b y : I → ℝ) (m : ℝ)
    (cap : ∀ i ∈ s, y i ≤ b i)
    (one : ∑ i ∈ s, b i = m) (two : ∑ i ∈ s, y i = m)
    (i : I) (hi : i ∈ s) : y i = b i := by
  by_contra h
  have lt : ∑ j ∈ s, y j < ∑ j ∈ s, b j :=
    sum_lt_sum cap ⟨i, hi, lt_of_le_of_ne (cap i hi) h⟩
  linarith

/-- A zero pair entry remains zero in every positive summand. -/
theorem inheritZero {I : Type*} (s : Finset I) (w y : I → ℝ)
    (hw : ∀ i ∈ s, 0 < w i) (hy : ∀ i ∈ s, 0 ≤ y i)
    (hz : ∑ i ∈ s, w i * y i = 0)
    (i : I) (hi : i ∈ s) : y i = 0 := by
  by_contra h
  have hpos := mul_pos (hw i hi) (lt_of_le_of_ne (hy i hi) (Ne.symm h))
  have hle : w i * y i ≤ ∑ j ∈ s, w j * y j :=
    single_le_sum (f := fun j => w j * y j)
      (fun j hj => mul_nonneg (hw j hj).le (hy j hj)) hi
  linarith

/-- Disjoint groups encode two copies of the same event.
    Their intersections with a third event follow from two cut inequalities.
    The variables are in arbitrary common mass units. -/
theorem copy (m p q r x y : ℝ) (same : p = q)
    (cut₁ : 0 ≤ m - p - (m-q) - r + x + (r-y))
    (cut₂ : 0 ≤ m - (m-p) - q - r + (r-x) + y) :
    x = y := by linarith

/-- Propagation for a fixed external event of mass r. Each switch
    either copies its intersection mass or takes the complementary mass. -/
def advance (r x : ℝ) : List Bool → ℝ
  | [] => x
  | a :: l => advance r (if a then r - x else x) l

def parity : List Bool → Bool
  | [] => false
  | a :: l => xor a (parity l)

theorem propagation (r x : ℝ) (l : List Bool) :
    advance r x l = if parity l then r-x else x := by
  induction l generalizing x with
  | nil => rfl
  | cons a l ih =>
    rw [advance, ih, parity]
    cases a <;> cases parity l <;> simp

#print axioms recover
#print axioms saturated
#print axioms inheritZero
#print axioms copy
#print axioms propagation
end Disclosure
