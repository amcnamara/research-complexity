import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
A sufficient event for forced exposure. Earlier marked intervals that
were themselves discarded still count as blockers in this bound.
-/
namespace CarryCrowd
open Finset Real
open scoped Classical
noncomputable section

variable {E Ω : Type} [Fintype Ω] {u K : ℕ}
def exposed (s : Finset E) (prev : E → Finset E) (hit marked : E → Ω → Prop)
    (o : Ω) := ∃ i ∈ s, hit i o ∧ ∀ j ∈ prev i, ¬ marked j o

theorem missed (s : Finset E) (prev : E → Finset E) (hit marked : E → Ω → Prop)
    (lim : ∀ i ∈ s, (prev i).card ≤ u)
    (pair : ∀ i ∈ s, ∀ j ∈ prev i, #{o | hit i o ∧ marked j o} ≤ K) :
    #{o | ¬ exposed s prev hit marked o} ≤
      #{o | ∀ i ∈ s, ¬ hit i o} + s.card * (u*K) := by
  let none := univ.filter fun o => ∀ i ∈ s, ¬ hit i o
  let block (i j : E) := univ.filter fun o => hit i o ∧ marked j o
  let lost (i : E) := (prev i).biUnion (block i)
  have size (i : E) (hi : i ∈ s) : (lost i).card ≤ u*K := by
    apply le_trans (card_biUnion_le_card_mul (prev i) (block i) K (pair i hi))
    exact Nat.mul_le_mul_right K (lim i hi)
  have sub : (univ.filter fun o => ¬ exposed s prev hit marked o) ⊆
      none ∪ s.biUnion lost := by
    intro o ho
    by_cases h : ∀ i ∈ s, ¬ hit i o
    · exact mem_union_left _ (mem_filter.mpr ⟨mem_univ _,h⟩)
    push_neg at h
    obtain ⟨i,hi,det⟩ := h
    have b : ¬ ∀ j ∈ prev i, ¬ marked j o :=
      fun no => (mem_filter.mp ho).2 ⟨i,hi,det,no⟩
    push_neg at b
    obtain ⟨j,hj,mark⟩ := b
    exact mem_union_right _ (mem_biUnion.mpr ⟨i,hi,
      mem_biUnion.mpr ⟨j,hj,mem_filter.mpr ⟨mem_univ _,det,mark⟩⟩⟩)
  exact (card_le_card sub).trans ((card_union_le _ _).trans
    (Nat.add_le_add_left (card_biUnion_le_card_mul s lost (u*K) size) _))

theorem noMarks {p : ℝ} (h : p ≤ 1) (m : ℕ) :
    (1-p/4)^m ≤ exp (-(m*p)/4) := by
  have step : 1-p/4 ≤ exp (-p/4) := by linarith [add_one_le_exp (-p/4)]
  have le := pow_le_pow_left₀ (by linarith : 0 ≤ 1-p/4) step m
  rwa [← exp_nat_mul,show (m:ℝ)*(-p/4) = -(m*p)/4 by ring] at le

theorem absorption {x c : ℝ} (pos : 0 ≤ x) (small : 8*c ≤ exp (-x/4)) :
    exp (-x/4) + x*c ≤ exp (-x/8) := by
  have eq : exp (-x/8) = exp (-x/4) * exp (x/8) := by
    rw [← exp_add]
    congr 1
    ring
  rw [eq]
  linarith only [mul_le_mul_of_nonneg_right small pos,
    mul_le_mul_of_nonneg_left (add_one_le_exp (x/8)) (exp_pos (-x/4)).le]

theorem capRate {p c n r m : ℝ} (hn : 0 < n) (hr : 0 ≤ r)
    (wide : r ≤ c*n*log n) (enough : 1 ≤ 2*c*n*p)
    (positive : 0 < c) (cases : m = r ∨ log n ≤ 2*p*m) :
    r ≤ 2*c*n*(p*m) := by
  rcases cases with h|h
  · rw [h]
    linarith only [mul_le_mul_of_nonneg_right enough hr]
  linarith only [wide,mul_le_mul_of_nonneg_left h (mul_pos positive hn).le]

end
end CarryCrowd
#print axioms CarryCrowd.missed
#print axioms CarryCrowd.noMarks
#print axioms CarryCrowd.absorption
#print axioms CarryCrowd.capRate
