import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace TraceReview
open Finset

/-- Apply with B = 1/C on a certificate, A/C on a live residual. -/
theorem error_bound {I : Type*} [Fintype I]
    (b e : I → ℝ) (H B : ℝ) (hn : 0 ≤ B)
    (mass : ∑ i, |b i| ≤ H) (box : ∀ i, |e i| ≤ B) :
    |∑ i, b i * e i| ≤ H * B := by
  apply le_trans (abs_sum_le_sum_abs _ _)
  refine le_trans ?_ (mul_le_mul_of_nonneg_right mass hn)
  rw [sum_mul]
  exact sum_le_sum fun i _ => by
    rw [abs_mul]
    exact mul_le_mul_of_nonneg_left (box i) (abs_nonneg _)

/-- Work on the live prefix only. v i is the word reading of residual
i. A negative reading would force every digit to vanish and would stay
negative through the terminal zero. Neither q nor the scales are rounded. -/
theorem live_sign (n : ℕ) (v q A : ℕ → ℝ) (digit : ℕ → ℤ)
    (pos : ∀ i < n, 0 < q i ∧ 0 < A i)
    (step : ∀ i < n, v (i+1) = q i * v i - A i * digit i)
    (contract : ∀ i < n, |v (i+1)| < A i)
    (certificate : ∀ i < n, (∀ j < i, digit j = 0) →
      ∃ e : ℝ, |e| < 1 ∧ 0 ≤ (digit i : ℝ) + e)
    (stop : v n = 0) : 0 ≤ v 0 := by
  by_contra! neg
  have propagate (i : ℕ) (hi : i ≤ n) :
      v i < 0 ∧ ∀ j < i, digit j = 0 := by
    induction i with
    | zero => exact ⟨neg, fun j hj => by omega⟩
    | succ i ih =>
      obtain ⟨hv, hz⟩ := ih (by omega)
      obtain ⟨e, he, good⟩ := certificate i hi hz
      obtain ⟨hq, ha⟩ := pos i hi
      have low : 0 ≤ digit i := by
        by_contra! h
        have hd : (digit i : ℝ) ≤ -1 := by exact_mod_cast (show digit i ≤ -1 by omega)
        linarith [(abs_lt.mp he).2]
      have hqv := mul_neg_of_pos_of_neg hq hv
      have eq := step i hi
      have zero : digit i = 0 := by
        by_contra ne
        have hd : (1:ℝ) ≤ digit i := by exact_mod_cast (show 1 ≤ digit i by omega)
        have big := mul_le_mul_of_nonneg_left hd ha.le
        linarith [(abs_lt.mp (contract i hi)).1]
      rw [zero, Int.cast_zero, mul_zero, sub_zero] at eq
      refine ⟨eq.trans_lt hqv, fun j hj => ?_⟩
      rcases Nat.lt_or_eq_of_le (Nat.le_of_lt_succ hj) with less | rfl
      · exact hz j less
      · exact zero
  exact (propagate n le_rfl).1.ne stop

variable {k : ℕ}

def large (l : ℕ) (law : Finset (Finset (Fin k))) (U D : Finset (Fin k)) :=
  law.filter fun A => Disjoint U A ∧ l < (D ∩ A).card

/-- Once label i is mandatory, exactly the masks missing i survive
from the old count. -/
theorem child (l : ℕ) (law : Finset (Finset (Fin k))) (U D : Finset (Fin k))
    (i : Fin k) :
    large l law (insert i U) (D.erase i) =
      (large l law U D).filter fun A => i ∉ A := by
  ext A
  by_cases h : i ∈ A
  · simp [large, disjoint_insert_left, h]
  have erase : D.erase i ∩ A = D ∩ A := by
    ext j
    by_cases eq : j = i
    · simp [eq, h]
    · simp [eq]
  simp [large, disjoint_insert_left, h, erase]

/-- Total size of all child counts on the remaining optional set.
Each large mask contributes once for each optional label it misses. -/
theorem child_total (l : ℕ) (law : Finset (Finset (Fin k))) (U D : Finset (Fin k))
    (δ : ℝ) (hd : 0 ≤ δ) (hk : (k:ℝ) * δ ≤ l + 1) :
    (∑ i ∈ D, ((large l law (insert i U) (D.erase i)).card : ℝ)) ≤
      (D.card:ℝ) * (1-δ) * (large l law U D).card := by
  let S := large l law U D
  have row (i : Fin k) : ((large l law (insert i U) (D.erase i)).card : ℝ) =
      ∑ A ∈ S, if i ∉ A then (1:ℝ) else 0 := by
    rw [child, sum_boole]
  have hsize : (D.card:ℝ) ≤ k := by
    exact_mod_cast (show D.card ≤ k by simpa using card_le_univ D)
  have cap := (mul_le_mul_of_nonneg_right hsize hd).trans hk
  calc
    _ = ∑ A ∈ S, ∑ i ∈ D, if i ∉ A then (1:ℝ) else 0 := by
      rw [sum_comm]
      exact sum_congr rfl fun i _ => row i
    _ ≤ ∑ _A ∈ S, (D.card:ℝ)*(1-δ) := by
      refine sum_le_sum fun A hA => ?_
      have hits : (l:ℝ) + 1 ≤ (D ∩ A).card := by
        exact_mod_cast Nat.succ_le_of_lt (mem_filter.mp hA).2.2
      have count : ((D \ A).card:ℝ) + (D ∩ A).card = D.card := by
        exact_mod_cast card_sdiff_add_card_inter D A
      have same : D.filter (fun i => i ∉ A) = D \ A := by ext; simp
      rw [sum_boole, same]
      linarith
    _ = _ := by rw [sum_const, nsmul_eq_mul, mul_comm]

/-- Rejection at depth j has at least unit discounted count. The only
inputs from the leaf and rounds are failure with a large mask and
rejection by every remaining child. No child is chosen preferentially. -/
theorem rejection (l : ℕ) (law : Finset (Finset (Fin k)))
    (δ : ℝ) (hd : 0 ≤ δ) (hu : δ ≤ 1) (hk : (k:ℝ)*δ ≤ l+1)
    (bad : ℕ → Finset (Fin k) → Finset (Fin k) → Prop)
    (leaf : ∀ U D, bad 0 U D → (large l law U D).Nonempty)
    (stable : ∀ j U D, bad (j+1) U D →
      ∃ R ⊆ D, bad 0 U R ∧ ∀ i ∈ R, bad j (insert i U) (R.erase i))
    (j : ℕ) (U D : Finset (Fin k)) (fail : bad j U D) :
    1 ≤ (1-δ)^j * (large l law U D).card := by
  have nonneg := sub_nonneg.mpr hu
  induction j generalizing U D with
  | zero =>
    rw [pow_zero, one_mul]
    exact_mod_cast card_pos.mpr (leaf U D fail)
  | succ j ih =>
    obtain ⟨R, sub, no, all⟩ := stable j U D fail
    obtain ⟨A, hA⟩ := leaf U R no
    have hpos : 0 < (R.card:ℝ) := by
      have h : l < (R ∩ A).card := (mem_filter.mp hA).2.2
      have hle := card_le_card (inter_subset_left (s₁ := R) (s₂ := A))
      exact_mod_cast (show 0 < R.card by omega)
    have lower := sum_le_sum (s := R) fun i hi => ih _ _ (all i hi)
    rw [sum_const, nsmul_eq_mul, mul_one, ← mul_sum] at lower
    have combined := lower.trans
      (mul_le_mul_of_nonneg_left (child_total l law U R δ hd hk) (pow_nonneg nonneg j))
    have incl : large l law U R ⊆ large l law U D := by
      intro a ha
      obtain ⟨inlaw, miss, many⟩ := mem_filter.mp ha
      exact mem_filter.mpr ⟨inlaw, miss, many.trans_le
        (card_le_card (inter_subset_inter sub (Subset.refl a)))⟩
    apply le_of_mul_le_mul_left _ hpos
    rw [mul_one]
    refine combined.trans ?_
    calc
      _ = (R.card:ℝ) * ((1-δ)^(j+1) * (large l law U R).card) := by
        rw [pow_succ]; ring
      _ ≤ _ := mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left
        (by exact_mod_cast card_le_card incl) (pow_nonneg nonneg _)) hpos.le

/-- Discharge the root inequality without floating point logarithms.
Use δ = (l+1)/k. The depth ceiling gives the hypothesis on h. -/
theorem depth_budget (d h : ℕ) (δ : ℝ) (hu : δ ≤ 1)
    (depth : Real.log ((d:ℝ)+2) ≤ h*δ) :
    (1-δ)^h * ((d:ℝ)+1) < 1 := by
  have base : 1-δ ≤ Real.exp (-δ) := by linarith [Real.add_one_le_exp (-δ)]
  have raised := pow_le_pow_left₀ (sub_nonneg.mpr hu) base h
  rw [← Real.exp_nat_mul, mul_neg] at raised
  have small := raised.trans (Real.exp_monotone (neg_le_neg depth))
  have pos : 0 < (d:ℝ)+2 := by positivity
  rw [Real.exp_neg, Real.exp_log pos] at small
  apply lt_of_le_of_lt (mul_le_mul_of_nonneg_right small (show 0 ≤ (d:ℝ)+1 by positivity))
  rw [← div_eq_inv_mul, div_lt_iff₀ pos]
  linarith

theorem retention (l d h : ℕ) (law : Finset (Finset (Fin k)))
    (sparse : law.card ≤ d+1) (δ : ℝ) (hd : 0 ≤ δ) (hu : δ ≤ 1)
    (hk : (k:ℝ)*δ ≤ l+1) (depth : Real.log ((d:ℝ)+2) ≤ h*δ)
    (bad : ℕ → Finset (Fin k) → Finset (Fin k) → Prop)
    (leaf : ∀ U D, bad 0 U D → (large l law U D).Nonempty)
    (stable : ∀ j U D, bad (j+1) U D →
      ∃ R ⊆ D, bad 0 U R ∧ ∀ i ∈ R, bad j (insert i U) (R.erase i))
    (U D : Finset (Fin k)) : ¬ bad h U D := by
  intro fail
  have count := rejection l law δ hd hu hk bad leaf stable h U D fail
  have le : (large l law U D).card ≤ d+1 :=
    (card_le_card (filter_subset _ law)).trans sparse
  have cap : ((large l law U D).card:ℝ) ≤ (d:ℝ)+1 := by exact_mod_cast le
  exact (not_le.mpr (depth_budget d h δ hu depth))
    (count.trans (mul_le_mul_of_nonneg_left cap (pow_nonneg (sub_nonneg.mpr hu) _)))

#print axioms error_bound
#print axioms live_sign
#print axioms child
#print axioms child_total
#print axioms rejection
#print axioms depth_budget
#print axioms retention
end TraceReview
