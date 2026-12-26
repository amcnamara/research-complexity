import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace OrderingScales
open Finset

/-- At exact charge k, a star of extra edges avoiding the old graph's
vertices at its center must pay for every one of its distinct leaves. -/
theorem sourceBudget {V : Type*} [DecidableEq V] (F : V → V → Prop)
    (k : ℕ) (v : V) (J A : Finset V)
    (avoids : ∀ x y, F x y → x ≠ v ∧ y ≠ v)
    (cost : ∀ B : Finset V, (∀ x y, F x y → x ∈ B ∨ y ∈ B) → k ≤ B.card)
    (covered : ∀ x y, F x y → x ∈ A ∨ y ∈ A)
    (star : ∀ y ∈ J, v ∈ A ∨ y ∈ A) (size : A.card ≤ k) :
    v ∉ A ∧ J.card ≤ k := by
  have out : v ∉ A := by
    intro hv
    have old : k ≤ (A.erase v).card := by
      apply cost
      intro x y h
      exact (covered x y h).imp (fun hx => mem_erase.mpr ⟨(avoids x y h).1, hx⟩)
        (fun hy => mem_erase.mpr ⟨(avoids x y h).2, hy⟩)
    exact (not_lt_of_ge (size.trans old)) (card_erase_lt_of_mem hv)
  exact ⟨out, (card_le_card (show J ⊆ A from
    fun y hy => (star y hy).resolve_left out)).trans size⟩

/-- In factorial units the binomial factors in the response estimate cost
at most one. -/
theorem rescale {u k : ℕ} (hk : k ≤ u) {v : ℝ} (hv : 0 ≤ v) :
    (u.choose k : ℝ) * v / u.factorial ≤ v / k.factorial := by
  have h : u.choose k * k.factorial ≤ u.factorial := by
    calc
      _ ≤ u.choose k * k.factorial * (u-k).factorial :=
        Nat.le_mul_of_pos_right _ (Nat.factorial_pos _)
      _ = u.factorial := Nat.choose_mul_factorial_mul_factorial hk
  have hr : (u.choose k : ℝ) * k.factorial ≤ u.factorial := by exact_mod_cast h
  have hu : (0 : ℝ) < u.factorial := by exact_mod_cast Nat.factorial_pos u
  have hp : (0 : ℝ) < k.factorial := by exact_mod_cast Nat.factorial_pos k
  rw [div_le_div_iff₀ hu hp, mul_comm _ v, mul_assoc]
  exact mul_le_mul_of_nonneg_left hr hv

/-- The accumulated mass through the first n budgets grows geometrically
in the normalized coupling bound, with no factor exponential in n². -/
theorem forward (V : ℕ → ℝ) (A Z : ℝ) (ha : 0 ≤ A) (n : ℕ)
    (step : ∀ u < n, V u ≤ A * (Z + ∑ k ∈ range u, V k)) :
    Z + ∑ k ∈ range n, V k ≤ (1 + A)^n * Z := by
  induction n with
  | zero => simp
  | succ n ih =>
    have prev := ih (fun u hu => step u (Nat.lt_succ_of_lt hu))
    have h := step n (Nat.lt_succ_self _)
    rw [sum_range_succ, ← add_assoc, pow_succ, mul_comm _ (1+A), mul_assoc]
    exact (show _ ≤ (1+A) * (Z + ∑ k ∈ range n, V k) by
      linarith only [h]).trans (mul_le_mul_of_nonneg_left prev (by linarith))

/-- Absorb the total error contributed by deleting sources. -/
theorem absorb {S C Z ε : ℝ} (hs : 0 ≤ S) (small : C * ε ≤ 1/2)
    (pre : S ≤ C * (Z + ε * S)) : S ≤ 2 * C * Z := by
  linarith only [pre, mul_le_mul_of_nonneg_right small hs]

#print axioms sourceBudget
#print axioms rescale
#print axioms forward
#print axioms absorb
end OrderingScales
