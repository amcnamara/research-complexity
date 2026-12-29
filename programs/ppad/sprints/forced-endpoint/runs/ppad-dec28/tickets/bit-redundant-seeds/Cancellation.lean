import Mathlib.Algebra.BigOperators.Group.Finset.Powerset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

/-! The Fourier cancellation and subset expansion in width.md.
The signs are folded into step, so lag j equals (-1)^j times the j-th
backward difference. Negative-law weights need not be positive here. -/
namespace Cancelling
open Finset
open scoped Classical
noncomputable section
variable {I Y : Type} [DecidableEq I]

def chi (x : I → ℝ) (R : Finset I) := ∏ i ∈ R, x i

theorem pair (S T : Finset I) (x y : I → ℝ) (p : ℤ → ℝ)
    (bad : ∃ i ∈ S, i ∈ T ∧ x i * y i = -1) :
    (∑ R ∈ S.powerset, p (R \ T).card * chi x R * chi y R) = 0 := by
  obtain ⟨i,hi,ht,hxy⟩ := bad
  rw [← insert_erase hi, sum_powerset_insert (not_mem_erase _ _), ← sum_add_distrib]
  refine sum_eq_zero fun R hR => ?_
  have ni : i ∉ R := fun h => not_mem_erase _ _ (mem_powerset.mp hR h)
  have s : insert i R \ T = R \ T := by
    ext u
    by_cases he : u = i
    · simp [he,ht]
    · simp [he]
  unfold chi
  rw [s, prod_insert ni, prod_insert ni]
  linear_combination (p ↑(R \ T).card * (∏ j ∈ R, x j) * (∏ j ∈ R, y j)) * hxy

def coef (B : Finset Y) (w : Y → ℝ) (y : Y → I → ℝ) (R : Finset I) :=
  ∑ b ∈ B, w b * chi (y b) R

theorem cancel (S T : Finset I) (x : I → ℝ) (p : ℤ → ℝ)
    (B : Finset Y) (w : Y → ℝ) (y : Y → I → ℝ)
    (bad : ∀ b ∈ B, ∃ i ∈ S, i ∈ T ∧ x i * y b i = -1) :
    (∑ R ∈ S.powerset, p (R \ T).card * chi x R * coef B w y R) = 0 := by
  unfold coef
  simp_rw [mul_sum]
  rw [sum_comm]
  refine sum_eq_zero fun b hb => ?_
  have h := congrArg (fun z => w b * z) (pair S T x (y b) p (bad b hb))
  dsimp only at h
  rw [mul_sum, mul_zero] at h
  exact (sum_congr rfl fun _ _ => by ring).trans h

def lag (p : ℤ → ℝ) : ℕ → ℤ → ℝ
  | 0 => p
  | j+1 => fun r => lag p j (r-1) - lag p j r

theorem shift (U : Finset I) (p : ℤ → ℝ) (r : ℤ) :
    (∑ J ∈ U.powerset, lag p J.card r) = p (r - U.card) := by
  induction U using Finset.induction_on generalizing r with
  | empty => simp [lag]
  | @insert i U ni ih =>
    rw [sum_powerset_insert ni, ← sum_add_distrib, card_insert_of_not_mem ni]
    calc
      _ = ∑ J ∈ U.powerset, lag p J.card (r-1) := by
        refine sum_congr rfl fun J hJ => ?_
        have hx : i ∉ J := fun h => ni (mem_powerset.mp hJ h)
        rw [card_insert_of_not_mem hx, lag]
        ring
      _ = _ := by rw [ih]; simp only [Int.natCast_add, Int.natCast_one]; congr 1; ring

theorem outside (R T : Finset I) (p : ℤ → ℝ) :
    (∑ J ∈ T.powerset, if J ⊆ R then lag p J.card R.card else 0) = p (R \ T).card := by
  have eq : T.powerset.filter (fun J => J ⊆ R) = (T ∩ R).powerset := by
    ext J
    simp [subset_inter_iff]
  have c := card_sdiff_add_card_inter R T
  rw [← sum_filter, eq, shift, inter_comm T R]
  congr 1
  omega

/-- The orders can be grouped after the equality. -/
theorem split (S T : Finset I) (x : I → ℝ) (p : ℤ → ℝ)
    (B : Finset Y) (w : Y → ℝ) (y : Y → I → ℝ)
    (bad : ∀ b ∈ B, ∃ i ∈ S, i ∈ T ∧ x i * y b i = -1) :
    (∑ R ∈ S.powerset, p R.card * chi x R * coef B w y R) =
     -∑ J ∈ T.powerset.erase ∅, ∑ R ∈ S.powerset,
        (if J ⊆ R then lag p J.card R.card else 0) * chi x R * coef B w y R := by
  let g (J : Finset I) := ∑ R ∈ S.powerset,
      (if J ⊆ R then lag p J.card R.card else 0) * chi x R * coef B w y R
  have z : (∑ J ∈ T.powerset, g J) = 0 := by
    unfold g
    rw [sum_comm]
    simp_rw [← sum_mul, outside]
    exact cancel S T x p B w y bad
  have e : (∅ : Finset I) ∈ T.powerset := by simp
  have h := (add_sum_erase T.powerset g e).trans z
  have z0 := eq_neg_of_add_eq_zero_left h
  change _ = -∑ J ∈ T.powerset.erase ∅, g J
  rw [← z0]
  simp [g, lag]

#print axioms pair
#print axioms cancel
#print axioms shift
#print axioms outside
#print axioms split
end
end Cancelling
