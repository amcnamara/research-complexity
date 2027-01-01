import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/-! Local identities and signed-to-positive transfer in spans.md. -/
namespace ExactSubset
open Finset
open scoped Classical
noncomputable section

theorem cycle (u v w z : ℕ)
    (hu : u = 0 ∨ u = 1) (hv : v = 0 ∨ v = 1)
    (hw : w = 0 ∨ w = 1) (hz : z = 0 ∨ z = 1) :
    let j := u*v + (1-v)*w + (1-w)*z + (1-z)*u + (1-u)
    j = 1 ∨ j = 2 := by
  rcases hu with rfl|rfl <;> rcases hv with rfl|rfl <;>
    rcases hw with rfl|rfl <;> rcases hz with rfl|rfl <;> decide

/-- The difference of two tables with matching one-bit marginalizations
is zero once it is zero at a single assignment. No sign assumptions. -/
theorem from_one {α : Type} [Fintype α] [DecidableEq α]
    (d : (α → Bool) → ℝ) (h : ∀ x i, d x + d (Function.update x i (!(x i))) = 0)
    (x : α → Bool) (hx : d x = 0) (y : α → Bool) : d y = 0 := by
  let patch (s : Finset α) := fun i => if i ∈ s then y i else x i
  have zero : ∀ s, d (patch s) = 0 := by
    intro s
    induction s using Finset.induction_on with
    | empty => simpa [patch] using hx
    | @insert a s _ ih =>
      have step : patch (insert a s) = Function.update (patch s) a (y a) := by
        funext i
        by_cases e : i = a
        · subst i
          simp [patch]
        · simp [patch, e]
      rw [step]
      by_cases e : y a = patch s a
      · rw [e, Function.update_eq_self]
        exact ih
      · have ef : y a = (!(patch s a)) := by
          cases ha : y a <;> cases hb : patch s a <;> simp_all
        rw [ef]
        have f := h (patch s) a
        linarith
  simpa [patch] using zero univ

def g (x : ℝ) := 1 - x + x * (x-1) / 2

theorem shifted (j f : ℝ) (hf : f = 0 ∨ f = 1) :
    g (j + (1-f)) = f * (1-j) + j*(j-1)/2 := by
  rcases hf with rfl|rfl <;> unfold g <;> ring

theorem product (a b : ℝ) (ha : a = 0 ∨ a = 1) (hb : b = 0 ∨ b = 1) :
    g (1 + a + b) = a*b := by
  rcases ha with rfl|rfl <;> rcases hb with rfl|rfl <;> unfold g <;> ring

theorem combine (H W j : ℝ) :
    H*(1-j) + W*(j*(j-1)/2) + (2*H-W)*(j*(j-1)/2) = H*(j-1)^2 := by ring

variable {J A V B : Type} [Fintype J] [Fintype A]

/-- One step size for the entire family. Keep every old positive weight positive. -/
theorem perturb (u : J → ℝ) (d : A → J → ℝ)
    (hu : ∀ j, 0 ≤ u j) (hd : ∀ a j, u j = 0 → 0 ≤ d a j) :
    ∃ ε : ℝ, 0 < ε ∧ ∀ a j, 0 ≤ u j + ε * d a j ∧
      (0 < u j → 0 < u j + ε * d a j) := by
  let r (i : A × J) := |d i.1 i.2| / u i.2
  have hr (i : A × J) : 0 ≤ r i := div_nonneg (abs_nonneg _) (hu _)
  let c : ℝ := 1 + ∑ i, r i
  have hc : 0 < c := add_pos_of_pos_of_nonneg zero_lt_one (sum_nonneg fun i _ => hr i)
  refine ⟨c⁻¹, inv_pos.mpr hc, ?_⟩
  intro a j
  rcases (hu j).eq_or_lt with h|h
  · rw [← h, zero_add]
    exact ⟨mul_nonneg (inv_pos.mpr hc).le (hd _ _ h.symm), fun hh => (lt_irrefl _ hh).elim⟩
  · have le : r (a,j) ≤ ∑ i, r i :=
      single_le_sum (f := r) (fun i _ => hr i) (mem_univ _)
    have lt : |d a j| / u j < c := lt_of_le_of_lt le (lt_one_add _)
    have l := (div_lt_iff₀ h).mp lt
    have p : 0 < u j + c⁻¹ * d a j := by
      apply pos_of_mul_pos_right _ hc.le
      rw [mul_add, ← mul_assoc, mul_inv_cancel₀ hc.ne', one_mul]
      linarith [neg_le_abs (d a j)]
    exact ⟨p.le, fun _ => p⟩

def pairing (x y : J → ℝ) := ∑ j, x j * y j

lemma blend (u d w : J → ℝ) (ε m : ℝ) :
    pairing (fun j => (u j + ε*d j) / m) w =
      (pairing u w + ε*pairing d w) / m := by
  unfold pairing
  simp only [div_eq_mul_inv, mul_sum, ← sum_add_distrib, sum_mul]
  exact sum_congr rfl fun _ _ => by ring

/-- The signed perturbations have zero total reading differences. After one
common step and rowwise normalization the same physical vertex still wins
and every target column has the prescribed value up to positive row scaling. -/
theorem actual (u : J → ℝ) (d : A → J → ℝ) (gap : V → J → ℝ) (loss : B → J → ℝ)
    (hu : ∀ j, 0 ≤ u j) (total : ∃ j, 0 < u j)
    (hd : ∀ a j, u j = 0 → 0 ≤ d a j)
    (winner : ∀ v, 0 ≤ pairing u (gap v))
    (invisible : ∀ a v, pairing (d a) (gap v) = 0)
    (tight : ∀ b, pairing u (loss b) = 0) :
    ∃ ε : ℝ, 0 < ε ∧ ∀ a, ∃ (m : ℝ) (p : J → ℝ), 0 < m ∧
      (∀ j, 0 ≤ p j) ∧ (∑ j, p j) = 1 ∧ (∀ v, 0 ≤ pairing p (gap v)) ∧
      ∀ b, pairing p (loss b) = ε * pairing (d a) (loss b) / m := by
  obtain ⟨ε, he, h⟩ := perturb u d hu hd
  refine ⟨ε, he, ?_⟩
  intro a
  let m := ∑ j, (u j + ε*d a j)
  obtain ⟨i, hi⟩ := total
  have hm : 0 < m := sum_pos' (fun j _ => (h a j).1) ⟨i, mem_univ _, (h a i).2 hi⟩
  refine ⟨m, fun j => (u j + ε*d a j)/m, hm,
    fun j => div_nonneg (h a j).1 hm.le, ?_, ?_, ?_⟩
  · simp only [div_eq_mul_inv, ← sum_mul]
    exact mul_inv_cancel₀ hm.ne'
  · intro v
    rw [blend, invisible, mul_zero, add_zero]
    exact div_nonneg (winner v) hm.le
  · intro b
    rw [blend, tight, zero_add]

#print axioms cycle
#print axioms from_one
#print axioms shifted
#print axioms product
#print axioms combine
#print axioms actual
end
end ExactSubset
