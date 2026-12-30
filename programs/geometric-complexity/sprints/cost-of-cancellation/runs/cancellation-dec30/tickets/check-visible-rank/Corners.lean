import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Combinatorics.SetFamily.Shatter
import Mathlib.Combinatorics.Pigeonhole

/-! Turn nearly matching vertices of a cube section into exact simultaneous
corner realizations on some coordinate set outside a prescribed bad family. -/
namespace VisibleRank.Corners
noncomputable section
open Finset
variable {I : Type*} [Fintype I] [DecidableEq I]

def bit (x : Finset I) (i : I) : ℝ := if i ∈ x then 1 else -1

def misses (x : Finset I) (z : I → ℝ) : Finset I :=
  univ.filter (fun i => z i ≠ bit x i)

/-- Each wrong saturated coordinate costs two in the support deficit. -/
theorem missBound (x : Finset I) (z : I → ℝ) (box : ∀ i, |z i| ≤ 1)
    (b ρ : ℝ) (loose : ((univ.filter fun i => |z i| < 1).card : ℝ) ≤ b)
    (score : (Fintype.card I : ℝ) - ρ ≤ ∑ i, bit x i * z i) :
    ((misses x z).card : ℝ) ≤ b + ρ/2 := by
  have point (i : I) :
      2 * (if z i ≠ bit x i then (1:ℝ) else 0) ≤
        1 - bit x i * z i + 2 * (if |z i| < 1 then (1:ℝ) else 0) := by
    obtain ⟨lo, hi⟩ := abs_le.mp (box i)
    by_cases h : |z i| < 1
    · rw [if_pos h]
      unfold bit
      split_ifs <;> linarith
    · rw [if_neg h]
      rcases le_total 0 (z i) with pos | neg
      · rw [abs_of_nonneg pos] at h
        have e : z i = 1 := le_antisymm hi (le_of_not_gt h)
        simp only [bit, e]
        split_ifs <;> norm_num at *
      · rw [abs_of_nonpos neg] at h
        have e : z i = -1 := by linarith
        simp only [bit, e]
        split_ifs <;> norm_num at *
  have tot := sum_le_sum (s := univ) fun i _ => point i
  simp only [sum_add_distrib, sum_sub_distrib, sum_const, nsmul_eq_mul, mul_one,
    ← mul_sum, sum_boole, card_univ] at tot
  unfold misses
  linarith only [tot, loose, score]

def small (I : Type*) [Fintype I] (d : ℕ) : Finset (Finset I) :=
  (univ : Finset I).powerset.filter (fun s => s.card ≤ d)

omit [DecidableEq I] in
theorem smallBound (d : ℕ) (u : ℝ) (lo : 0 ≤ u) (hi : u ≤ 1) :
    ((small I d).card : ℝ) * u^d ≤ (1+u)^Fintype.card I := by
  calc
    _ = ∑ _s ∈ small I d, u^d := by rw [sum_const, nsmul_eq_mul]
    _ ≤ ∑ s ∈ small I d, u^s.card :=
      sum_le_sum fun s h => pow_le_pow_of_le_one lo hi (mem_filter.mp h).2
    _ ≤ ∑ s ∈ (univ : Finset I).powerset, u^s.card :=
      sum_le_sum_of_subset_of_nonneg (filter_subset _ _) fun _ _ _ => by positivity
    _ = _ := by
      have e := prod_one_add (f := fun _ : I => u) univ
      simpa only [prod_const, card_univ] using e.symm

/-- Group nearly matching signs by erasures and their values there.
An exact shattered set cannot contain any erased position. -/
theorem exactCorners (good bad : Finset (Finset I)) (z : Finset I → I → ℝ) (d : ℕ)
    (size : (small I d).card ^ 2 * bad.card < good.card)
    (near : ∀ x ∈ good, (misses x (z x)).card ≤ d) :
    ∃ U : Finset I, U ∉ bad ∧
      ∀ y ⊆ U, ∃ x ∈ good, ∀ i ∈ U, z x i = bit y i := by
  let B (x) := misses x (z x)
  let tag (x) := (B x, B x ∩ x)
  have tags (x) (h : x ∈ good) : tag x ∈ small I d ×ˢ small I d := by
    have sub : B x ∩ x ⊆ B x := inter_subset_left
    exact mem_product.mpr ⟨mem_filter.mpr ⟨mem_powerset.mpr (subset_univ _), near x h⟩,
      mem_filter.mpr ⟨mem_powerset.mpr (subset_univ _), (card_le_card sub).trans (near x h)⟩⟩
  rw [sq, ← card_product] at size
  obtain ⟨t, _, many⟩ := exists_lt_card_fiber_of_mul_lt_card_of_maps_to tags size
  let C := good.filter fun x => tag x = t
  have nsub : ¬ C.shatterer ⊆ bad :=
    fun sub => (not_le.mpr many) ((card_le_card_shatterer C).trans (card_le_card sub))
  obtain ⟨U,hU,ok⟩ := not_subset.mp nsub
  have sh := mem_shatterer.mp hU
  obtain ⟨p, hp, full⟩ := sh (Subset.refl U)
  obtain ⟨q, hq, empty⟩ := sh (empty_subset U)
  have fixed (x) (h : x ∈ C) : B x = t.1 ∧ B x ∩ x = t.2 := by
    have same : tag x = t := (mem_filter.mp h).2
    exact ⟨congrArg Prod.fst same, congrArg Prod.snd same⟩
  have off (i) (hi : i ∈ U) : i ∉ t.1 := by
    intro it
    have ip : i ∈ p := (mem_inter.mp (show i ∈ U ∩ p by rw [full]; exact hi)).2
    have jt : i ∈ t.2 := by
      rw [← (fixed _ hp).2]
      exact mem_inter.mpr ⟨by rw [(fixed _ hp).1]; exact it, ip⟩
    rw [← (fixed _ hq).2] at jt
    have iq : i ∈ U ∩ q := mem_inter.mpr ⟨hi,(mem_inter.mp jt).2⟩
    rw [empty] at iq
    simp at iq
  refine ⟨U,ok,?_⟩
  intro y hy
  obtain ⟨x,hx,ex⟩ := sh hy
  refine ⟨x,(mem_filter.mp hx).1,?_⟩
  intro i hi
  have clean : i ∉ B x := by rw [(fixed _ hx).1]; exact off i hi
  have e : z x i = bit x i := by
    simpa only [B, misses, mem_filter, mem_univ, true_and, ne_eq, not_not] using clean
  rw [e, ← ex]
  simp [bit, hi]

#print axioms missBound
#print axioms smallBound
#print axioms exactCorners
end
end VisibleRank.Corners
