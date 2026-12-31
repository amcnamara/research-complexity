import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ApexFan

/- At a balanced mean let x,y be the two competitor scores less the apex
   price, and t the amplified difference of two single prices. -/
def triple (t x y : ℝ) : ℝ × ℝ × ℝ :=
  let first := max t 0
  let second := max first x
  (first, second, max second y)

def blocks (x y t : ℝ) :=
  (triple (-t) x y, triple t (2*y) x)

/-- One side always displays the two true contacts. -/
theorem covers (x y t : ℝ) :
    (triple (-t) x y = (0, max 0 x, max (max 0 x) y) ∨
     triple t (2*y) x = (0, max 0 (2*y), max (max 0 (2*y)) x)) := by
  rcases le_total t 0 with h|h
  · exact Or.inr (by simp only [triple, max_eq_right h])
  · exact Or.inl (by simp only [triple, max_eq_right (neg_nonpos.mpr h)])

/-- All prefix values on the two test squares, including ties. -/
theorem slices (u v : ℝ) (hu : u ≤ 1) (hv : v ≤ 1) :
    blocks u v 2 =
      ((0,max 0 u,max (max 0 u) v),(2,2,2)) ∧
    blocks v (u/2) (-2) =
      ((2,2,2),(0,max 0 u,max (max 0 u) v)) := by
  have ha : 2*v ≤ 2 := by linarith
  have hb : u ≤ 2 := by linarith
  have hc : v ≤ 2 := by linarith
  have hd : u/2 ≤ 2 := by linarith
  have he : (0:ℝ) ≤ 2 := by norm_num
  have hf : (-2:ℝ) ≤ 0 := by norm_num
  have hg : 2*(u/2) = u := by ring
  simp only [blocks, triple, neg_neg, max_eq_left he, max_eq_right hf,
    max_eq_left ha, max_eq_left hb, max_eq_left hc, max_eq_left hd, hg, and_self]

/-- On a centered square the equalities come from the right and
    southwest cones, and the inequality comes from midpoint convexity. -/
theorem planar (xp xn yp yn dp dn : ℝ)
    (right : dp+yn = xp) (southwest : dn = xn+yn)
    (midpoint : yp ≤ dp+xn) :
    dp+dn = xp+xn ∧ yp+yn ≤ xp+xn := by
  constructor <;> linarith

/-- Centered slice values versus the middle plane. W is the full
    transverse width at transverse price 2. -/
theorem shift (top bottom center opposite : ℝ)
    (sub₁ : top ≤ bottom + center) (sub₂ : bottom ≤ top + opposite) :
    top-center ≤ bottom ∧ bottom ≤ (top-center) + (center+opposite) := by
  constructor <;> linarith

theorem widths (x y d u v z w W : ℝ)
    (p₁ : v ≤ u) (p₂ : w ≤ z)
    (xp : u ≤ x) (xm : x ≤ w + 2*W)
    (yp : y ≤ v + 2*W) (ym : z ≤ y/2)
    (diag : d ≤ u + 2*W) :
    d ≤ 8*W := by
  linarith

/-- At a marked row x=y=0. The two signs occur with the same
    probability and scale h(0,0,2) and h(0,0,-2) respectively. -/
theorem loss (A c p plus minus J d : ℝ)
    (amplify : 0 ≤ A*c) (mass : 1/4 ≤ p) (positive : 0 ≤ d)
    (bound : d ≤ 8*(plus+minus))
    (mean : p*(A*c/2)*plus + p*(A*c/2)*minus ≤ J) :
    A*c*d/64 ≤ J := by
  calc
    A*c*d/64 ≤ p*(A*c/2)*(d/8) := by
      have h := mul_le_mul_of_nonneg_right mass (mul_nonneg amplify positive)
      linarith
    _ ≤ p*(A*c/2)*(plus+minus) := by
      apply mul_le_mul_of_nonneg_left (by linarith) (mul_nonneg (by linarith) (by linarith))
    _ ≤ J := by linarith


/-- Every pair on which all six prefixes add must also be a pair
    on which this support adds. -/
def Compatible (H : ℝ → ℝ → ℝ → ℝ) :=
  ∀ a b t x y s,
    blocks (a+x) (b+y) (t+s) = blocks a b t + blocks x y s →
    H (a+x) (b+y) (t+s) = H a b t + H x y s

def Sublinear (H : ℝ → ℝ → ℝ → ℝ) :=
  ∀ a b t x y s, H (a+x) (b+y) (t+s) ≤ H a b t + H x y s

def breadth (H : ℝ → ℝ → ℝ → ℝ) (t x y : ℝ) :=
  H x y t + H (-x) (-y) t - 2*H 0 0 t

variable {H : ℝ → ℝ → ℝ → ℝ}

theorem adjust (sub : Sublinear H) (t x y : ℝ) (origin : H 0 0 0 = 0) :
    breadth H t x y ≤ breadth H 0 x y ∧
    breadth H 0 x y ≤ breadth H t x y + 2*(H 0 0 t + H 0 0 (-t)) := by
  have half (a b : ℝ) := shift (H a b t) (H a b 0) (H 0 0 t) (H 0 0 (-t))
    (by simpa using sub a b 0 0 0 t) (by simpa using sub a b t 0 0 (-t))
  unfold breadth
  constructor <;> linarith [half x y, half (-x) (-y)]

theorem first_slice (adm : Compatible H) (sub : Sublinear H) :
    breadth H 2 1 1 = breadth H 2 1 0 ∧
    breadth H 2 0 1 ≤ breadth H 2 1 0 := by
  have a := adm 1 1 2 0 (-1) 2 (by norm_num [blocks, triple, max_def])
  have b := adm 1 0 2 0 0 2 (by norm_num [blocks, triple, max_def])
  have c := adm (-1) (-1) 2 0 0 2 (by norm_num [blocks, triple, max_def])
  have d := adm (-1) 0 2 0 (-1) 2 (by norm_num [blocks, triple, max_def])
  have e := adm 0 1 2 0 0 2 (by norm_num [blocks, triple, max_def])
  have f := sub 1 1 2 (-1) 0 2
  norm_num at a b c d e f
  unfold breadth
  norm_num
  constructor <;> linarith

theorem second_slice (adm : Compatible H) (sub : Sublinear H) :
    breadth H (-2) 1 0 ≤ breadth H (-2) 0 (1/2) := by
  have a := adm 1 (1/2) (-2) (-1) 0 (-2) (by norm_num [blocks, triple, max_def])
  have b := adm 0 (1/2) (-2) 0 0 (-2) (by norm_num [blocks, triple, max_def])
  have c := adm 1 0 (-2) 0 0 (-2) (by norm_num [blocks, triple, max_def])
  have d := sub 1 (1/2) (-2) 0 (-(1/2)) (-2)
  norm_num at a b c d
  unfold breadth
  norm_num
  linarith

/-- Full three-dimensional certificate. Origin and doubling also
    follow from compatibility with the prefixes. -/
theorem ratio (adm : Compatible H) (sub : Sublinear H) :
    H 1 1 0 + H (-1) (-1) 0 ≤ 8*(H 0 0 2 + H 0 0 (-2)) := by
  have origin : H 0 0 0 = 0 := by
    have a := adm 0 0 0 0 0 0 (by norm_num [blocks, triple, max_def])
    norm_num at a
    linarith
  have half : breadth H 0 0 (1/2) = breadth H 0 0 1 / 2 := by
    have a := adm 0 (1/2) 0 0 (1/2) 0 (by norm_num [blocks, triple, max_def]; apply Prod.ext <;> norm_num)
    have b := adm 0 (-(1/2)) 0 0 (-(1/2)) 0 (by norm_num [blocks, triple, max_def])
    norm_num at a b
    unfold breadth
    norm_num
    linarith
  obtain ⟨diag, plane⟩ := first_slice adm sub
  have xm := (adjust sub (-2) 1 0 origin).2
  rw [neg_neg, add_comm (H 0 0 (-2))] at xm
  have bound := widths (breadth H 0 1 0) (breadth H 0 0 1) (breadth H 0 1 1)
    (breadth H 2 1 0) (breadth H 2 0 1) (breadth H (-2) 0 (1/2))
    (breadth H (-2) 1 0) (H 0 0 2 + H 0 0 (-2))
    plane (second_slice adm sub)
    (adjust sub 2 1 0 origin).1 xm (adjust sub 2 0 1 origin).2
    (by rw [← half]; exact (adjust sub (-2) 0 (1/2) origin).1)
    (by rw [← diag]; exact (adjust sub 2 1 1 origin).2)
  simpa [breadth, origin] using bound

#print axioms adjust
#print axioms first_slice
#print axioms second_slice
#print axioms ratio
#print axioms covers
#print axioms slices
#print axioms planar
#print axioms shift
#print axioms widths
#print axioms loss
end ApexFan
