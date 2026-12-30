import Mathlib.Data.Real.Archimedean
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
open Finset

namespace RadiusCheck

/-- In a group with errors e = z - v, total error is nonpositive
    and each shortfall is at most d. One positive position saves 2d.
    Set D to zero on a pair. -/
theorem group {I : Type} [Fintype I] (e : I → ℝ) (d D : ℝ)
    (hd : 0 ≤ d) (hD : 0 ≤ D) (short : ∀ i, -d ≤ e i)
    (total : ∑ i, e i ≤ 0) (size : (Fintype.card I : ℝ) ≤ 2+D) :
    ∑ i, |e i| ≤ (Fintype.card I + D)*d := by
  classical
  by_cases h : ∃ i, 0 < e i
  · obtain ⟨i, hi⟩ := h
    have bound : ∑ j, (|e j| - e j) ≤ ∑ j, (2*d - if i = j then 2*d else 0) := by
      apply Finset.sum_le_sum
      intro j _
      by_cases hj : i = j
      · subst j
        simp [abs_of_pos hi]
      · rw [if_neg hj, sub_zero]
        exact sub_le_iff_le_add.mpr (abs_le'.mpr ⟨by linarith, by linarith [short j]⟩)
    simp only [Finset.sum_sub_distrib, Finset.sum_const, Finset.card_univ, nsmul_eq_mul,
      Finset.sum_ite_eq, Finset.mem_univ, if_true] at bound
    linarith [mul_le_mul_of_nonneg_right size hd]
  · push_neg at h
    have b : ∑ j, |e j| ≤ ∑ _j : I, d :=
      Finset.sum_le_sum fun j _ => abs_le.mpr ⟨short j, (h j).trans hd⟩
    rw [Finset.sum_const, Finset.card_univ, nsmul_eq_mul] at b
    linarith [mul_nonneg hD hd]

/-- Complementing the line bit turns an upper cell into a lower one.
    The next two equalities are the summands of the whole and part slacks. -/
theorem complement (z v u s q : ℝ) (hu : z ≤ u) (hv : z ≤ v) :
    0 ≤ v-z ∧ (s-u)+v-s ≤ v-z ∧
    (s-u)-(v-z) = z-(u+v-s) ∧ v-(v-z) = z ∧
    |(v-z)-(1-q)*v| = |z-q*v| := by
  refine ⟨by linarith, by linarith, by ring, by ring, ?_⟩
  rw [show (v-z)-(1-q)*v = -(z-q*v) by ring, abs_neg]

noncomputable def pairs (k : ℕ) (D : ℝ) : ℕ := ⌈((k:ℝ) - D - 2) / 2⌉₊

theorem more {k : ℕ} {D : ℝ} (pos : 0 < pairs k D) :
    D + 2 < k ∧ 2 * (pairs k D : ℝ) < (k:ℝ) - D := by
  unfold pairs at *
  have h := Nat.ceil_pos.mp pos
  constructor <;> linarith [Nat.ceil_lt_add_one h.le]

/-- After paying for the pairs there is a nonempty remainder of size
    at most D+2, including at integer thresholds and D = 0. -/
theorem rest (k : ℕ) (D : ℝ) (hk : 0 < k) (hd : 0 ≤ D) :
    2 * pairs k D < k ∧ (k:ℝ) - 2 * pairs k D ≤ D + 2 := by
  constructor
  · by_cases h : 0 < pairs k D
    · have b : (2:ℝ) * pairs k D < k := by linarith [(more h).2]
      exact_mod_cast b
    · omega
  · unfold pairs
    linarith [Nat.le_ceil (((k:ℝ) - D - 2)/2)]

/-- Both color sizes differ by at most one. If either needs a pair,
    both sizes exceed D, so the same linear bound applies to both. -/
theorem twoColors (k l : ℕ) (D : ℝ) (hkl : k ≤ l+1) (hlk : l ≤ k+1) :
    (pairs k D : ℝ) + pairs l D ≤ max 0 (((k:ℝ)+l)/2 - D) := by
  have side (t : ℕ) (h : D ≤ t) : 2 * (pairs t D : ℝ) ≤ (t:ℝ) - D := by
    rcases Nat.eq_zero_or_pos (pairs t D) with e | e
    · rw [e, Nat.cast_zero]
      linarith
    exact (more e).2.le
  by_cases h : 0 < pairs k D ∨ 0 < pairs l D
  · have a : (k:ℝ) ≤ l+1 := by exact_mod_cast hkl
    have b : (l:ℝ) ≤ k+1 := by exact_mod_cast hlk
    have good : D ≤ k ∧ D ≤ l := by
      rcases h with h | h <;> constructor <;> linarith [(more h).1]
    exact le_trans (by linarith [side k good.1, side l good.2]) (le_max_right _ _)
  · have z : pairs k D = 0 ∧ pairs l D = 0 := by omega
    rw [z.1, z.2, Nat.cast_zero, add_zero]
    exact le_max_left _ _

#print axioms group
#print axioms complement
#print axioms rest
#print axioms twoColors
end RadiusCheck
