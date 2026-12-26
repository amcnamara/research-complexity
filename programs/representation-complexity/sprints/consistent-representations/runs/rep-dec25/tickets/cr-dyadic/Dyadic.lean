import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Max
import Mathlib.Data.Finset.Card
import Mathlib.Algebra.Order.Group.MinMax
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Inequality (2) of matched.md given the counting inequality (1).
The directed edge set E can be any symmetric relation on the finite
set of matches satisfying the count on every induced subset. -/
namespace DyadicLists
open Finset

variable {X : Type*} [DecidableEq X]

def induced (E : Finset (X × X)) (I : Finset X) : Finset (X × X) :=
  E.filter fun e => e.1 ∈ I ∧ e.2 ∈ I

/-- Sum over levels of vertex weights by stripping the least weight
from every vertex and then deleting one now-zero vertex. -/
theorem layers (I : Finset X) (E : Finset (X × X)) (w : X → ℝ)
    (h g L : ℝ) (hh : 0 ≤ h) (hg : 0 ≤ g) (hl : 0 ≤ L)
    (hbox : ∀ i ∈ I, 0 ≤ w i ∧ w i ≤ L)
    (count : ∀ U ⊆ I, g * ((U.card : ℝ) - h) ≤ ((induced E U).card : ℝ)) :
    g * ((∑ i ∈ I, w i) - h*L) ≤ ∑ e ∈ induced E I, min (w e.1) (w e.2) := by
  induction I using Finset.strongInductionOn generalizing w L with
  | _ I ih =>
    rcases I.eq_empty_or_nonempty with he | he
    · subst I
      have he : induced E ∅ = ∅ := by ext; simp [induced]
      rw [he, sum_empty, sum_empty, zero_sub]
      exact mul_nonpos_of_nonneg_of_nonpos hg (neg_nonpos.mpr (mul_nonneg hh hl))
    obtain ⟨x, hx, hmin⟩ := I.exists_min_image w he
    let d := w x
    let J := I.erase x
    have hd : 0 ≤ d := (hbox x hx).1
    have hJ : J ⊆ I := erase_subset _ _
    have step := ih J (erase_ssubset hx) (fun i => w i - d) (L-d)
      (sub_nonneg.mpr (hbox x hx).2)
      (fun i hi => ⟨sub_nonneg.mpr (hmin i (hJ hi)), sub_le_sub_right (hbox i (hJ hi)).2 d⟩)
      (fun U hu => count U (hu.trans hJ))
    have hv : (∑ i ∈ J, (w i - d)) = ∑ i ∈ I, (w i - d) := by
      apply sum_subset hJ
      intro i hi hn
      have heq : i = x := Decidable.byContradiction fun ne => hn (mem_erase.mpr ⟨ne, hi⟩)
      rw [heq]
      exact sub_self _
    have he : (∑ e ∈ induced E J, min (w e.1 - d) (w e.2 - d)) =
        ∑ e ∈ induced E I, min (w e.1 - d) (w e.2 - d) := by
      have sub : induced E J ⊆ induced E I := by
        intro e he
        obtain ⟨he, h1, h2⟩ := mem_filter.mp he
        exact mem_filter.mpr ⟨he, hJ h1, hJ h2⟩
      apply sum_subset sub
      intro e hei hej
      obtain ⟨he, h1, h2⟩ := mem_filter.mp hei
      have lo : 0 ≤ min (w e.1 - d) (w e.2 - d) :=
        le_min (sub_nonneg.mpr (hmin _ h1)) (sub_nonneg.mpr (hmin _ h2))
      apply le_antisymm _ lo
      by_cases ha : e.1 = x
      · exact (min_le_left _ _).trans (sub_nonpos.mpr (le_of_eq (congrArg w ha)))
      by_cases hb : e.2 = x
      · exact (min_le_right _ _).trans (sub_nonpos.mpr (le_of_eq (congrArg w hb)))
      exact (hej (mem_filter.mpr ⟨he, mem_erase.mpr ⟨ha, h1⟩, mem_erase.mpr ⟨hb, h2⟩⟩)).elim
    rw [hv, he] at step
    simp only [min_sub_sub_right, sum_sub_distrib, sum_const, nsmul_eq_mul] at step
    linarith [mul_le_mul_of_nonneg_right (count I (Subset.refl _)) hd]

/-- The AM-GM step from FourMarks.crossed, with the minimum already
substituted for the common lower bound on the two products. -/
theorem pairMin {a b c d x y : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hc : 0 ≤ c) (hd : 0 ≤ d) (hx : 0 ≤ x) (hy : 0 ≤ y)
    (hx' : x ≤ a*c) (hy' : y ≤ b*d) :
    2 * min x y ≤ a*d + b*c := by
  have hp := mul_le_mul ((min_le_left x y).trans hx') ((min_le_right x y).trans hy')
    (le_min hx hy) (mul_nonneg ha hc)
  have hs : (2 * min x y)^2 ≤ (a*d+b*c)^2 := by
    nlinarith [sq_nonneg (a*d-b*c)]
  have h0 := add_nonneg (mul_nonneg ha hd) (mul_nonneg hb hc)
  nlinarith

/-- Matched-cell inequality (2), with both sides multiplied by 2ℓ.
Every ordered pair has its own summand, allowing repeated differences. -/
theorem weighted (I : Finset X) (E : Finset (X × X)) (a b w : X → ℝ)
    (h ℓ L : ℝ) (hh : 0 ≤ h) (hell : 0 ≤ ℓ) (hl : 0 ≤ L)
    (ha : ∀ i ∈ I, 0 ≤ a i) (hb : ∀ i ∈ I, 0 ≤ b i)
    (hbox : ∀ i ∈ I, 0 ≤ w i ∧ w i ≤ L)
    (hm : ∀ i ∈ I, w i ≤ a i*b i)
    (symm : ∀ e ∈ E, e.swap ∈ E)
    (count : ∀ U ⊆ I, (2*ℓ) * ((U.card : ℝ) - h) ≤ ((induced E U).card : ℝ)) :
    (2*ℓ) * ((∑ i ∈ I, w i) - h*L) ≤ ∑ e ∈ induced E I, a e.1 * b e.2 := by
  have flip : ∀ e ∈ induced E I, e.swap ∈ induced E I := by
    intro e he
    obtain ⟨he, h1, h2⟩ := mem_filter.mp he
    exact mem_filter.mpr ⟨symm e he, h2, h1⟩
  have reindex : (∑ e ∈ induced E I, a e.2 * b e.1) =
      ∑ e ∈ induced E I, a e.1 * b e.2 := by
    exact sum_nbij' Prod.swap Prod.swap flip flip (fun _ _ => rfl)
      (fun _ _ => rfl) (fun _ _ => rfl)
  refine (layers I E w h (2*ℓ) L hh (by linarith) hl hbox count).trans ?_
  have aux : 2 * (∑ e ∈ induced E I, min (w e.1) (w e.2)) ≤
      ∑ e ∈ induced E I, (a e.1 * b e.2 + a e.2 * b e.1) := by
    rw [mul_sum]
    apply sum_le_sum
    intro e he
    obtain ⟨_, h1, h2⟩ := mem_filter.mp he
    exact pairMin (ha _ h1) (ha _ h2) (hb _ h1) (hb _ h2)
      (hbox _ h1).1 (hbox _ h2).1 (hm _ h1) (hm _ h2)
  rw [sum_add_distrib, reindex] at aux
  linarith

/-- The last step of (1) given the rearrangement comparison.
W is the subgroup of size 2h, A and D are the two compressed sets,
and shift d is translation by d. The intersection counts ordered
pairs, once via their second coordinate, for this one difference. -/
theorem afterCompression (W A D : Finset X) (shift : X → X → X)
    (h ℓ K : ℝ) (hw : (W.card : ℝ) = 2*h) (hd : (D.card : ℝ) = 2*h-ℓ)
    (haW : A ⊆ W) (hdW : D ⊆ W)
    (inj : ∀ d ∈ W, Function.Injective (shift d))
    (closed : ∀ d ∈ W, ∀ x ∈ W, shift d x ∈ W)
    (comparison : (∑ d ∈ W \ D, ((A ∩ A.image (shift d)).card : ℝ)) ≤ K) :
    (2*ℓ) * ((A.card : ℝ) - h) ≤ K := by
  have size : ((W \ D).card : ℝ) = ℓ := by
    have aux : ((W \ D).card : ℝ) + (D.card : ℝ) = W.card := by
      exact_mod_cast card_sdiff_add_card_eq_card hdW
    linarith
  calc
    _ = ∑ _d ∈ W \ D, (2 * (A.card : ℝ) - (W.card : ℝ)) := by
      rw [sum_const, nsmul_eq_mul, size, hw]
      ring
    _ ≤ ∑ d ∈ W \ D, ((A ∩ A.image (shift d)).card : ℝ) := by
      apply sum_le_sum
      intro d hdiff
      have hmem := (mem_sdiff.mp hdiff).1
      have sub : A ∪ A.image (shift d) ⊆ W := by
        apply union_subset haW
        intro y hy
        obtain ⟨x, hx, rfl⟩ := mem_image.mp hy
        exact closed d hmem x (haW hx)
      have bound : ((A ∪ A.image (shift d)).card : ℝ) ≤ W.card := by
        exact_mod_cast card_le_card sub
      have eq : ((A ∪ A.image (shift d)).card : ℝ) +
          ((A ∩ A.image (shift d)).card : ℝ) = (A.card : ℝ) + A.card := by
        have eqn := card_union_add_card_inter A (A.image (shift d))
        rw [card_image_of_injective A (inj d hmem)] at eqn
        exact_mod_cast eqn
      linarith
    _ ≤ K := comparison

#print axioms afterCompression
#print axioms layers
#print axioms pairMin
#print axioms weighted
end DyadicLists
