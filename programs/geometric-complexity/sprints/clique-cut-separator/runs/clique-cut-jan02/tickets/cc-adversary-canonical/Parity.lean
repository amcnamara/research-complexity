import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CanonicalParity

/-- The new mismatch always goes to one side. Count twice every second
    mismatch on that side, looking only at the previous parity. -/
def pay : List Bool → ℕ × ℕ × ℕ
  | [] => (0, 0, 0)
  | s :: rest =>
    let (p, q, v) := pay rest
    if s then (1 - p, q, v + 2*p) else (p, 1 - q, v + 2*q)

theorem telescope (xs : List Bool) :
    let (p, q, v) := pay xs
    p ≤ 1 ∧ q ≤ 1 ∧ v + p + q = xs.length := by
  induction xs with
  | nil => simp [pay]
  | cons s xs ih =>
    rcases h : pay xs with ⟨p,q,v⟩
    cases s <;> simp [pay, h] at ih ⊢ <;> omega

/-- Odd lists have one unmatched unit under every partition. -/
theorem odd_exact (xs : List Bool) (ho : xs.length % 2 = 1) :
    (pay xs).2.2 + 1 = xs.length := by
  have ht := telescope xs
  rcases h : pay xs with ⟨p,q,v⟩
  rw [h] at ht
  have he : ∀ ys : List Bool, (pay ys).2.2 % 2 = 0 := by
    intro ys
    induction ys with
    | nil => decide
    | cons s ys ih =>
      rcases hy : pay ys with ⟨a,b,c⟩
      cases s <;> simp [pay, hy] at ih ⊢ <;> omega
  specialize he xs
  simp [h] at ht he ⊢
  omega

/-- A selected bit mask and its complement have the same parity on
    even lists. A toggle there changes the common parity. -/
theorem toggle_mean (h e u : ℝ) :
    (h - 2*e*u + (h - 2*e*(1-u))) / 2 = h-e := by ring

/-- Mixing a uniformly accurate table on the exceptional cells with
    two elementary ones gives pointwise lower and upper payments. -/
theorem sandwich (h e t a : ℝ) (hh : 2 ≤ h) (he : 0 ≤ e)
    (ht : 0 ≤ t) (ht' : t ≤ 1) (ha : h-e-t*e ≤ a) (hb : a ≤ h-e+t*e) :
    (1-t)*a + t*((1-e)*h) ≤ h-e ∧
    h-e ≤ (1-t)*a + t*h ∧
    ((1-t)*a + t*h) - ((1-t)*a + t*((1-e)*h)) = t*e*h := by
  have h0 := mul_nonneg ht he
  have h1 := mul_nonneg ht h0
  constructor
  · linarith [mul_le_mul_of_nonneg_left hb (sub_nonneg.mpr ht'),
      mul_le_mul_of_nonneg_left hh h0]
  constructor
  · linarith [mul_le_mul_of_nonneg_left ha (sub_nonneg.mpr ht')]
  · ring

#print axioms telescope
#print axioms odd_exact
#print axioms toggle_mean
#print axioms sandwich
end CanonicalParity
