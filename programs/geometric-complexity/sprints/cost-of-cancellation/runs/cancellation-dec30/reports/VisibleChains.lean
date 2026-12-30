import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace VisibleChains

/-- The strict threshold rule at every length, including the two boundaries. -/
theorem threshold (t a : ℕ) (z : ℝ) (bit : z = 0 ∨ z = 1) :
    let w : ℝ := 2 * (t : ℝ) + 1 - 2 * (a : ℝ)
    w * z ≤ max w 0 ∧ (w * z = max w 0 ↔ z = if a ≤ t then 1 else 0) := by
  dsimp only
  by_cases h : a ≤ t
  · have ht : (a : ℝ) ≤ (t : ℝ) := by exact_mod_cast h
    have hp : 0 < 2 * (t : ℝ) + 1 - 2 * (a : ℝ) := by linarith
    rw [if_pos h, max_eq_left hp.le]
    rcases bit with rfl | rfl
    · simp [hp.le, ne_of_lt hp]
    · simp
  · have ht : (t : ℝ) + 1 ≤ (a : ℝ) := by exact_mod_cast Nat.lt_of_not_ge h
    have hn : 2 * (t : ℝ) + 1 - 2 * (a : ℝ) < 0 := by linarith
    rw [if_neg h, max_eq_right hn.le]
    rcases bit with rfl | rfl
    · simp
    · simp [hn.le, ne_of_lt hn]

/-- Penalty for a missing predecessor after dropping nonnegative increments. -/
theorem skip {p q s d h : ℝ} (cap : s ≤ 2*p*q) (hd : 0 ≤ d)
    (cost : 1 ≤ h) (hn : 0 ≤ 2*p*q) : s-d-(2*p*q+1)*h ≤ -1 := by
  nlinarith

theorem productBit (a b c : ℝ) (ha : a = 0 ∨ a = 1)
    (hb : b = 0 ∨ b = 1) (hc : c = 0 ∨ c = 1) :
    0 ≤ a*b - 2*a*c - 2*b*c + 3*c ∧
    (a*b - 2*a*c - 2*b*c + 3*c = 0 ↔ c = a*b) := by
  rcases ha with rfl | rfl <;> rcases hb with rfl | rfl <;>
    rcases hc with rfl | rfl <;> norm_num

/-- A selected coordinate is free on the two adjacent prefixes. -/
theorem adjacent (j : ℕ) (hj : 0 < j) :
    (if j ≤ j-1 then (1:ℝ) else 0) = 0 ∧ (if j ≤ j then (1:ℝ) else 0) = 1 := by
  have h : ¬j ≤ j-1 := Nat.not_le.mpr (Nat.sub_lt hj Nat.one_pos)
  simp [h]

/-- The same point works for all rows whose variable part is flat. -/
theorem samePoint {V : Type*} (A : Set V) (base price height : V → ℝ)
    (x y : V) (hy : y ∈ A)
    (old : ∀ v ∈ A, base v = base x)
    (flat : ∀ v ∈ A, price v = price x)
    (low : ∀ v ∈ A, height x ≤ height v) (e : ℝ) (he : 0 ≤ e)
    (F : V → ℝ) (eq : ∀ v, F v = base v + e*(price v - height v))
    (top : ∀ v, F v ≤ F y) : ∀ v, F v ≤ F x := by
  intro v
  refine le_trans (top v) ?_
  rw [eq y, eq x, old y hy, flat y hy]
  exact add_le_add le_rfl (mul_le_mul_of_nonneg_left (sub_le_sub_left (low y hy) _) he)

/-- After subtracting the fixed height on a base word the scaled slack
is independent of the old height. -/
theorem payment (j e s : ℝ) :
    s - (s + e*(2*j-j^2-1)) = e*(1-j)^2 := by ring

/-- Fixed positive inequality slacks select exactly the observed optimizers. -/
theorem incidence (U V Z : ℝ) :
    (U+V-(U+Z) = 0) ↔ V = Z := by constructor <;> intro h <;> linarith

/-- A second possible anchor in an outstanding chain is ruled out
as soon as the anchors remain distinct on the observed set. -/
theorem recover {I V : Type*} (A : Set V) (read : I → V → ℝ) (data : V → ℝ)
    (a b : I) (ha : ∀ x ∈ A, ∀ y ∈ A, data x - data y = read a x - read a y)
    (hb : ∀ x ∈ A, ∀ y ∈ A, data x - data y = read b x - read b y)
    (sep : ∀ i j, i ≠ j → ∃ x ∈ A, ∃ y ∈ A, read i x - read i y ≠ read j x - read j y) :
    a = b := by
  by_contra h
  obtain ⟨x,hx,y,hy,hne⟩ := sep a b h
  exact hne ((ha x hx y hy).symm.trans (hb x hx y hy))

#print axioms threshold
#print axioms skip
#print axioms productBit
#print axioms adjacent
#print axioms samePoint
#print axioms payment
#print axioms incidence
#print axioms recover
end VisibleChains
