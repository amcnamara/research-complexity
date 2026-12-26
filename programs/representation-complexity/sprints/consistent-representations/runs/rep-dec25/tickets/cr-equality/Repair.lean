import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Max
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- The atoms in this application are joint block counts. The theorem allows
   arbitrary finite probability vectors, including zero entries and ties. -/
namespace CountRepair

open Finset

variable {ι : Type*} (s : Finset ι) (p q : ι → ℝ)

noncomputable def tv : ℝ := (∑ i ∈ s, |p i - q i|) / 2

theorem directed (hp : ∑ i ∈ s, p i = 1) (hq : ∑ i ∈ s, q i = 1) :
    tv s p q = ∑ i ∈ s, max (p i - q i) 0 := by
  have h : (∑ i ∈ s, |p i - q i|) =
      ∑ i ∈ s, (2 * max (p i - q i) 0 - (p i - q i)) := by
    refine sum_congr rfl fun i _ => ?_
    rcases le_total 0 (p i - q i) with hi|hi
    · rw [abs_of_nonneg hi, max_eq_left hi]
      ring
    · rw [abs_of_nonpos hi, max_eq_right hi]
      ring
  rw [sum_sub_distrib, ← mul_sum, sum_sub_distrib, hp, hq] at h
  unfold tv
  linarith

theorem tv_symm : tv s p q = tv s q p := by
  unfold tv
  exact congrArg (fun z : ℝ => z / 2) (sum_congr rfl fun _ _ => abs_sub_comm _ _)

variable [DecidableEq ι]

def shift (a : ℝ) (c : ι) (i : ι) : ℝ :=
  (1 - a) * q i + if i = c then a else 0

theorem normalized {c : ι} (hc : c ∈ s) (a : ℝ) (hq : ∑ i ∈ s, q i = 1) :
    ∑ i ∈ s, shift q a c i = 1 := by
  unfold shift
  rw [sum_add_distrib, ← mul_sum, hq, sum_ite_eq', if_pos hc]
  ring

theorem contract (hp : ∑ i ∈ s, p i = 1) (hq : ∑ i ∈ s, q i = 1)
    (hp0 : ∀ i ∈ s, 0 ≤ p i) (hq0 : ∀ i ∈ s, 0 ≤ q i)
    {a : ℝ} (ha : 0 ≤ a) (ha1 : a ≤ 1) {c : ι} (hc : c ∈ s)
    (hfit : a ≤ p c - q c) :
    tv s p (shift q a c) ≤ (1 - a) * tv s p q := by
  rw [tv_symm s p _, directed s _ p (normalized s q hc a hq) hp,
      tv_symm s p q, directed s q p hq hp, mul_sum]
  refine sum_le_sum fun i hi => max_le ?_ (mul_nonneg (sub_nonneg.mpr ha1) (le_max_right _ _))
  unfold shift
  by_cases h : i = c
  · subst i
    rw [if_pos rfl]
    exact le_trans (by nlinarith [mul_nonneg ha (hq0 c hc)] :
      (1 - a) * q c + a - p c ≤ 0) (mul_nonneg (sub_nonneg.mpr ha1) (le_max_right _ _))
  · rw [if_neg h]
    exact le_trans (by nlinarith [mul_nonneg ha (hp0 i hi)] :
      (1 - a) * q i + 0 - p i ≤ (1 - a) * (q i - p i))
      (mul_le_mul_of_nonneg_left (le_max_left _ _) (sub_nonneg.mpr ha1))

/-- A fixed mass a with (#s) a ≤ ε/2 works for every pair of profiles.
    Either the old law has enough slack or one atom suffices to create it. -/
theorem one_atom (hs : s.Nonempty)
    (hp : ∑ i ∈ s, p i = 1) (hq : ∑ i ∈ s, q i = 1)
    (hp0 : ∀ i ∈ s, 0 ≤ p i) (hq0 : ∀ i ∈ s, 0 ≤ q i)
    {a ε : ℝ} (ha : 0 < a) (ha2 : a ≤ 1/2) (he : 0 < ε)
    (hsize : s.card * a ≤ ε/2) (hd : tv s p q ≤ ε) :
    tv s p q ≤ (1 - a) * ε ∨
      ∃ c ∈ s, a ≤ p c - q c ∧ tv s p (shift q a c) ≤ (1 - a) * ε := by
  by_cases small : tv s p q ≤ ε/2
  · left
    nlinarith
  right
  obtain ⟨c, hc, hmax⟩ := s.exists_max_image (fun i => max (p i - q i) 0) hs
  have hb := s.sum_le_card_nsmul _ _ hmax
  rw [nsmul_eq_mul, ← directed s p q hp hq] at hb
  have fit : a ≤ p c - q c := by
    by_contra! bad
    have hu : max (p c - q c) 0 ≤ a := max_le bad.le ha.le
    exact small (hb.trans ((mul_le_mul_of_nonneg_left hu (Nat.cast_nonneg _)).trans hsize))
  have ha1 : a ≤ 1 := by linarith
  exact ⟨c, hc, fit, (contract s p q hp hq hp0 hq0 ha.le ha1 hc fit).trans
    (mul_le_mul_of_nonneg_left hd (sub_nonneg.mpr ha1))⟩

#print axioms CountRepair.directed
#print axioms CountRepair.tv_symm
#print axioms CountRepair.normalized
#print axioms CountRepair.contract
#print axioms CountRepair.one_atom

end CountRepair
