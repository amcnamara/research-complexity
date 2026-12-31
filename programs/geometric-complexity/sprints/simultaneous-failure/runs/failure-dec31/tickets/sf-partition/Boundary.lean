import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

namespace PartitionBoundary

/-- A positive slack somewhere rules out forced tightness at an interior
point: this is the scalar step on a short segment of lifted points. -/
theorem interiorSlack {s t e : ℝ} (hs : 0 < s) (ht : 0 ≤ t)
    (he : 0 < e) (hlt : e ≤ 1) : 0 < (1-e)*t+e*s :=
  add_pos_of_nonneg_of_pos (mul_nonneg (sub_nonneg.mpr hlt) ht) (mul_pos he hs)

/-- Price value on a segment with nonzero reading w. -/
theorem endpoint {x w : ℝ} (lo : 0 ≤ x) (hi : x ≤ 1)
    (left : 0 ≤ w*x) (right : w ≤ w*x) (nz : w ≠ 0) :
    x = if 0 < w then 1 else 0 := by
  split
  next hp =>
    have h : w*1 ≤ w*x := by simpa using right
    exact le_antisymm hi (le_of_mul_le_mul_left h hp)
  next hn =>
    have hn' := lt_of_le_of_ne (le_of_not_gt hn) nz
    by_contra hx
    have h := mul_neg_of_neg_of_pos hn' (lt_of_le_of_ne lo (Ne.symm hx))
    exact (not_lt_of_ge left) h

/-- At one boundary price, agreement off its zero positions encodes
the entire challenge by the remaining bits. -/
theorem signatureCount {I P : Type*} [Fintype I] [Fintype P]
    (signs : P → I → Bool) (w : I → ℝ) (k : ℕ)
    (sep : Function.Injective signs)
    (same : ∀ p q i, w i ≠ 0 → signs p i = signs q i)
    (few : Fintype.card {i // w i = 0} ≤ k) :
    Fintype.card P ≤ 2^k := by
  classical
  let encode : P → ({i // w i = 0} → Bool) :=
    fun p i => signs p i.val
  have inj : Function.Injective encode := by
    intro p q h
    apply sep
    funext i
    by_cases hz : w i = 0
    · exact congrFun h ⟨i,hz⟩
    · exact same p q i hz
  have bound := Fintype.card_le_of_injective encode inj
  rw [Fintype.card_fun, Fintype.card_bool] at bound
  exact bound.trans (Nat.pow_le_pow_right (by decide) few)

/-- Supply to disjoint useful groups, without a depth assumption. -/
theorem disjoint {ι : Type*} (G : Finset ι) (cost : ι → ℕ) (a d : ℕ)
    (sum : ∑ i ∈ G, cost i ≤ a) (large : ∀ i ∈ G, d < cost i) :
    G.card * (d+1) ≤ a := by
  have bound : ∑ _i ∈ G, (d+1) ≤ ∑ i ∈ G, cost i :=
    Finset.sum_le_sum fun i hi => Nat.succ_le_of_lt (large i hi)
  rw [Finset.sum_const, smul_eq_mul] at bound
  exact bound.trans sum

#print axioms interiorSlack
#print axioms endpoint
#print axioms signatureCount
#print axioms disjoint
end PartitionBoundary
