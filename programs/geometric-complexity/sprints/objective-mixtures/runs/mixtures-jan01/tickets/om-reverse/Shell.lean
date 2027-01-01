import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Piecewise
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.SymmDiff
import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Fintype.Card
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Counts for fixed target winners and slack estimates in quadratic interpolation
coordinates. The affine interpretation, facet perturbation, costs and
projection arguments are in the accompanying note.
-/
namespace MixtureShell
open Finset
open scoped symmDiff

abbrev Word (m : ℕ) := Finset (Fin m)
variable {m : ℕ}

def shell (w : Word m) : Finset (Word m) :=
  ((univ.powersetCard 1 ∪ univ.powersetCard 2) : Finset (Word m)).image (w ∆ ·)

def missed (W : Finset (Word m)) := (univ : Finset (Fin m)).powerset \ W.biUnion shell

theorem chart_count (W : Finset (Word m)) :
    2 ^ m ≤ (missed W).card + W.card * (m + m.choose 2) := by
  have hs (w : Word m) : (shell w).card ≤ m + m.choose 2 := by
    apply card_image_le.trans
    apply (card_union_le _ _).trans
    simp [card_powersetCard]
  have ht : (W.biUnion shell).card ≤ W.card * (m + m.choose 2) := by
    refine card_biUnion_le.trans ((sum_le_sum (fun w _ => hs w)).trans ?_)
    simp
  have hsub : W.biUnion shell ⊆ (univ : Finset (Fin m)).powerset :=
    fun _ _ => mem_powerset.mpr (subset_univ _)
  have he := card_sdiff_add_card_eq_card hsub
  rw [card_powerset, card_univ, Fintype.card_fin] at he
  exact he.symm.le.trans (Nat.add_le_add_left ht _)

theorem missing_distance {W : Finset (Word m)} {x w : Word m}
    (hx : x ∈ missed W) (hw : w ∈ W) :
    (w ∆ x).card = 0 ∨ 3 ≤ (w ∆ x).card := by
  have h : (w ∆ x).card ≠ 1 ∧ (w ∆ x).card ≠ 2 := by
    by_contra! bad
    apply (mem_sdiff.mp hx).2
    apply mem_biUnion.mpr
    refine ⟨w, hw, mem_image.mpr ⟨w ∆ x, ?_, symmDiff_symmDiff_cancel_left _ _⟩⟩
    rw [mem_union, mem_powersetCard, mem_powersetCard]
    by_cases h1 : (w ∆ x).card = 1
    · exact Or.inl ⟨subset_univ _, h1⟩
    · exact Or.inr ⟨subset_univ _, bad h1⟩
  omega

/-- The reading is the slack in shell coordinates. A and B are sums on singletons and
doubletons of a subset of size k. -/
noncomputable def reading (c k A B : ℝ) :=
  (k-1)*(k-2)/2*c + (2-k)*A + B

/-- A winner is the center or has weight at least d. -/
theorem winner_bound {d k c a b A : ℝ}
    (hd : 3 ≤ d) (hc : 0 ≤ c) (ha : 0 ≤ a) (hb : 0 ≤ b) (hA : a ≤ A)
    (hk : k = 0 ∨ d ≤ k) (hw : reading c k a b = 0) :
    (d-1)*c ≤ 2*A := by
  unfold reading at hw
  rcases hk with h | h
  · subst k
    have hz : c = 0 := by linarith
    rw [hz]
    linarith
  · have hpos : 0 < k-2 := by linarith
    have hstep : (k-1)*c ≤ 2*a := by
      apply le_of_mul_le_mul_left _ hpos
      linarith
    linarith [mul_nonneg (sub_nonneg.mpr h) hc]

/-- The unnormalised slack stays positive with a uniform share of the
nonnegative mass, including when the center itself ties. -/
theorem retained_slack {d c A B m : ℝ} (hm : 0 < m) (hb : 0 ≤ B)
    (h : (d-1)*c ≤ 2*A) (hne : 0 < A + B/m) :
    0 < A + B/m - (d-1)/4*c ∧
    A + B/m ≤ 2*(A + B/m - (d-1)/4*c) := by
  have h' := div_nonneg hb hm.le
  constructor <;> linarith

/-- An ordered pair sum in ordinary bit coordinates becomes a sum of
off-diagonal two-bit readings. For the application q is symmetric with
zero diagonal. The identity itself allows any q. -/
theorem interpolation {ι : Type*} [DecidableEq ι] (W : Finset ι) (c : ℝ)
    (l : ι → ℝ) (q : ι → ι → ℝ) :
    c + (∑ i ∈ W, l i) + (∑ i ∈ W, ∑ j ∈ W, q i j)/2 =
      reading c W.card (∑ i ∈ W, (c + l i))
        ((∑ i ∈ W, ∑ j ∈ W, (c + l i + l j + q i j -
          if i = j then c + 2*l i else 0))/2) := by
  have h : (∑ i ∈ W, ∑ j ∈ W, (if i = j then c + 2*l i else 0)) =
      ∑ i ∈ W, (c + 2*l i) := by
    apply sum_congr rfl
    intro i hi
    exact (sum_ite_eq W i (fun _ => c + 2*l i)).trans (if_pos hi)
  unfold reading
  simp only [sum_sub_distrib, h, sum_add_distrib, sum_const,
    nsmul_eq_mul, ← Finset.mul_sum]
  ring

/-- A bound in units of the largest word slack. u is the weight of any
word, with singleton and pair sums x and y inside the word. -/
theorem scale_bound {m d c A B u x y : ℝ} (hm : 4 ≤ m) (hd : 3 ≤ d) (hl : d ≤ m)
    (hc : 0 ≤ c) (ha : 0 ≤ A) (hb : 0 ≤ B) (hu : 0 ≤ u) (hv : u ≤ m)
    (hx : 0 ≤ x) (hX : x ≤ A) (hY : y ≤ B)
    (h : (d-1)*c ≤ 2*A) :
    (d-1)*reading c u x y ≤ 2*m^2*(A+B/m) := by
  have hp : 0 < m := by linarith
  have hquad : (u-1)*(u-2) ≤ m^2 := by
    rcases le_total u 2 with he|he
    · nlinarith [mul_nonneg hu (show 0 ≤ 2-u by linarith)]
    · nlinarith [mul_nonneg (sub_nonneg.mpr hv) (show 0 ≤ m+u by linarith)]
  have hs : reading c u x y ≤ m^2/2*c + 2*A + B := by
    unfold reading
    linarith [mul_le_mul_of_nonneg_right hquad hc, mul_nonneg hu hx]
  have hmul := mul_le_mul_of_nonneg_left hs (show 0 ≤ d-1 by linarith)
  have h1 := mul_le_mul_of_nonneg_left h (sq_nonneg m)
  have h2 := mul_le_mul_of_nonneg_right (show 2*(d-1) ≤ m^2 by nlinarith) ha
  have h3 := mul_le_mul_of_nonneg_right (show d-1 ≤ 2*m by linarith) hb
  have h4 : m^2*(B/m) = m*B := by
    rw [pow_two, mul_assoc, mul_div_cancel₀ B hp.ne']
  linarith

/-- For every other shell with center distance j, the sum on the
singletons alone exceeds the charge by at least one. -/
theorem other_center {m d j : ℝ} (hm : 4 ≤ m) (hd : d ≤ m)
    (hj : 1 ≤ j) (hj' : j ≤ m) (hg : 0 ≤ (j-1)*(j-2)/2) :
    1 ≤ j*((j-2)*(j-3)/2) + (m-j)*(j*(j-1)/2) - (d-1)/4*((j-1)*(j-2)/2) := by
  have h1 := mul_nonneg (sub_nonneg.mpr hj) (sub_nonneg.mpr hj')
  have h2 := mul_nonneg (sub_nonneg.mpr hm) (sub_nonneg.mpr hj)
  have h3 := mul_nonneg (show 0 ≤ (m-3) - (d-1)/4 by linarith) hg
  linarith

#print axioms interpolation
#print axioms scale_bound
#print axioms other_center

#print axioms chart_count
#print axioms missing_distance
#print axioms winner_bound
#print axioms retained_slack
end MixtureShell
