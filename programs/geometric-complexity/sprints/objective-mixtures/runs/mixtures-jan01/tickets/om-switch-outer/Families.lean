import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace SwitchFamilies
open Finset

/-- Sum the optional singleton inequalities and use the trace cap. -/
theorem demand {n m : ℕ} (w : Fin n → ℝ) (z : Fin m → ℝ)
    (p : Fin n → Fin m → ℝ) (cap mass : ℝ)
    (hw : ∀ i, 0 ≤ w i) (hc : 0 ≤ cap)
    (hm : ∑ i, w i ≤ mass)
    (hs : ∀ i, ∑ j, p i j ≤ cap)
    (hd : ∀ j, z j ≤ ∑ i, w i*p i j) :
    ∑ j, z j ≤ cap*mass := by
  have a := sum_le_sum (s := univ) (fun j _ => hd j)
  rw [sum_comm] at a
  apply a.trans
  apply le_trans _ (mul_le_mul_of_nonneg_left hm hc)
  rw [mul_sum]
  apply sum_le_sum
  intro i _
  rw [← mul_sum, mul_comm cap]
  exact mul_le_mul_of_nonneg_left (hs i) (hw i)

/-- A large optional set on the tilted layer forces a large trace. -/
theorem necessary (t price mass cross err s : ℝ)
    (ht : 0 < t) (hs : 0 ≤ s)
    (hm : 3*t/4 ≤ mass) (hc : cross ≤ t/16) (he : err ≤ t/16)
    (h : mass-cross-err ≤ s*price) (hp : price ≤ 9/8) :
    t/2 < s := by
  linarith [mul_le_mul_of_nonneg_left hp hs]

/-- One factor in either hypergeometric fraction, before taking products. -/
theorem fraction (v N a : ℝ) (ha : 0 ≤ a) (hv : v ≤ N)
    (hn : 0 < N-a) : (v-a)/(N-a) ≤ v/N := by
  rw [div_le_div_iff₀ hn (by linarith : 0 < N)]
  nlinarith

/-- A cover must pay the reciprocal of its largest allowed fraction. -/
theorem union_bound {m : ℕ} (v : Fin m → ℝ) (q : ℝ)
    (h : 1 ≤ ∑ i, v i) (hv : ∀ i, v i ≤ q) : 1 ≤ (m : ℝ)*q := by
  have a := h.trans (sum_le_sum (s := univ) (fun i _ => hv i))
  rwa [sum_const, card_univ, Fintype.card_fin, nsmul_eq_mul] at a

#print axioms demand
#print axioms necessary
#print axioms fraction
#print axioms union_bound
end SwitchFamilies
