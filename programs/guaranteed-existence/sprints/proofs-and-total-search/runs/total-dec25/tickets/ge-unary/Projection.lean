import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Order.Ring.Abs
import Mathlib.Data.Int.Basic
import Mathlib.Tactic.Ring

/-! The projection argument for any family of column functions on a Boolean
cube (or another assignment space). The three row evaluations per stage
are hypotheses. The CNF construction and those evaluations are in degree.md. -/
namespace UnaryProjection

theorem growth (a : ℕ → ℤ) (t : ℕ)
    (step : ∀ i < t, a (i + 1) = 1 - 2 * a i) :
    (2 : ℤ)^t ≤ 3 * |a t| + 1 := by
  have h : (2 : ℤ)^t ≤ |3 * a t - 1| := by
    induction t with
    | zero =>
      rw [pow_zero, abs_eq_max_neg]
      omega
    | succ n ih =>
      specialize ih (fun i hi => step i (by omega))
      rw [pow_succ, step n (by omega),
        show (3 : ℤ) * (1 - 2 * a n) - 1 = (3 * a n - 1) * (-2) by ring, abs_mul]
      rw [show |(-2 : ℤ)| = 2 by decide]
      omega
  rw [abs_eq_max_neg] at h ⊢
  omega

variable {J X : Type}

def row (S : Finset J) (V : J → X → ℤ) (x : X) (T : Finset J) : Prop :=
  T ⊆ S ∧ (∀ j ∈ T, V j x = 1) ∧ (∀ j ∈ S, j ∉ T → V j x = 0)

theorem restrict (S : Finset J) (V : J → X → ℤ) (w : J → ℤ)
    (h : ∀ x, ∑ j ∈ S, w j * V j x = 1)
    (x : X) (T : Finset J) (ev : row S V x T) : ∑ j ∈ T, w j = 1 := by
  calc
    _ = ∑ j ∈ T, w j * V j x := Finset.sum_congr rfl fun j hj => by rw [ev.2.1 j hj, mul_one]
    _ = ∑ j ∈ S, w j * V j x := Finset.sum_subset ev.1 fun j hj hn => by
      rw [ev.2.2 j hj hn, mul_zero]
    _ = 1 := h x

theorem projected [DecidableEq J] (S : Finset J) (V : J → X → ℤ) (w : J → ℤ)
    (h : ∀ x, ∑ j ∈ S, w j * V j x = 1)
    (t : ℕ) (a b c : ℕ → J) (p q r : ℕ → X)
    (rows : ∀ i < t, a i ≠ c i ∧ b i ≠ c i ∧ a i ≠ b i ∧
      a i ≠ a (i + 1) ∧ b i ≠ a (i + 1) ∧
      row S V (p i) {a i, c i} ∧ row S V (q i) {b i, c i} ∧
      row S V (r i) {a i, b i, a (i + 1)}) :
    (2 : ℤ)^t ≤ 3 * |w (a t)| + 1 := by
  apply growth (fun i => w (a i)) t
  intro i hi
  obtain ⟨ac, bc, ab, aa, ba, hp, hq, hr⟩ := rows i hi
  have u := restrict S V w h _ _ hp
  have v := restrict S V w h _ _ hq
  have z := restrict S V w h _ _ hr
  simp [ac, bc, ab, aa, ba] at u v z
  omega

#print axioms projected
end UnaryProjection
