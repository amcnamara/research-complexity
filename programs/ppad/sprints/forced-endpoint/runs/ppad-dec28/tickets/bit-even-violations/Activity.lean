import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-!
Sign moment estimates for an activity of length 2N. Index zero is the
empty character. The slice identity gives rec. The window bound only
requires disjointness within each link.
-/
namespace Activity
open Finset

theorem halve (a b c δ N j : ℝ) (hδ : |2*δ| ≤ 1) (hj : 0 ≤ j)
    (h : 2*(j+1) ≤ 2*N-j) (rec : (2*N-j)*c = -(2*δ)*b - j*a) :
    |c| ≤ (1/2) * max |a| |b| := by
  have hpos : 0 < 2*N-j := by linarith
  have hmax : 0 ≤ max |a| |b| := (abs_nonneg _).trans (le_max_left _ _)
  apply le_of_mul_le_mul_left _ hpos
  calc
    _ = |-(2*δ)*b - j*a| := by rw [← rec, abs_mul, abs_of_pos hpos]
    _ ≤ |-(2*δ)*b| + |j*a| := abs_sub _ _
    _ ≤ 1 * max |a| |b| + j * max |a| |b| := by
      rw [abs_mul, abs_neg, abs_mul j a, abs_of_nonneg hj]
      exact add_le_add (mul_le_mul hδ (le_max_right _ _) (abs_nonneg _) zero_le_one)
        (mul_le_mul_of_nonneg_left (le_max_left _ _) hj)
    _ ≤ _ := by nlinarith [mul_le_mul_of_nonneg_right h hmax]

theorem decay (m : ℕ → ℝ) (L : ℕ)
    (h0 : |m 0| ≤ 1) (h1 : |m 1| ≤ 1)
    (step : ∀ i : ℕ, i+2 ≤ L → |m (i+2)| ≤ 1/2 * max |m i| |m (i+1)|)
    (j : ℕ) (hj : j ≤ L) :
    |m j| ≤ (1/2:ℝ)^(j/2) := by
  have bounds (k : ℕ) : (2*k ≤ L → |m (2*k)| ≤ (1/2:ℝ)^k) ∧
      (2*k+1 ≤ L → |m (2*k+1)| ≤ (1/2:ℝ)^k) := by
    induction k with
    | zero => simpa using And.intro h0 (fun _ : 1 ≤ L => h1)
    | succ k ih =>
      have even (hk : 2*k+2 ≤ L) : |m (2*k+2)| ≤ (1/2:ℝ)^(k+1) := by
        rw [pow_succ']
        exact (step (2*k) hk).trans (mul_le_mul_of_nonneg_left
          (max_le (ih.1 (by omega)) (ih.2 (by omega))) (by norm_num))
      rw [Nat.mul_succ]
      refine ⟨even, fun hk => ?_⟩
      have hprev : |m (2*k+2)| ≤ (1/2:ℝ)^k := by
        apply (even (by omega)).trans
        rw [pow_succ]
        exact mul_le_of_le_one_right (by positivity) (by norm_num)
      have s := step (2*k+1) (by omega)
      rw [show 2*k+1+2 = 2*k+2+1 by omega, show 2*k+1+1 = 2*k+2 by omega] at s
      rw [pow_succ']
      exact s.trans (mul_le_mul_of_nonneg_left (max_le (ih.2 (by omega)) hprev) (by norm_num))
  rcases bounds (j/2) with ⟨e, o⟩
  by_cases h : j = 2*(j/2)
  · simpa only [← h] using e (by omega)
  · have h' : j = 2*(j/2)+1 := by omega
    simpa only [← h'] using o (by omega)

theorem cheapWindow {I X : Type*} [DecidableEq X]
    (labels : Finset I) (win : I → Finset X) (marked : Finset X)
    (disj : Set.PairwiseDisjoint (labels : Set I) win)
    (has : labels.Nonempty) (q t : ℕ) (ht : t ≤ q)
    (budget : marked.card ≤ (q-t)*labels.card) :
    ∃ i ∈ labels, (win i ∩ marked).card + t ≤ q := by
  have pair : Set.PairwiseDisjoint (labels : Set I) (fun i => win i ∩ marked) := by
    intro i hi j hj hne
    exact Disjoint.mono inter_subset_left inter_subset_left (disj hi hj hne)
  have sub : labels.biUnion (fun i => win i ∩ marked) ⊆ marked := by
    intro x hx
    obtain ⟨i, _, h⟩ := mem_biUnion.mp hx
    exact (mem_inter.mp h).2
  have bound := (card_le_card sub).trans budget
  rw [card_biUnion pair] at bound
  by_contra fail
  have greater : (∑ _i ∈ labels, (q-t)) < ∑ i ∈ labels, (win i ∩ marked).card := by
    apply sum_lt_sum_of_nonempty has
    intro i hi
    have h : ¬(win i ∩ marked).card + t ≤ q := fun a => fail ⟨i, hi, a⟩
    omega
  rw [sum_const, smul_eq_mul, Nat.mul_comm] at greater
  exact (not_lt_of_ge bound) greater

#print axioms halve
#print axioms decay
#print axioms cheapWindow
end Activity
