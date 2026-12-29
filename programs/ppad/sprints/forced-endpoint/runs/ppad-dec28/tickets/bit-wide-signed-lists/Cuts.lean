import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Two cuts of the same finite set, cuts.md (10)-(11). Indices are
distinct even at coincident positions. The input prices are the separate
left and right counts from the mixed differences at each cut. -/
namespace WideCuts
open Finset Real

theorem short_dist {x : ℝ} (hx : 0 ≤ x) (hs : x ≤ 1/16) :
    x / 2 ≤ 1 - exp (-x) := by
  rw [exp_neg]
  apply le_of_mul_le_mul_right _ (exp_pos x)
  rw [sub_mul, inv_mul_cancel₀ (exp_pos x).ne']
  nlinarith [mul_le_mul_of_nonneg_right (add_one_le_exp x) (show 0 ≤ 1 - x/2 by linarith)]

theorem inner_price {β δ l r a : ℝ} (hb : 0 < β) (hr : 0 ≤ r)
    (density : β * (l+r) ≤ 1/128) (mixed : 2*a ≤ 4*β^2*l*r + δ/128) {s : ℝ}
    (inner : r ≤ s) : a ≤ β*s/64 + δ/256 := by
  have h : 4*β^2*l*r = 4*(β*l)*(β*r) := by ring
  rw [h] at mixed
  have hl' : β*l ≤ 1/128 := by nlinarith [mul_nonneg hb.le hr]
  have p := mul_le_mul_of_nonneg_right hl' (mul_nonneg hb.le hr)
  linarith [mul_le_mul_of_nonneg_left inner hb.le]

variable {I : Type*} [Fintype I] [DecidableEq I]

noncomputable def before (x : I → ℝ) (z : ℝ) : Finset I := univ.filter (fun i => x i < z)
noncomputable def left (x : I → ℝ) (R z : ℝ) : Finset I :=
  univ.filter (fun i => x i < z ∧ z - x i ≤ R)
noncomputable def right (x : I → ℝ) (R z : ℝ) : Finset I :=
  univ.filter (fun i => z ≤ x i ∧ x i - z ≤ R)

structure Cut (x : I → ℝ) (F : Finset I → ℝ) (β δ R z : ℝ) : Prop where
  no_tie : ∀ i, x i ≠ z
  gap : δ/8 ≤ F (before x z)
  density : β * ((left x R z).card + ((right x R z).card : ℝ)) ≤ 1/128
  mixed : 2 * F (before x z) ≤
    4 * β^2 * (left x R z).card * (right x R z).card + δ/128

theorem separated {x : I → ℝ} {F : Finset I → ℝ} {β δ R z y : ℝ}
    (hd : 0 < δ) (hb : δ ≤ β) (hR : 0 < R) (distance : R ≤ y-z)
    (a : Cut x F β δ R z) (b : Cut x F β δ R y)
    (small : ∀ S : Finset I, β*S.card ≤ 1/16 → β*S.card ≤ F S)
    (triangle : ∀ A B : Finset I, A ⊆ B →
       1 - exp (-F (B \ A)) ≤ (1 - exp (-F A)) + (1 - exp (-F B))) :
    1/16 < β * ((before x y).card - ((before x z).card : ℝ)) := by
  have hβ := hd.trans_le hb
  let M := before x y \ before x z
  have incl : before x z ⊆ before x y := by
    intro i hi
    have hz := (mem_filter.mp hi).2
    exact mem_filter.mpr ⟨mem_univ i, by linarith⟩
  have r : right x R z ⊆ M := by
    intro i hi
    obtain ⟨hz, hr⟩ := (mem_filter.mp hi).2
    have hy : x i < y := lt_of_le_of_ne (by linarith) (b.no_tie i)
    exact mem_sdiff.mpr ⟨mem_filter.mpr ⟨mem_univ _, hy⟩,
      fun h => (not_lt_of_ge hz) (mem_filter.mp h).2⟩
  have l : left x R y ⊆ M := by
    intro i hi
    obtain ⟨hy, hr⟩ := (mem_filter.mp hi).2
    have hz : z ≤ x i := by linarith
    exact mem_sdiff.mpr ⟨mem_filter.mpr ⟨mem_univ _, hy⟩,
      fun h => (not_lt_of_ge hz) (mem_filter.mp h).2⟩
  have e : (M.card : ℝ) + (before x z).card = (before x y).card := by
    exact_mod_cast card_sdiff_add_card_eq_card incl
  rw [← e, add_sub_cancel_right]
  have pa := inner_price hβ (Nat.cast_nonneg _)
    a.density a.mixed (Nat.cast_le.mpr (card_le_card r))
  have pb : F (before x y) ≤ β*M.card/64 + δ/256 := by
    apply inner_price (l := (right x R y).card) hβ (Nat.cast_nonneg (left x R y).card) _ _ (Nat.cast_le.mpr (card_le_card l))
    · rw [add_comm]
      exact b.density
    · rw [mul_right_comm]
      exact b.mixed
  by_cases h0 : M.card = 0
  · rw [h0, Nat.cast_zero] at pa
    linarith [a.gap]
  have hn : (1:ℝ) ≤ M.card := by exact_mod_cast Nat.one_le_iff_ne_zero.mpr h0
  have hpos : δ ≤ β*M.card := hb.trans (le_mul_of_one_le_right hβ.le hn)
  refine lt_of_not_ge ?_
  intro hs
  have lower := short_dist (hd.le.trans hpos) hs
  have step := exp_le_exp.mpr (neg_le_neg (small M hs))
  have upper : 1 - exp (-F M) ≤
      (1 - exp (-F (before x z))) + (1 - exp (-F (before x y))) :=
    triangle _ _ incl
  linarith [add_one_le_exp (-F (before x z)), add_one_le_exp (-F (before x y))]

theorem same_bin {β i j : ℝ} (hi : 0 ≤ β*i)
    (same : ⌊16*β*i⌋₊ = ⌊16*β*j⌋₊) : β*(j-i) < 1/16 := by
  have low := Nat.floor_le (show 0 ≤ 16*β*i by linarith)
  rw [same] at low
  linarith [Nat.lt_floor_add_one (16*β*j)]

#print axioms short_dist
#print axioms inner_price
#print axioms separated
#print axioms same_bin
end WideCuts
