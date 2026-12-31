import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

/-! Local checks for the simultaneous price test in boundary.md.
Each index in the mixture names a physical positive position.
Repeated rival prices are allowed. -/
namespace SharedColumns

open Finset
variable {I K : Type*} [Fintype I]

/-- The rival chosen for position i need only be positive at i when
the original multiplier uses i. -/
noncomputable def blend (w : I → ℝ) (B : I → K → ℝ) (j : K) : ℝ :=
  ∑ i, w i * B i j

theorem dominates (u : I → ℝ) (A : I → I → ℝ)
    (un : ∀ i, 0 ≤ u i) (an : ∀ i j, 0 ≤ A i j)
    (rival : ∀ i, 0 < u i → 0 < A i i) (j : I) :
    u j ≤ blend (fun i => u i / A i i) A j := by
  have h : u j / A j j * A j j = u j := by
    rcases (un j).eq_or_lt with hz | hp
    · simp [← hz]
    · exact div_mul_cancel₀ _ (rival j hp).ne'
  unfold blend
  calc
    u j = u j / A j j * A j j := h.symm
    _ ≤ _ := single_le_sum
        (f := fun i => u i / A i i * A i j)
        (fun i _ => mul_nonneg (div_nonneg (un i) (an i i)) (an i j)) (mem_univ j)

theorem omitted (w : I → ℝ) (B : I → K → ℝ) (j : K)
    (avoid : ∀ i, w i ≠ 0 → B i j = 0) :
    blend w B j = 0 := by
  apply sum_eq_zero
  intro i _
  by_cases h : w i = 0
  · simp [h]
  · simp [avoid i h]

/-- Changing the order of summation preserves multiplicities on either lift. -/
theorem reading [Fintype K] (w : I → ℝ) (B : I → K → ℝ) (t : K → ℝ) :
    ∑ j, blend w B j * t j = ∑ i, w i * ∑ j, B i j * t j := by
  simp only [blend, sum_mul, mul_sum, mul_assoc]
  rw [sum_comm]

/-- At the marked word the competing losses are exactly their negative
losses. The premise is pointwise and holds on every negative column. -/
theorem surplus (u a t : I → ℝ) (d D : ℝ)
    (mark : ∑ i, u i * t i = 1 + d)
    (zero : ∑ i, a i * t i = D)
    (dom : ∀ i, u i ≤ a i) (tn : ∀ i, 0 ≤ t i) :
    1 + d ≤ D := by
  rw [← mark, ← zero]
  exact sum_le_sum (fun i _ => mul_le_mul_of_nonneg_right (dom i) (tn i))

/-- The entire unit must reappear in the remainder on every later word. -/
theorem remainder (a u s t : I → ℝ) (d D H : ℝ)
    (mark : ∑ i, u i * s i = 1 + d)
    (here : ∑ i, a i * s i = D)
    (later : ∑ i, a i * t i = H + D)
    (wins : ∑ i, u i * t i = d)
    (hn : 0 ≤ H) :
    1 ≤ (∑ i, (a i - u i) * t i) - ∑ i, (a i - u i) * s i := by
  simp only [sub_mul, sum_sub_distrib]
  linarith

/-- Prefix exclusions give a lower bound on distinct physical positions. -/
theorem distinct {n : ℕ} (idx : Fin n → K) (B : Fin n → K → ℝ)
    (diag : ∀ i, 0 < B i (idx i))
    (avoid : ∀ i j, j < i → B i (idx j) = 0) : Function.Injective idx := by
  intro i j h
  rcases lt_trichotomy i j with l|e|g
  · have a := avoid j i l
    rw [h] at a
    exact ((diag j).ne' a).elim
  · exact e
  · have a := avoid i j g
    rw [← h] at a
    exact ((diag i).ne' a).elim

theorem accounting {M b peaks slots bits m predictions : ℝ}
    (small : M ≤ b + peaks) (split : peaks ≤ 4 * slots)
    (sample : slots ≤ 2 * m * predictions)
    (code : m * predictions ≤ m * bits + b) :
    M ≤ 9*b + 8*m*bits := by linarith

#print axioms dominates
#print axioms omitted
#print axioms reading
#print axioms surplus
#print axioms remainder
#print axioms distinct
#print axioms accounting
end SharedColumns
