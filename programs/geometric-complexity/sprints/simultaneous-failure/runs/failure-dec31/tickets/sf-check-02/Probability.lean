import Mathlib.Data.Nat.Choose.Sum
import Mathlib.Data.Nat.Choose.Bounds
import Mathlib.Data.Real.Sqrt
import Mathlib.Data.Fintype.Powerset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/-! A uniform subset test for the high-degree Walsh terms.
The final theorem assumes a squared norm budget and a deterministic obstruction
on each exceptional set. It does not assume independence of the containments. -/
namespace SectionCheck

open Finset
variable {α : Type*} {N t s : ℕ}

/-- Bound the number of extensions of a fixed s-set without replacement. -/
private theorem chooseRatio (hst : s ≤ t) (htN : t ≤ N) :
    (N-s).choose (t-s) * N^s ≤ N.choose t * t^s := by
  induction s with
  | zero => simp
  | succ s ih =>
    have hs : s ≤ t := by omega
    have hNs : s ≤ N := by omega
    have step : (N-s) * (N-(s+1)).choose (t-(s+1)) =
        (N-s).choose (t-s) * (t-s) := by
      simpa only [show (N-(s+1)).succ = N-s by omega,
        show (t-(s+1)).succ = t-s by omega] using
        Nat.succ_mul_choose_eq (N-(s+1)) (t-(s+1))
    have ratio : (t-s) * N ≤ t * (N-s) := by
      nlinarith [Nat.sub_add_cancel hs, Nat.sub_add_cancel hNs,
        congrArg (fun z => z*N) (Nat.sub_add_cancel hs),
        congrArg (fun z => t*z) (Nat.sub_add_cancel hNs),
        Nat.mul_le_mul_right s htN]
    apply Nat.le_of_mul_le_mul_left _ (show 0 < N-s by omega)
    rw [← mul_assoc, step, pow_succ, pow_succ]
    calc
      _ = ((N-s).choose (t-s) * N^s) * ((t-s) * N) := by ring
      _ ≤ (N.choose t * t^s) * (t * (N-s)) := Nat.mul_le_mul (ih hs) ratio
      _ = _ := by ring

private theorem incidence [DecidableEq α] (U S : Finset α) (hS : S ⊆ U) (hU : U.card = N)
    (hN : 0 < N) (htN : t ≤ N) :
    (((U.powersetCard t).filter fun I => S ⊆ I).card : ℝ) ≤
      ((U.powersetCard t).card : ℝ) * ((t : ℝ) / N)^S.card := by
  by_cases hst : S.card ≤ t
  · have bound : ((U.powersetCard t).filter fun I => S ⊆ I).card ≤
        (N - S.card).choose (t - S.card) := by
      have hcard : (U \ S).card = N - S.card := by rw [card_sdiff hS, hU]
      rw [← hcard, ← card_powersetCard]
      apply card_le_card_of_injOn (fun I => I \ S)
      · intro I hi
        obtain ⟨hi', sub⟩ := mem_filter.mp hi
        obtain ⟨iu, ic⟩ := mem_powersetCard.mp hi'
        exact mem_powersetCard.mpr ⟨sdiff_subset_sdiff iu Subset.rfl,
          (card_sdiff sub).trans (by rw [ic])⟩
      · intro I hi J hj h
        exact (sdiff_union_of_subset (mem_filter.mp hi).2).symm.trans
          ((congrArg (fun L => L ∪ S) h).trans (sdiff_union_of_subset (mem_filter.mp hj).2))
    rw [card_powersetCard, hU, div_pow, ← mul_div_assoc, le_div_iff₀ (by positivity)]
    exact_mod_cast (Nat.mul_le_mul_right (N^S.card) bound).trans (chooseRatio hst htN)
  · have none : (U.powersetCard t).filter (fun I => S ⊆ I) = ∅ := by
      apply eq_empty_of_forall_not_mem
      intro I hi
      obtain ⟨hi', sub⟩ := mem_filter.mp hi
      exact hst ((card_le_card sub).trans_eq (mem_powersetCard.mp hi').2)
    rw [none, card_empty, Nat.cast_zero]
    positivity

/-- The geometric tail after level four, including the case of an empty sum. -/
private theorem tail (a : ℝ) (ha : 0 ≤ a) (hsmall : a ≤ 1/2) (n : ℕ) :
    ∑ i ∈ range n, a^(4+i) ≤ 2*a^4 := by
  induction n with
  | zero => simp; positivity
  | succ n ih =>
    rw [sum_range_succ']
    simp_rw [← Nat.add_assoc, pow_succ, ← sum_mul]
    nlinarith [mul_le_mul_of_nonneg_right ih ha,
      mul_le_mul_of_nonneg_right hsmall (pow_nonneg ha 4)]

def large (U : Finset α) := U.powerset.filter fun S => 4 ≤ S.card

/-- Majorize the sum of squared inclusion probabilities on all levels ≥ 4. -/
private theorem collision (U : Finset α) (hU : U.card = N)
    (hN : 4 ≤ N) (hsmall : 16 * t^2 ≤ N) :
    ∑ S ∈ large U, (((t : ℝ) / N)^S.card)^2 ≤ 2*((t : ℝ)^2 / N)^4 := by
  have pos : (0 : ℝ) < N := by exact_mod_cast (show 0 < N by omega)
  have hs : 16 * (t : ℝ)^2 ≤ N := by exact_mod_cast hsmall
  have hs' : (t : ℝ)^2 / N ≤ 1/2 := (div_le_iff₀ pos).mpr (by linarith)
  let f : ℕ → ℝ := fun s => if 4 ≤ s then (((t : ℝ) / N)^s)^2 else 0
  change ∑ S ∈ U.powerset.filter (fun S => 4 ≤ S.card), _ ≤ _
  rw [sum_filter]
  change ∑ S ∈ U.powerset, f S.card ≤ _
  rw [sum_powerset_apply_card, hU, show N+1 = 4+(N-3) by omega, sum_range_add]
  have base : ∑ i ∈ range 4, N.choose i • f i = 0 := by
    apply sum_eq_zero
    intro i hi
    simp [f, not_le.mpr (mem_range.mp hi)]
  rw [base, zero_add]
  apply le_trans _ (tail _ (by positivity) hs' (N-3))
  apply sum_le_sum
  intro i _
  have hchoose : (N.choose (4+i) : ℝ) ≤ (N : ℝ)^(4+i) := by
    exact_mod_cast Nat.choose_le_pow N (4+i)
  rw [nsmul_eq_mul, show f (4+i) = _ from if_pos (Nat.le_add_right 4 i)]
  apply le_trans (mul_le_mul_of_nonneg_right hchoose (sq_nonneg _))
  rw [pow_right_comm, ← mul_pow, show (N : ℝ) * ((t : ℝ) / N)^2 = (t : ℝ)^2 / N by field_simp; ring]

variable [DecidableEq α]

/-- Sum of the bounds on the high modes visible in a sample. Assign zero
to odd modes. The weights are fixed on the ambient set before sampling. -/
noncomputable def loadOn (U : Finset α) (a : Finset α → ℝ) (I : Finset α) : ℝ :=
  ∑ S ∈ large U, if S ⊆ I then a S else 0

/-- Sum over samples first, then apply Cauchy-Schwarz once across all levels. -/
theorem meanSum (U : Finset α) (hU : U.card = N) (ht : 4 ≤ t)
    (hsmall : 16 * t^2 ≤ N) (a : Finset α → ℝ)
    (ha : ∀ S ∈ large U, 0 ≤ a S) (h : ℝ) (hbudget : ∑ S ∈ large U, (a S)^2 ≤ h) :
    ∑ I ∈ U.powersetCard t, loadOn U a I ≤
      ((U.powersetCard t).card : ℝ) * (32 * ((t : ℝ)^2 / N)^2 * Real.sqrt h) := by
  have htN : t ≤ N := by nlinarith
  have hN : 4 ≤ N := ht.trans htN
  let w : Finset α → ℝ := fun S => ((t : ℝ) / N)^S.card
  have hw : Real.sqrt (∑ S ∈ large U, w S ^ 2) ≤ 32 * ((t : ℝ)^2 / N)^2 := by
    apply Real.sqrt_le_iff.mpr
    refine ⟨by positivity, (collision U hU hN hsmall).trans ?_⟩
    nlinarith [show 0 ≤ ((t : ℝ)^2 / N)^4 by positivity]
  unfold loadOn
  rw [sum_comm]
  calc
    _ ≤ ((U.powersetCard t).card : ℝ) * ∑ S ∈ large U, w S * a S := by
      rw [mul_sum]
      apply sum_le_sum
      intro S hs
      have sub := mem_powerset.mp (mem_filter.mp hs).1
      rw [← sum_filter, sum_const, nsmul_eq_mul, ← mul_assoc]
      exact mul_le_mul_of_nonneg_right (incidence U S sub hU (by omega) htN) (ha S hs)
    _ ≤ _ := by
      apply mul_le_mul_of_nonneg_left _ (by positivity)
      apply (Real.sum_mul_le_sqrt_mul_sqrt (large U) w a).trans
      exact mul_le_mul hw (Real.sqrt_le_sqrt hbudget) (Real.sqrt_nonneg _) (by positivity)

/-- The numerical probability bound, conditional on the squared norm budget
and the deterministic implication supplied by the section and slack argument.
Here bad is any family of exceptional t-subsets of the N labels. -/
theorem probability (U : Finset α) (hU : U.card = N) (ht : 4 ≤ t)
    (hsmall : 16 * t^2 ≤ N) (a : Finset α → ℝ)
    (ha : ∀ S ∈ large U, 0 ≤ a S) (h : ℝ) (hbudget : ∑ S ∈ large U, (a S)^2 ≤ h)
    (bad : Finset (Finset α)) (hbad : bad ⊆ U.powersetCard t)
    (hcost : ∀ I ∈ bad, 1 / (2 * (t : ℝ)^2) < loadOn U a I) :
    (bad.card : ℝ) / (U.powersetCard t).card ≤
      64 * (t : ℝ)^6 * Real.sqrt h / (N : ℝ)^2 := by
  have htN : t ≤ N := by nlinarith
  have hn : 0 < (N : ℝ) := by exact_mod_cast (show 0 < N by omega)
  have hp : 0 < (t : ℝ) := by exact_mod_cast (show 0 < t by omega)
  have size : 0 < ((U.powersetCard t).card : ℝ) := by
    rw [card_powersetCard, hU]
    exact_mod_cast Nat.choose_pos htN
  apply (div_le_iff₀ size).mpr
  calc
    _ = ∑ _ ∈ bad, (1 : ℝ) := by simp
    _ ≤ ∑ I ∈ bad, loadOn U a I * (2 * (t : ℝ)^2) := by
      apply sum_le_sum
      intro I hi
      exact ((div_lt_iff₀ (by positivity : 0 < 2 * (t : ℝ)^2)).mp (hcost I hi)).le
    _ ≤ ∑ I ∈ U.powersetCard t, loadOn U a I * (2 * (t : ℝ)^2) := by
      apply sum_le_sum_of_subset_of_nonneg hbad
      intro I _ _
      apply mul_nonneg _ (by positivity)
      apply sum_nonneg
      intro S hs
      split
      · exact ha S hs
      · exact le_rfl
    _ ≤ ((U.powersetCard t).card : ℝ) *
        (32 * ((t : ℝ)^2 / N)^2 * Real.sqrt h) * (2 * (t : ℝ)^2) := by
      rw [← sum_mul]
      exact mul_le_mul_of_nonneg_right (meanSum U hU ht hsmall a ha h hbudget) (by positivity)
    _ = _ := by field_simp; ring

#print axioms SectionCheck.probability

end SectionCheck
