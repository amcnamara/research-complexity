import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Analysis.Convex.SpecificFunctions.Basic
import Mathlib.Analysis.Convex.Jensen

/-!
Finite counts and conditional moment used in unary.md, separate from Collision.lean.

Keep is the set of outcomes retaining the distinguished factor. The read counts
of the other factors form a fixed partition of some of the remaining bits.
Pairwise co-retention bounds, not mutual independence, suffice in this step.

The second theorem starts *after* the retained bits are fixed. Its hypothesis
is a mixture of product laws on the free locations, with label-dependent costs.
It does not assert that conditioning on an injection gives such a law.
-/
namespace PlantedDepth

open Finset

variable {Ω F : Type*} [DecidableEq F]

def extra (others : Finset F) (reads : F → ℕ) (kept : Ω → Finset F) (w : Ω) : ℕ :=
  ∑ j ∈ others, if j ∈ kept w then reads j else 0

theorem retain_and_free (keep : Finset Ω) (others : Finset F)
    (reads : F → ℕ) (kept : Ω → Finset F) (total r own : ℕ)
    (hr : 0 < r) (hown : 16 * own ≤ r)
    (hall : ∑ j ∈ others, reads j ≤ r)
    (hkeep : total = 32 * keep.card)
    (hpair : ∀ j ∈ others, 32 * (keep.filter fun w => j ∈ kept w).card ≤ keep.card) :
    total ≤ 64 * (keep.filter fun w => 8 * (own + extra others reads kept w) ≤ r).card := by
  let seen := extra others reads kept
  have hsum : 32 * ∑ w ∈ keep, seen w ≤ keep.card * r := by
    unfold seen extra
    rw [Finset.sum_comm, Finset.mul_sum]
    apply le_trans _ (Nat.mul_le_mul_left keep.card hall)
    rw [Finset.mul_sum]
    apply Finset.sum_le_sum
    intro j hj
    rw [← Finset.sum_filter, Finset.sum_const, nsmul_eq_mul, Nat.cast_id, ← Nat.mul_assoc]
    exact Nat.mul_le_mul_right _ (hpair j hj)
  have hsplit : keep.card * r ≤
      (keep.filter fun w => 8 * (own + seen w) ≤ r).card * r + 16 * ∑ w ∈ keep, seen w := by
    calc
      _ = ∑ _w ∈ keep, r := by rw [Finset.sum_const, nsmul_eq_mul, Nat.cast_id]
      _ ≤ ∑ w ∈ keep, ((if 8 * (own + seen w) ≤ r then r else 0) + 16 * seen w) := by
        apply Finset.sum_le_sum
        intro w _
        split <;> omega
      _ = _ := by
        rw [Finset.sum_add_distrib, ← Finset.sum_filter, Finset.sum_const, nsmul_eq_mul,
            Nat.cast_id, Finset.mul_sum]
  rw [hkeep]
  apply Nat.le_of_mul_le_mul_right _ hr
  rw [Nat.mul_assoc, Nat.mul_assoc]
  change 32 * (keep.card * r) ≤ 64 * ((keep.filter fun w => 8 * (own + seen w) ≤ r).card * r)
  omega

/-- Conditional on a fixed exposure. E indexes free roles, A locations, and
L the joint labels for retained factors. The chord can be instantiated with
cost 2^(192 * v) and slope 2^192 - 1. -/
theorem free_moment {E A L : Type*} [Fintype E] [DecidableEq E] [Fintype A] [Fintype L]
    (p : E → A → ℝ) (q : L → ℝ) (v cost : L → E → A → ℝ)
    (ρ B slope η : ℝ)
    (hρ : 0 ≤ ρ) (hs : 0 ≤ slope) (hbudget : slope * ρ * B ≤ η)
    (hp : ∀ i x, 0 ≤ p i x ∧ p i x ≤ ρ) (hpone : ∀ i, ∑ x, p i x = 1)
    (hq : ∀ l, 0 ≤ q l) (hqone : ∑ l, q l = 1)
    (hv : ∀ l i x, 0 ≤ v l i x) (hmass : ∀ l i, ∑ x, v l i x ≤ B)
    (hchord : ∀ l i x, 0 ≤ cost l i x ∧ cost l i x ≤ 1 + slope * v l i x) :
    ∑ l, q l * ∑ a : E → A, ∏ i, (p i (a i) * cost l i (a i))
      ≤ (1 + η) ^ Fintype.card E := by
  have single (l : L) (i : E) : ∑ x, p i x * cost l i x ≤ 1 + η := by
    calc
      _ ≤ ∑ x, (p i x + slope * ρ * v l i x) := by
        apply Finset.sum_le_sum
        intro x _
        calc
          _ ≤ p i x * (1 + slope * v l i x) :=
            mul_le_mul_of_nonneg_left (hchord l i x).2 (hp i x).1
          _ = p i x + slope * p i x * v l i x := by ring
          _ ≤ _ := add_le_add_left
            (mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left (hp i x).2 hs) (hv l i x)) _
      _ ≤ _ := by
        rw [Finset.sum_add_distrib, hpone, ← Finset.mul_sum]
        exact add_le_add_left
          ((mul_le_mul_of_nonneg_left (hmass l i) (mul_nonneg hs hρ)).trans hbudget) _
  calc
    _ ≤ ∑ l, q l * (1 + η) ^ Fintype.card E := by
      apply Finset.sum_le_sum
      intro l _
      apply mul_le_mul_of_nonneg_left _ (hq l)
      rw [← Fintype.prod_sum (fun (i : E) (x : A) => p i x * cost l i x)]
      apply le_trans (b := ∏ _i : E, (1 + η))
      · apply Finset.prod_le_prod
        · exact fun i _ => Finset.sum_nonneg fun x _ => mul_nonneg (hp i x).1 (hchord l i x).1
        · exact fun i _ => single l i
      · rw [Finset.prod_const, Finset.card_univ]
    _ = _ := by rw [← Finset.sum_mul, hqone, one_mul]

/-- Variable retention rate for binary.md. On retaining the distinguished
factor, 'more' counts bits seen in other retained factors. We use the
conditional first moment in unnormalized form. -/
theorem light_survival (keep : Finset Ω) (μ more : Ω → ℝ) (r own θ : ℝ)
    (hr : 0 < r) (ht : 0 < θ) (hown : own ≤ θ*r)
    (hμ : ∀ w, 0 ≤ μ w) (hmore : ∀ w, 0 ≤ more w)
    (hmass : ∑ w ∈ keep, μ w = θ/2)
    (hexp : ∑ w ∈ keep, μ w * more w ≤ (θ/2)*(θ*r/2)) :
    θ/4 ≤ ∑ w ∈ keep, if own + more w ≤ 2*θ*r then μ w else 0 := by
  have h : (∑ w ∈ keep, μ w) * (θ*r) ≤
      (∑ w ∈ keep, if own + more w ≤ 2*θ*r then μ w else 0) * (θ*r) +
      ∑ w ∈ keep, μ w * more w := by
    rw [Finset.sum_mul, Finset.sum_mul, ← Finset.sum_add_distrib]
    apply Finset.sum_le_sum
    intro w _
    split
    · exact le_add_of_nonneg_right (mul_nonneg (hμ w) (hmore w))
    · rw [zero_mul, zero_add]
      exact mul_le_mul_of_nonneg_left (by linarith) (hμ w)
  rw [hmass] at h
  apply le_of_mul_le_mul_right _ (mul_pos ht hr)
  linarith only [h, hexp]

/-- For a fixed word and label vector, the survival events for different
hits may be arbitrarily correlated. The exponent on the right is scaled so
that it compensates for the lower bound on each individual survival rate. -/
theorem thin_exp {H : Type*} (hits : Finset H) (draws : Finset Ω)
    (v : H → ℝ) (μ : Ω → ℝ) (survives : H → Ω → Prop)
    [∀ i, DecidablePred (survives i)] (a b c : ℝ)
    (hb : 0 ≤ b) (hscale : a = b * c)
    (hv : ∀ i ∈ hits, 0 ≤ v i)
    (hμ : ∀ w ∈ draws, 0 ≤ μ w) (hone : ∑ w ∈ draws, μ w = 1)
    (hrate : ∀ i ∈ hits, c ≤ ∑ w ∈ draws, if survives i w then μ w else 0) :
    Real.exp (a * ∑ i ∈ hits, v i) ≤
      ∑ w ∈ draws, μ w * Real.exp (b * ∑ i ∈ hits, if survives i w then v i else 0) := by
  let keptValue (w : Ω) := ∑ i ∈ hits, if survives i w then v i else 0
  have h : c * ∑ i ∈ hits, v i ≤ ∑ w ∈ draws, μ w * keptValue w := by
    calc
      _ ≤ ∑ i ∈ hits, (∑ w ∈ draws, if survives i w then μ w else 0) * v i := by
        rw [Finset.mul_sum]
        exact Finset.sum_le_sum fun i hi => mul_le_mul_of_nonneg_right (hrate i hi) (hv i hi)
      _ = _ := by
        unfold keptValue
        simp only [Finset.sum_mul, Finset.mul_sum, ite_mul, mul_ite, zero_mul, mul_zero]
        exact Finset.sum_comm
  have hj := convexOn_exp.map_sum_le (p := fun w => b * keptValue w) hμ hone
    (fun _ _ => Set.mem_univ _)
  simp only [smul_eq_mul] at hj
  apply le_trans _ hj
  apply Real.exp_le_exp.mpr
  rw [hscale, mul_assoc]
  apply le_trans (mul_le_mul_of_nonneg_left h hb)
  rw [Finset.mul_sum]
  exact le_of_eq (Finset.sum_congr rfl fun w _ => mul_left_comm b (μ w) (keptValue w))

#print axioms light_survival
#print axioms thin_exp
#print axioms retain_and_free
#print axioms free_moment

end PlantedDepth
