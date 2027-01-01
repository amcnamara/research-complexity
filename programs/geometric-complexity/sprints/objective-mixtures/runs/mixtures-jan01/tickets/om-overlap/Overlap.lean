import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Finite payments in the adjacent-cell argument. The choice of test
   families, combinatorial counting and cell geometry remain informal. -/
namespace Overlap
open Finset

variable {ι : Type*}

theorem freshLarge (s old : Finset ι) (f : ι → ℝ) (t : ℝ)
    (ht : 0 ≤ t) (hold : ∀ i ∈ old, f i ≤ 0)
    (h : (s.card : ℝ) * t < ∑ i ∈ s, f i) :
    ∃ i ∈ s, i ∉ old ∧ t < f i := by
  by_contra bad
  have upper : ∀ i ∈ s, f i ≤ t := by
    intro i hi
    by_contra! gt
    exact bad ⟨i, hi, fun hio => not_lt_of_ge (hold i hio) (lt_of_le_of_lt ht gt), gt⟩
  have hh := sum_le_sum upper
  rw [sum_const, nsmul_eq_mul] at hh
  exact not_le_of_gt h hh

theorem opposite (s old : Finset ι) (pay : ι → ℝ) (t : ℝ)
    (ht : 0 ≤ t) (hold : ∀ i ∈ old, pay i = 0)
    (hs : ∑ i ∈ s, pay i = 0)
    (i : ι) (hi : i ∈ s) (hlarge : (s.card : ℝ)*t < pay i) :
    ∃ j ∈ s, j ∉ old ∧ j ≠ i ∧ pay j < -t := by
  classical
  have hneg : (s.erase i).card * t < ∑ j ∈ s.erase i, -pay j := by
    have sub : ((s.erase i).card : ℝ) ≤ s.card := by
      exact_mod_cast card_le_card (erase_subset i s)
    rw [sum_neg_distrib, sum_erase_eq_sub hi, hs, zero_sub, neg_neg]
    exact (mul_le_mul_of_nonneg_right sub ht).trans_lt hlarge
  obtain ⟨j,hj,hjo,hj'⟩ := freshLarge _ old _ _ ht
    (by intro k hk; simp only [hold k hk, neg_zero, le_refl]) hneg
  exact ⟨j,(mem_erase.mp hj).2,hjo,(mem_erase.mp hj).1,by linarith⟩

theorem freshDrop (s old : Finset ι) (start finish : ι → ℝ)
    (hn : ∀ i ∈ old, 0 ≤ finish i) (hz : ∀ i ∈ old, start i = 0)
    (h : ∑ i ∈ s, finish i < ∑ i ∈ s, start i) :
    ∃ i ∈ s, i ∉ old ∧ finish i < start i := by
  obtain ⟨i,hi,hio,hp⟩ := freshLarge s old (fun i => start i - finish i) 0
    le_rfl (by intro k hk; simpa only [hz k hk, zero_sub, neg_nonpos] using hn k hk)
    (by rw [sum_sub_distrib, mul_zero]; exact sub_pos.mpr h)
  exact ⟨i, hi, hio, sub_pos.mp hp⟩

theorem firstEdge (p n p' n' q t : ℝ)
    (hp : t < p) (hn : n < -t) (h : q ≤ t)
    (hu : p' ≤ q) (hl : -q ≤ n') :
    0 < p - p' ∧ n - n' < 0 := by
  constructor <;> linarith

theorem vanishing (s : Finset ι) (f : ι → ℝ)
    (hn : ∀ i ∈ s, 0 ≤ f i) (h : ∑ i ∈ s, f i = 0) :
    ∀ i ∈ s, f i = 0 := (sum_eq_zero_iff_of_nonneg hn).mp h

/-- Paid changes along a path telescope separately at each coordinate.
    Apply also to a positive or a negative part of a profile. -/
theorem path (f : ℕ → ℝ) (n : ℕ) :
    ∑ i ∈ range n, (f i - f (i+1)) = f 0 - f n := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ, ih]
    ring

#print axioms freshLarge
#print axioms opposite
#print axioms freshDrop
#print axioms firstEdge
#print axioms vanishing
#print axioms path
end Overlap
