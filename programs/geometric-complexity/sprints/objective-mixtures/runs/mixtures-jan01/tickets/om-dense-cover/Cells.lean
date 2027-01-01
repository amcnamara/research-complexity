import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace DenseCover.Cells

/-- Equality of the two four-atom totals on every pair reading. -/
theorem parity {I J K : Type} (f : I → J → ℝ) (g : I → K → ℝ) (h : J → K → ℝ)
    (i a : I) (j b : J) (k c : K) :
    let r := fun x y z => f x y + g x z + h y z
    r i j k + r i b c + r a j c + r a b k =
      r a b c + r a j k + r i b k + r i j c := by
  dsimp
  ring

/-- Single- and double-one corners are forced by the fresh pair entries. -/
theorem seven (x y z a b c u : ℝ) (ha : a + u = 1) (hb : b + u = 1)
    (hc : c + u = 1) (hx : x + b = 1) (hy : y + c = 1) (hz : z + a = 1) :
    a = 1-u ∧ b = 1-u ∧ c = 1-u ∧ x = u ∧ y = u ∧ z = u := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩ <;> linarith

/-- The physical price contributed by the fresh corners. -/
theorem residual (even odd old u : ℝ) (he : old + even = odd) :
    (1-u)*even + u*odd = even + u*old := by
  rw [← he]
  ring

/-- Mixed terms have the same mean on either parity. -/
theorem connector (ei oi ej oj cross : ℝ) :
    oi + cross - ej =
    ((ei+oi)/2 + cross - (ej+oj)/2) - (4*(ei-oi)+4*(ej-oj))/8 := by
  ring

theorem skew_zero {I : Type} [Fintype I] (A : I → I → ℝ)
    (skew : ∀ i j, A i j = - A j i) : ∑ i, ∑ j, A i j = 0 := by
  have h : ∑ i, ∑ j, A i j = -(∑ j, ∑ i, A j i) := by
    calc
      _ = ∑ i, ∑ j, -A j i := by
        apply Finset.sum_congr rfl
        intro i _
        exact Finset.sum_congr rfl (fun j _ => skew i j)
      _ = _ := by simp only [Finset.sum_neg_distrib]; rw [Finset.sum_comm]
  linarith

theorem gain (D M S : ℝ) (hs : 65536*M ≤ S)
    (hd : S - 2*S/8 - S/65536 ≤ D) : 49151*M ≤ D := by linarith

theorem abs_mean {I : Type} [Fintype I] (r : I → ℝ) (M : ℝ) (hm : 0 ≤ M)
    (hi : ∀ i, r i ≤ M) (lo : -(Fintype.card I : ℝ)*M ≤ ∑ i, r i) :
    ∑ i, |r i| ≤ (Fintype.card I : ℝ)*(3*M) := by
  have pt : ∀ i, |r i| ≤ 2*M-r i := by
    intro i
    rw [abs_le]
    constructor <;> linarith [hi i]
  have h := Finset.sum_le_sum (s := Finset.univ) (fun i _ => pt i)
  rw [Finset.sum_sub_distrib, Finset.sum_const, Finset.card_univ, nsmul_eq_mul] at h
  linarith

theorem route (M D L r a : ℝ) (ha : D ≤ M-a) (hd : 0 < D)
    (move : |r-a| ≤ L) :
    |(M-r)/(M-a)-1| ≤ L/D := by
  have h : 0 < M-a := hd.trans_le ha
  rw [div_sub_one h.ne', abs_div, abs_of_pos h]
  have hr : |M-r-(M-a)| ≤ L := by
    rw [show M-r-(M-a) = -(r-a) by ring, abs_neg]
    exact move
  exact div_le_div₀ (le_trans (abs_nonneg _) move) hr hd ha

theorem error (M D : ℝ) (hm : 0 < M) (hd : 49151*M ≤ D) :
    (M+12*(3*M))/D < 1/1024 := by
  rw [div_lt_iff₀ (by linarith : 0 < D)]
  linarith

/-- Weighted Markov bound used for both the rows and the forest. -/
theorem small_bad {I : Type} [Fintype I] (a r : I → ℝ) (B : Finset I)
    (z e : ℝ) (ha : ∀ i, 0 ≤ a i) (hr : ∀ i, 0 ≤ r i)
    (hB : ∀ i ∈ B, z ≤ r i) (he : ∑ i, a i * r i ≤ e) :
    (∑ i ∈ B, a i)*z ≤ e := by
  rw [Finset.sum_mul]
  calc
    _ ≤ ∑ i ∈ B, a i * r i :=
      Finset.sum_le_sum (fun i hi => mul_le_mul_of_nonneg_left (hB i hi) (ha i))
    _ ≤ ∑ i, a i * r i := Finset.sum_le_sum_of_subset_of_nonneg
      (Finset.subset_univ _) (fun i _ _ => mul_nonneg (ha i) (hr i))
    _ ≤ _ := he

/-- All large entries are charged on the union just once. -/
theorem union_mass {I : Type} [Fintype I] (s u : I → ℝ) (B : Finset I)
    (e : ℝ) (hu : ∀ i, u i ≤ 1) (he : ∑ i, |s i-u i| ≤ e) :
    ∑ i ∈ B, s i ≤ B.card + e := by
  have pt : ∀ i, s i ≤ 1 + |s i-u i| := by
    intro i
    linarith [hu i, le_abs_self (s i-u i)]
  have bound := Finset.sum_le_sum (s := B) (fun i _ => pt i)
  rw [Finset.sum_add_distrib, Finset.sum_const, nsmul_eq_mul, mul_one] at bound
  refine bound.trans (add_le_add le_rfl (le_trans ?_ he))
  exact Finset.sum_le_sum_of_subset_of_nonneg (Finset.subset_univ B)
    (fun i _ _ => abs_nonneg _)

theorem area (V total discarded mass areaBound : ℝ) (hv : 0 ≤ V)
    (ht : (1/4-1/1024)*V ≤ total) (hd : discarded ≤ 64/1024*V)
    (hm : 3/8*(total-discarded) ≤ mass)
    (hu : mass ≤ areaBound+V/1024) : V/16 ≤ areaBound := by linarith

#print axioms parity
#print axioms seven
#print axioms residual
#print axioms connector
#print axioms skew_zero
#print axioms gain
#print axioms abs_mean
#print axioms route
#print axioms error
#print axioms small_bad
#print axioms union_mass
#print axioms area
end DenseCover.Cells
