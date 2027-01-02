import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.Card
import Mathlib.Tactic.Linarith

/-! Forced labels in a safe state and deterministic deletion by a common triple.
    Keep all labels. Deleted labels get zero mass. The diagonal equals h. -/
namespace MemberPadding
open Finset

variable {I : Type*} [Fintype I]

structure State (I : Type*) [Fintype I] where
  h : I → ℝ
  Z : I → I → ℝ

def Safe (p : State I) : Prop :=
  (∀ i, 0 ≤ p.h i) ∧
  (∀ i j, p.h i + p.h j ≤ 1 + p.Z i j) ∧
  (∀ i, ∑ j, p.Z i j = (∑ j, p.h j) * p.h i)

theorem forced (p : State I) (hp : Safe p) (a : I) (ha : p.h a = 1) :
    ∀ i, p.Z a i = p.h i := by
  have hl (i : I) (_ : i ∈ univ) : p.h i ≤ p.Z a i := by
    linarith [hp.2.1 a i]
  have he : ∑ i, p.h i = ∑ i, p.Z a i := by rw [hp.2.2 a, ha, mul_one]
  intro i
  exact ((sum_eq_sum_iff_of_le hl).mp he i (mem_univ _)).symm

theorem copy (p : State I) (hp : Safe p) (c : I → State I)
    (hc : ∀ i, 0 < p.h i → Safe (c i))
    (sing : ∀ i j, i ≠ j → p.h i * (c i).h j = p.Z i j)
    (symm : ∀ i j, p.Z i j = p.Z j i)
    (triple : ∀ i j k, i ≠ j → i ≠ k → j ≠ k →
      p.h i * (c i).Z j k = p.h j * (c j).Z i k)
    (a : I) (ha : p.h a = 1) :
    (∀ j, a ≠ j → (c a).h j = p.h j) ∧
    (∀ j k, a ≠ j → a ≠ k → j ≠ k → (c a).Z j k = p.Z j k) := by
  constructor
  · intro j hj
    simpa [ha, forced p hp a ha j] using sing a j hj
  · intro j k hj hk hjk
    have eq := triple a j k hj hk hjk
    rw [ha, one_mul] at eq
    rw [eq, ← sing j k hjk]
    rcases (hp.1 j).eq_or_lt with h0 | hpos
    · rw [← h0, zero_mul, zero_mul]
    have hf : (c j).h a = 1 := by
      apply mul_left_cancel₀ hpos.ne'
      rw [sing j a (Ne.symm hj), symm j a, forced p hp a ha j, mul_one]
    rw [forced (c j) (hc j hpos) a hf k]

/-- If presence of j forces a, every pair involving j (away from a)
    copies across the disclosure of a, after restoring the weight. -/
theorem implication (p : State I) (hp : Safe p) (c : I → State I)
    (hc : ∀ i, 0 < p.h i → Safe (c i))
    (sing : ∀ i j, i ≠ j → p.h i * (c i).h j = p.Z i j)
    (triple : ∀ i j k, i ≠ j → i ≠ k → j ≠ k →
      p.h i * (c i).Z j k = p.h j * (c j).Z i k)
    (a j k : I) (hj : a ≠ j) (hk : a ≠ k) (hjk : j ≠ k)
    (ha : p.Z j a = p.h j) :
    p.h a * (c a).Z j k = p.Z j k := by
  rw [triple a j k hj hk hjk, ← sing j k hjk]
  rcases (hp.1 j).eq_or_lt with h0 | hpos
  · rw [← h0, zero_mul, zero_mul]
  have hf : (c j).h a = 1 := by
    apply mul_left_cancel₀ hpos.ne'
    rw [sing j a (Ne.symm hj), ha, mul_one]
  rw [forced (c j) (hc j hpos) a hf k]

/-- The two-marker tie propagates the remaining marker mass. -/
theorem marker (H u v x y z : ℝ) (hu : u < H)
    (hx : H*x = H-u) (hy : H*y = H-v)
    (hz : x*z = x+y-1) : z = 1-v/(H-u) := by
  have hp := sub_pos.mpr hu
  rw [eq_sub_iff_add_eq, add_comm, ← eq_sub_iff_add_eq, div_eq_iff hp.ne']
  linarith [congrArg (fun t => H*t) hz, congrArg (fun t => t*z) hx]

/-- A factor-of-two gap between two marker weights cannot disappear
    when both denominators lie in the same half-open dyadic interval. -/
theorem separate (C H G u v : ℝ) (hc : 0 < C) (hh : C ≤ H)
    (hg : C ≤ G) (hg' : G < 2*C) (hu : 0 < u) (hv : 2*u ≤ v) :
    1-v/G < 1-u/H := by
  refine sub_lt_sub_left ((div_lt_div_iff₀ (hc.trans_le hh) (hc.trans_le hg)).mpr ?_) _
  nlinarith [mul_lt_mul_of_pos_left hg' hu, mul_le_mul_of_nonneg_right hv (hc.trans_le hh).le]

/-- If a mixture of [0,1] values has mean zero or one, every active atom
    attains that same endpoint. -/
theorem inheritEndpoint {J : Type*} [Fintype J] (w v : J → ℝ)
    (hw : ∀ i, 0 ≤ w i) (sw : ∑ i, w i = 1) (hv : ∀ i, 0 ≤ v i ∧ v i ≤ 1)
    (z : ℝ) (hz : z = 0 ∨ z = 1) (hm : ∑ i, w i * v i = z)
    (i : J) (hi : 0 < w i) : v i = z := by
  apply mul_left_cancel₀ hi.ne'
  have ee : ∑ j, w j * v j = ∑ j, w j * z := by rw [hm, ← sum_mul, sw, one_mul]
  rcases hz with rfl|rfl
  · exact ((sum_eq_sum_iff_of_le (s := univ)
      (fun j _ => mul_le_mul_of_nonneg_left (hv j).1 (hw j))).mp
      ee.symm i (mem_univ _)).symm
  · exact (sum_eq_sum_iff_of_le (s := univ)
      (fun j _ => mul_le_mul_of_nonneg_left (hv j).2 (hw j))).mp ee i (mem_univ _)

/-- Every failed path must have a support carrying its own pattern. -/
theorem countFailed {A B C : Type*} [Fintype A] [Fintype B]
    (tag : A → C) (decode : B → C) (ht : Function.Injective tag)
    (cover : ∀ i, ∃ j, decode j = tag i) : Fintype.card A ≤ Fintype.card B := by
  choose f hf using cover
  exact Fintype.card_le_of_injective f (fun {x y} h =>
    ht ((hf x).symm.trans ((congrArg decode h).trans (hf y))))

#print axioms forced
#print axioms copy
#print axioms implication
#print axioms marker
#print axioms separate
#print axioms inheritEndpoint
#print axioms countFailed
end MemberPadding
