import Mathlib.Combinatorics.SetFamily.Shatter
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/-! Independent check of the row selection in the panel lower bound. -/

namespace PanelCheck
open Finset

variable {ι : Type*} {D k : ℕ}

/-- With a nonnegative offset, its mean controls the count at level one.
The mean hypothesis is multiplied through by the row count and D. -/
theorem goodCount (rows : Finset (Finset ι)) (e : Finset ι → ℝ)
    (hzero : ∀ A ∈ rows, 0 ≤ e A)
    (hmean : (D : ℝ) * ∑ A ∈ rows, e A ≤ ((D : ℝ) - 1) * rows.card) :
    rows.card ≤ D * (rows.filter fun A => e A ≤ 1).card := by
  have h : ∑ A ∈ rows, (1 - e A) ≤ ∑ A ∈ rows, if e A ≤ 1 then (1 : ℝ) else 0 := by
    apply sum_le_sum
    intro A hA
    split
    · exact sub_le_self _ (hzero A hA)
    · exact sub_nonpos.mpr (le_of_not_ge ‹¬ e A ≤ 1›)
  rw [sum_sub_distrib, ← sum_filter, sum_const, sum_const, nsmul_eq_mul, nsmul_eq_mul,
      mul_one, mul_one] at h
  have h' := mul_le_mul_of_nonneg_left h (Nat.cast_nonneg (α := ℝ) D)
  have : (rows.card : ℝ) ≤ (D : ℝ) * (rows.filter fun A => e A ≤ 1).card := by
    linarith
  exact_mod_cast this

variable [DecidableEq ι] [Fintype ι]

/-- Each shattered set of size below k carries weight at least 2^(3k+1).
Summing over all sets instead gives exactly 3^(4k). -/
theorem noTrace (m : Fintype.card ι = 4 * k) (F : Finset (Finset ι))
    (h : ¬ ∃ K : Finset ι, K.card = k ∧ F.Shatters K) :
    F.card * 2 ^ (3*k + 1) ≤ 3 ^ (4*k) := by
  calc
    _ ≤ F.shatterer.card * 2 ^ (3*k + 1) :=
      Nat.mul_le_mul_right _ F.card_le_card_shatterer
    _ = ∑ _ ∈ F.shatterer, 2 ^ (3*k + 1) := by simp
    _ ≤ ∑ t ∈ F.shatterer, 2 ^ (4*k - t.card) := by
      apply sum_le_sum
      intro t ht
      have small : t.card < k := by
        by_contra! ge
        obtain ⟨K, hK, eq⟩ := exists_subset_card_eq ge
        exact h ⟨K, eq, (mem_shatterer.mp ht).mono_right hK⟩
      exact Nat.pow_le_pow_right (by decide) (by omega)
    _ ≤ ∑ t : Finset ι, 2 ^ (4*k - t.card) :=
      sum_le_sum_of_subset_of_nonneg (subset_univ _) (fun _ _ _ => Nat.zero_le _)
    _ = _ := by
      simpa [m] using Fintype.sum_pow_mul_eq_add_pow ι (1 : ℕ) 2

/-- Integer comparison at the assigned ceiling. -/
theorem rate (hk : 0 < k) (hD : D^24 ≤ 2^k) :
    D * 3^(4*k) < (2^(4*k) - 1) * 2^(3*k+1) := by
  have h : D * 3^(4*k) < 2^(7*k) := by
    by_contra! le
    have comp : (2^(7*k))^24 ≤ 2^k * (3^(4*k))^24 :=
      (Nat.pow_le_pow_left le 24).trans (by rw [mul_pow]; exact Nat.mul_le_mul_right _ hD)
    have lt : (2 * (3^4)^24 : ℕ)^k < ((2^7)^24)^k :=
      Nat.pow_lt_pow_left (by norm_num) hk.ne'
    rw [mul_pow, pow_right_comm (3^4 : ℕ) 24 k, pow_right_comm (2^7 : ℕ) 24 k] at lt
    rw [pow_mul 3 4 k, pow_mul 2 7 k] at comp
    exact (not_lt_of_ge comp) lt
  have h2 : 2 ≤ 2 ^ (4*k) := by
    simpa using Nat.pow_le_pow_right (n := 2) (by decide) (i := 1) (j := 4*k) (by omega)
  calc
    _ < 2^(7*k) := h
    _ = 2^(4*k) * 2^(3*k) := by rw [← pow_add, show 7*k = 4*k + 3*k by omega]
    _ ≤ ((2^(4*k) - 1) * 2) * 2^(3*k) := Nat.mul_le_mul_right _ (by omega)
    _ = _ := by rw [Nat.mul_assoc, pow_succ, Nat.mul_comm 2 (2^(3*k))]

/-- The empty trace also comes from a nonempty row. -/
theorem trace (m : Fintype.card ι = 4 * k) (hk : 0 < k) (hD : D^24 ≤ 2^k)
    (e : Finset ι → ℝ)
    (hzero : ∀ A ∈ (univ : Finset (Finset ι)).erase ∅, 0 ≤ e A)
    (hmean : (D : ℝ) * ∑ A ∈ (univ : Finset (Finset ι)).erase ∅, e A ≤
      ((D : ℝ) - 1) * ((univ : Finset (Finset ι)).erase ∅).card) :
    ∃ K : Finset ι, K.card = k ∧
      ∀ T ⊆ K, ∃ A : Finset ι, A ≠ ∅ ∧ e A ≤ 1 ∧ K ∩ A = T := by
  let rows := (univ : Finset (Finset ι)).erase ∅
  let F := rows.filter fun A => e A ≤ 1
  have lower : 2^(4*k) - 1 ≤ D * F.card := by
    have hc : rows.card = 2^(4*k) - 1 := by
      simp [rows, card_erase_of_mem, m]
    rw [← hc]
    exact goodCount rows e hzero hmean
  have full : ∃ K : Finset ι, K.card = k ∧ F.Shatters K := by
    by_contra h
    apply not_le.mpr (rate hk hD)
    calc
      _ ≤ D * F.card * 2^(3*k+1) := Nat.mul_le_mul_right _ lower
      _ ≤ _ := by rw [Nat.mul_assoc]; exact Nat.mul_le_mul_left D (noTrace m F h)
  obtain ⟨K, size, shattered⟩ := full
  refine ⟨K, size, ?_⟩
  intro T hT
  obtain ⟨A, hA, hit⟩ := shattered hT
  exact ⟨A, (mem_erase.mp (mem_filter.mp hA).1).1, (mem_filter.mp hA).2, hit⟩

#print axioms PanelCheck.trace

end PanelCheck
