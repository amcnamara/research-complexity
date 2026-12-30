import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
open Finset

namespace RadiusCheck

theorem discount (n : ℕ) (hn : 1 ≤ n) :
    (n : ℝ) ≤ (2:ℝ)^(n-1) := by
  have t : n ≤ 2^(n-1) := by
    have h := Nat.lt_two_pow_self (n := n-1)
    omega
  exact_mod_cast t

/-- One nonempty side. r is the number of fixed bits, z the number
    of its fixed zeros capped at two. w is the opposite cap, or two if
    that side is impossible. o counts active ones and h counts hits. -/
theorem side (r : ℕ) (z w o h : ℝ) (hr : 1 ≤ r)
    (hz : z ≤ 2) (hw : 0 ≤ w) (ho : o + z ≤ r) (hh : h ≤ r * w) :
    (r:ℝ) / 2^r ≤ 1/2 ∧ (2 + o + h) / 2^r ≤ (3 - z + w)/2 := by
  have rh : (1:ℝ) ≤ r := by exact_mod_cast hr
  have d : 2 * (r:ℝ) ≤ 2^r := by
    calc
      _ ≤ 2 * (2:ℝ)^(r-1) := by linarith [discount r hr]
      _ = _ := by rw [← pow_succ', Nat.sub_add_cancel hr]
  have e : 2 + o + h ≤ r * (3 - z + w) := by
    linarith [mul_nonneg (sub_nonneg.mpr rh) (sub_nonneg.mpr hz)]
  constructor
  · exact (div_le_iff₀ (by positivity)).mpr (by linarith)
  · apply (div_le_iff₀ (by positivity)).mpr
    linarith [mul_le_mul_of_nonneg_right d (show 0 ≤ 3 - z + w by linarith)]

/-- Average over the two sides. An empty side has score zero. -/
theorem cancel (z w x y : ℝ) (hx : x ≤ (3-z+w)/2) (hy : y ≤ (3-w+z)/2) :
    (x+y)/2 ≤ 3/2 := by linarith

/-- One physical inequality, restricted to the labels where its mixed
    coefficient matrix is nonzero. At label i, avail includes the local
    probability and the indicator of local availability. score includes
    both of those factors and the local charge. -/
theorem shared {I W : Type} [Fintype I] [Fintype W] [DecidableEq I]
    (avail score : I → W → ℝ) (C : ℝ) (hc : 0 ≤ C)
    (prob : ∀ i, 0 ≤ ∑ w, avail i w)
    (rare : ∀ i, ∑ w, avail i w ≤ 1/2)
    (cap : ∀ i, ∑ w, score i w ≤ C) :
    (∑ x : I → W, ∑ j : I, score j (x j) *
      ∏ i ∈ univ.erase j, avail i (x i)) ≤ C := by
  by_cases he : Fintype.card I = 0
  · haveI := Fintype.card_eq_zero_iff.mp he
    simpa using hc
  let n := Fintype.card I
  have hdec := discount n (show 1 ≤ n by unfold n; omega)
  rw [sum_comm]
  have main (j : I) :
      (∑ x : I → W, score j (x j) * ∏ i ∈ univ.erase j, avail i (x i)) ≤
        C * (1/2:ℝ)^(n-1) := by
    let f := fun (i : I) (w : W) => if i = j then score i w else avail i w
    have split (x : I → W) :
        score j (x j) * (∏ i ∈ univ.erase j, avail i (x i)) = ∏ i, f i (x i) := by
      rw [← Finset.mul_prod_erase _ _ (mem_univ j)]
      apply congrArg₂ (· * ·)
      · simp [f]
      · exact prod_congr rfl fun i hi => by simp [f, (mem_erase.mp hi).1]
    simp_rw [split]
    rw [← Fintype.prod_sum f, ← Finset.mul_prod_erase _ _ (mem_univ j)]
    have rest : (∏ i ∈ univ.erase j, ∑ w, f i w) =
        ∏ i ∈ univ.erase j, ∑ w, avail i w :=
      prod_congr rfl fun i hi => by simp [f, (mem_erase.mp hi).1]
    rw [rest]
    refine (mul_le_mul_of_nonneg_right (show ∑ w, f j w ≤ C by simpa [f] using cap j)
      (prod_nonneg fun i _ => prob i)).trans ?_
    apply mul_le_mul_of_nonneg_left _ hc
    have h := prod_le_prod (s := univ.erase j) (fun i _ => prob i) (fun i _ => rare i)
    rwa [prod_const, card_erase_of_mem (mem_univ j), card_univ] at h
  refine (sum_le_sum (fun j _ => main j)).trans ?_
  rw [sum_const, card_univ, nsmul_eq_mul, one_div, inv_pow]
  change (n:ℝ) * (C * ((2:ℝ)^(n-1))⁻¹) ≤ C
  rw [← mul_assoc, ← div_eq_mul_inv, div_le_iff₀ (by positivity), mul_comm C]
  exact mul_le_mul_of_nonneg_right hdec hc

/-- P = p m² and M = p m. Inputs are the total expected charges. -/
theorem counts (p M P B c T N R H : ℝ)
    (tl : P + M ≤ T) (nl : P + p ≤ N) (rl : (P + M)/2 ≤ R)
    (hl : (2-c)*P ≤ H) (tc : T ≤ B/2) (cc : 2*N + R + H ≤ 3*B/2) :
    2*P + 2*M ≤ B ∧ (3-2*c/3)*P + (M+4*p)/3 ≤ B := by
  constructor <;> linarith

#print axioms side
#print axioms cancel
#print axioms shared
#print axioms counts
end RadiusCheck
