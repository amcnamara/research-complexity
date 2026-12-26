import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Max
import Mathlib.Tactic.Linarith

namespace Carriers
open Finset

/-- The reversible reshuffle has the desired marginal, with mass lost
    only on the insufficient profiles. No conditional winner is sampled. -/
theorem reshuffle {P : Type} [Fintype P] (k : P → P → ℝ) (w : P → ℝ)
    (symm : ∀ p q, k p q = k q p)
    (rows : ∀ p, ∑ q, k p q = w p) (q : P) :
    ∑ p, k p q = w q := by
  rw [← rows q]
  exact sum_congr rfl fun p _ => symm p q

/-- Collect the probabilities of hitting the winning index and passing
    the conflict test, integrating over all initial profiles. -/
theorem pay {J P : Type} [Fintype J] [Fintype P]
    (w : P → ℝ) (win : P → J) (hit : J → P → P → ℝ)
    (k : J → P → P → ℝ) (mass : 1/2 ≤ ∑ q, w q)
    (pos : ∀ j p q, 0 ≤ hit j p q)
    (symm : ∀ j p q, k j p q = k j q p)
    (rows : ∀ q, w q ≤ ∑ p, k (win q) q p)
    (available : ∀ p q, k (win q) p q ≤ 2 * hit (win q) p q) :
    1/4 ≤ ∑ j, ∑ p, ∑ q, hit j p q := by
  have col (q : P) : w q ≤ 2 * ∑ j, ∑ p, hit j p q := by
    calc
      _ ≤ ∑ p, k (win q) q p := rows q
      _ ≤ ∑ p, 2 * hit (win q) p q := by
        apply sum_le_sum
        intro p _
        rw [symm]
        exact available p q
      _ ≤ _ := by
        rw [← mul_sum]
        exact mul_le_mul_of_nonneg_left (single_le_sum
          (fun j _ => sum_nonneg fun p _ => pos j p q) (mem_univ (win q))) (by norm_num)
  have h := sum_le_sum (s := univ) (fun q _ => col q)
  rw [← mul_sum, sum_comm (f := fun q j => ∑ p, hit j p q)] at h
  have rearrange : (∑ j, ∑ q, ∑ p, hit j p q) = ∑ j, ∑ p, ∑ q, hit j p q := by
    exact sum_congr rfl fun _ _ => sum_comm
  rw [rearrange] at h
  linarith

/-- The two changed rows swap total degrees, maintaining the joint
    capacity demand and all per-row cross bounds. -/
theorem swap (a b h z W : ℤ) (ha : -W ≤ a) (ha' : a ≤ W)
    (hb : -W ≤ b) (hb' : b ≤ W) (hl : 2*W ≤ h) (hu : h+2*W ≤ z) :
    0 ≤ h+b-a ∧ h+b-a ≤ z ∧ 0 ≤ h+a ∧ h+a ≤ z ∧
    (h+b-a)+(h+a) = h+(h+b) := by
  constructor
  · linarith
  constructor
  · linarith
  constructor
  · linarith
  constructor <;> linarith

/-- Average excess over the other clique vertices controls one anchor. -/
theorem anchor {V : Type} (s : Finset V) (ne : s.Nonempty)
    (excess : V → ℕ) (D : ℕ) (tot : ∑ i ∈ s, excess i ≤ D) :
    ∃ i ∈ s, s.card * excess i ≤ D := by
  obtain ⟨i, hi, hmin⟩ := s.exists_min_image excess ne
  refine ⟨i, hi, ?_⟩
  calc
    _ = ∑ _j ∈ s, excess i := by simp
    _ ≤ ∑ j ∈ s, excess j := sum_le_sum hmin
    _ ≤ D := tot

#print axioms reshuffle
#print axioms pay
#print axioms swap
#print axioms anchor
end Carriers
