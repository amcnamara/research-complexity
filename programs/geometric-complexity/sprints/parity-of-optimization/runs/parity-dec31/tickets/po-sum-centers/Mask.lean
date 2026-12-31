import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Abel

/- Pointwise arithmetic for the separation test. A signed expression a-b
   is carried by two positive slots. The comparison has one physical row. -/
namespace Separate
variable {E : Type} [AddCommGroup E]

theorem slots (a b c d : ℝ) :
    max (a+d) (c+b) - (b+d) = max (a-b) (c-d) ∧
    ((a+d) = (c+b) ↔ a-b = c-d) := by
  constructor
  · rcases le_total (a+d) (c+b) with h|h
    · rw [max_eq_right h, max_eq_right (show a-b ≤ c-d by linarith)]
      abel
    · rw [max_eq_left h, max_eq_left (show c-d ≤ a-b by linarith)]
      abel
  · constructor <;> intro h <;> linarith

theorem row (a b c d : E) :
    ((a+d) - (c+b) = (a-b) - (c-d)) ∧
    ((a+d) - (b+d) = a-b) ∧ ((c+b) - (b+d) = c-d) ∧
    ((a+c) - (b+d) = (a-b) + (c-d)) := by
  constructor
  · abel
  exact ⟨by abel, by abel, by abel⟩

theorem inactive (a b c d : E) (hl : a-b = 0) (hr : c-d = 0) :
    (a+d)-(c+b) = 0 ∧ (a+d)-(b+d) = 0 ∧ (c+b)-(b+d) = 0 ∧ (a+c)-(b+d) = 0 := by
  obtain ⟨u,v,w,z⟩ := row a b c d
  rw [u,v,w,z,hl,hr,sub_zero,add_zero]
  exact ⟨rfl,rfl,rfl,rfl⟩

/-- At every nonzero price one of the two shifts gives strict selection
    of the raw coordinate and offset, simultaneously for all coordinates. -/
theorem live (h t : ℝ) (hp : 0 < h) :
    (∀ x : ℝ, -h ≤ x → 0 < 2*h+4*t ∧ 0 < x+(2*h+4*t)) ∨
    (∀ x : ℝ, -h ≤ x → 0 < 2*h-4*t ∧ 0 < x+(2*h-4*t)) := by
  rcases le_total 0 t with ht|ht
  · left
    intro x hx
    constructor <;> linarith
  · right
    intro x hx
    constructor <;> linarith

/-- Start the running maximum at |t|. Strict domination makes every
    comparison strict in this scan, including on other zero coordinates. -/
theorem scan (t x : ℝ) (hx : |x| < |t|) :
    x < |t| ∧ -x < max |t| x ∧ max (max |t| x) (-x) = |t| := by
  have hx₁ := lt_of_le_of_lt (le_abs_self x) hx
  have hx₂ := lt_of_le_of_lt (neg_le_abs x) hx
  rw [max_eq_left hx₁.le, max_eq_left hx₂.le]
  exact ⟨hx₁,hx₂,rfl⟩

theorem quiet (t x : ℝ) (hx : |x| < |t|) :
    (0 < t ∧ 2*|t|-4*t < 0 ∧ x+(2*|t|-4*t) < 0) ∨
    (t < 0 ∧ 2*|t|+4*t < 0 ∧ x+(2*|t|+4*t) < 0) := by
  have h := lt_of_le_of_lt (le_abs_self x) hx
  have nz := lt_of_le_of_lt (abs_nonneg x) hx
  rcases le_total 0 t with ht|ht
  · left
    rw [abs_of_nonneg ht] at *
    constructor <;> [linarith; constructor <;> linarith]
  · right
    rw [abs_of_nonpos ht] at *
    constructor <;> [linarith; constructor <;> linarith]

/-- Reversing a cut of block spins changes only the internal products
    across the cut, once the independent block signs are averaged. -/
theorem cut {I : Type} (edges : Finset I) (other : ℝ) (c : I → ℝ)
    (loss : other + ∑ e ∈ edges, (-c e) < other + ∑ e ∈ edges, c e) :
    ∃ e ∈ edges, 0 < c e := by
  rw [Finset.sum_neg_distrib] at loss
  by_contra! bad
  have h : ∑ e ∈ edges, c e ≤ 0 := Finset.sum_nonpos bad
  linarith

#print axioms slots
#print axioms row
#print axioms inactive
#print axioms live
#print axioms scan
#print axioms quiet
#print axioms cut
end Separate
