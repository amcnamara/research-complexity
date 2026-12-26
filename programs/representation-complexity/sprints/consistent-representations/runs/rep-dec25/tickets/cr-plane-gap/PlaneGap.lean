import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-! Arithmetic and finite sums for reverse.md and distance.md.
    No inference from a numerical search. -/
namespace PlaneGap
open Finset
noncomputable section

/-- In the half-balanced case split the signed row contribution linearly.
The retained, uncapped sum has already been bounded by the pair argument. -/
theorem splitRows {X : Type*} (I : Finset X) (row raw α : X → ℝ)
    {M R t : ℝ} (hR : 0 ≤ R) (ht : 0 ≤ t)
    (hα : ∀ i ∈ I, 0 ≤ α i ∧ α i ≤ 1)
    (hcard : ∑ i ∈ I, α i ≤ 3*M)
    (hu : ∀ i ∈ I, row i ≤ raw i)
    (hr : ∀ i ∈ I, row i ≤ R*t)
    (hp : ∑ i ∈ I, (1-α i)*raw i ≤ 0) :
    ∑ i ∈ I, row i ≤ 3*M*R*t := by
  calc
    _ ≤ ∑ i ∈ I, ((1-α i)*raw i + α i*(R*t)) := by
      apply sum_le_sum
      intro i hi
      have a := mul_le_mul_of_nonneg_left (hu i hi) (sub_nonneg.mpr (hα i hi).2)
      have b := mul_le_mul_of_nonneg_left (hr i hi) (hα i hi).1
      linarith
    _ ≤ 3*M*R*t := by
      rw [sum_add_distrib, ← sum_mul]
      linarith [mul_le_mul_of_nonneg_right hcard (mul_nonneg hR ht)]

/-- After trimming the dominant cell to half, test it with the two other
positive cells ignored. This case has the dominant cell in T. -/
theorem afterTrim {clippedJ others halfMass omitted outside err : ℝ}
    (ho : 0 ≤ omitted)
    (hq : clippedJ ≤ omitted + outside + err)
    (hrest : others ≤ halfMass - omitted - outside) :
    2*(clippedJ + others) - 2*halfMass - 2*omitted ≤ 2*err := by
  linarith

/-- The one-exception quarter bound subtracts exactly the three representative
masses on a nonzero mask because the six comparisons come in equal pairs. -/
theorem pairedCharge {hit a b c cost : ℝ}
    (h : hit ≤ (a + a + b + b + c + c)/2 + cost) :
    hit - a - b - c ≤ cost := by
  linarith

-- x,y,z are clipped masses on T and i,j,k are their nonnegative excesses.
-- c is the omitted cell. The exterior cells have masses d,e,f,g.
def signed (x y z i j k c d e f g : ℝ) : ℝ :=
  x+y+z-(i+j+k)-3*c-(d+e+f+g)

def diag (x y z i j k c d e f g : ℝ) : ℝ :=
  2*(x^2+y^2+z^2) - ((x+i)^2+(y+j)^2+(z+k)^2) -
    3*c^2-(d^2+e^2+f^2+g^2)

def mixed (x y full c d e f g : ℝ) : ℝ :=
  x*y - c*full - d*e - f*g

set_option maxHeartbeats 800000 in
/-- Equations (5) and (6) as one identity with explicit slack.
The last two lines are the six losses in bounding the overshoots. -/
theorem expansion (x y z i j k c d e f g m : ℝ) :
    let r := signed x y z i j k c d e f g
    let u := d+e+f+g
    diag x y z i j k c d e f g +
      2*(mixed x y (z+k) c d e f g + mixed x z (y+j) c d f e g +
         mixed y z (x+i) c d g e f) =
    r^2 + 2*(i+j+k)*(r-m) + 4*c*u + 2*r*(2*c+u) +
      2*(i*(c+u+m-x) + j*(c+u+m-y) + k*(c+u+m-z)) +
      2*(i*j + i*k + j*k) := by
  dsimp [diag, mixed, signed]
  ring

/-- Carry through the three distinct pairings of four exterior labels.
Assume the per-cell quarter comparisons, the even-mask estimate and
the three summed nonzero-mask estimates, with m = M t. -/
theorem closeSquare {x y z i j k c d e f g m L : ℝ}
    (hi : 0 ≤ i) (hj : 0 ≤ j) (hk : 0 ≤ k)
    (hc : 0 ≤ c) (hu : 0 ≤ d+e+f+g) (hm : 0 ≤ m)
    (hx : x ≤ c+(d+e+f+g)+m) (hy : y ≤ c+(d+e+f+g)+m)
    (hz : z ≤ c+(d+e+f+g)+m)
    (hr : m ≤ signed x y z i j k c d e f g)
    (h0 : diag x y z i j k c d e f g ≤ (3*L+6)*m^2/2)
    (h1 : mixed x y (z+k) c d e f g ≤ m^2)
    (h2 : mixed x z (y+j) c d f e g ≤ m^2)
    (h3 : mixed y z (x+i) c d g e f ≤ m^2) :
    (signed x y z i j k c d e f g)^2 ≤ (3*L/2+9)*m^2 := by
  let r := signed x y z i j k c d e f g
  let u := d+e+f+g
  have hU : 0 ≤ u := hu
  have ha : 0 ≤ r := hm.trans hr
  have hb : 0 ≤ r-m := sub_nonneg.mpr hr
  have hX : 0 ≤ c+u+m-x := sub_nonneg.mpr hx
  have hY : 0 ≤ c+u+m-y := sub_nonneg.mpr hy
  have hZ : 0 ≤ c+u+m-z := sub_nonneg.mpr hz
  have pos : 0 ≤ 2*(i+j+k)*(r-m) + 4*c*u + 2*r*(2*c+u) +
      2*(i*(c+u+m-x) + j*(c+u+m-y) + k*(c+u+m-z)) +
      2*(i*j+i*k+j*k) := by positivity
  have he := expansion x y z i j k c d e f g m
  dsimp only at he
  unfold r u at pos
  linarith only [he, pos, h0, h1, h2, h3]

theorem closeScale {L : ℝ} (h : L^2 ≤ 3*L/2+9) : L < 4 := by
  by_contra! hl
  nlinarith [mul_nonneg (sub_nonneg.mpr hl) (show 0 ≤ L-3/2 by linarith)]

/-- The seven-cell vertex of the nonnegative test polytope. -/
theorem reverseVertex {a o u v c m : ℝ}
    (ha : a ≤ u) (ho : o ≤ v)
    (h : 2*a - (u+v+c) - 2*c ≤ 4*m) :
    (4*a+2*o)/3 - (u+v+c) ≤ 4*m/3 := by
  linarith

/-- One common profile dominates scaled word overlap after separation. -/
theorem distance {X : Type*} (I : Finset X) (p q u : X → ℝ) {eps δ : ℝ}
    (he : 0 ≤ eps) (hd : 0 ≤ δ)
    (hp : ∀ i ∈ I, 0 ≤ p i)
    (hu : ∀ i ∈ I, u i ≤ p i) (hq : ∀ i ∈ I, u i ≤ (1+δ)*q i)
    (mass : 1-eps ≤ ∑ i ∈ I, u i) :
    1 - (∑ i ∈ I, min (p i) (q i)) ≤ eps+δ := by
  have low : ∑ i ∈ I, u i ≤ (1+δ) * ∑ i ∈ I, min (p i) (q i) := by
    rw [mul_sum]
    apply sum_le_sum
    intro i hi
    rcases le_total (p i) (q i) with h | h
    · rw [min_eq_left h]
      linarith [hu i hi, mul_nonneg hd (hp i hi)]
    · rw [min_eq_right h]
      exact hq i hi
  apply le_of_mul_le_mul_left _ (show 0 < 1+δ by linarith)
  nlinarith [mass.trans low, mul_nonneg hd he]

end
end PlaneGap
#print axioms PlaneGap.splitRows
#print axioms PlaneGap.afterTrim
#print axioms PlaneGap.pairedCharge
#print axioms PlaneGap.expansion
#print axioms PlaneGap.closeSquare
#print axioms PlaneGap.closeScale
#print axioms PlaneGap.reverseVertex
#print axioms PlaneGap.distance
