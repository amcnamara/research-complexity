import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

/-! Exact chord test. A large gap in slopes on a whole exposed face must
leave two different slopes on the removed face, even with arbitrary ties. -/

namespace DefectCheck

noncomputable def read (a c t : ℝ) : ℝ := (1 - t) * a + t * c

noncomputable def val (G K u v i : ℝ) : ℝ := K * (2 * G * i * v - i^2 * u)

/-- Every integral index loses to both neighboring indices at a half-grid tie,
except that either neighbor is itself optimal. -/
theorem adjacent (G K u v : ℝ) (j : ℤ) (hu : 0 < u) (hk : 0 < K)
    (ht : 2*G*v = (2*j+1)*u) :
    val G K u v (j+1) = val G K u v j ∧
    ∀ i : ℤ, val G K u v i ≤ val G K u v j := by
  constructor
  · unfold val
    linear_combination K * ht
  · intro i
    have h : 0 ≤ ((i : ℝ) - j) * ((i : ℝ) - j - 1) := by
      rcases le_or_gt i j with hij | hij
      · have le : (i : ℝ) ≤ j := by exact_mod_cast hij
        exact mul_nonneg_of_nonpos_of_nonpos (by linarith) (by linarith)
      · have ge : (j : ℝ) + 1 ≤ i := by exact_mod_cast (show j + 1 ≤ i by omega)
        exact mul_nonneg (by linarith) (by linarith)
    have e : val G K u v j - val G K u v i =
        K*u*(((i:ℝ) - j) * ((i:ℝ) - j - 1)) := by
      unfold val
      linear_combination K * ((j:ℝ) - i) * ht
    exact sub_nonneg.mp (e.symm ▸ mul_nonneg (mul_pos hk hu).le h :
      0 ≤ val G K u v j - val G K u v i)

/-- Orient the second mask for positive determinant. The difference of
the two winning slopes is controlled by the determinant, even when both
input prices have large readings. -/
theorem jump (G K a b c d t j : ℝ)
    (tie : 2*G*read b d t = (2*j+1)*read a c t) :
    read a c t * ((val G K c d (j+1) - val G K a b (j+1)) -
                    (val G K c d j - val G K a b j)) =
       2*K*G*(a*d-b*c) := by
  unfold val read at *
  linear_combination K * (c-a) * tie

/-- Endpoint slacks at a fixed point bound every chord slope on the
corresponding maximizing face, relative to that point. -/
theorem slope (D t x y : ℝ) (hD : 0 ≤ D) (ht : 1/8 ≤ t) (ht' : t ≤ 1/4)
    (hx : x ≤ D) (hy : y ≤ D) (hw : 0 ≤ read x y t) :
    -8*D ≤ y-x ∧ y-x ≤ 2*D := by
  unfold read at hw
  constructor
  · apply le_of_mul_le_mul_left _ (show 0 < t by linarith)
    nlinarith [mul_le_mul_of_nonneg_right ht hD]
  · apply le_of_mul_le_mul_left _ (show 0 < 1-t by linarith)
    nlinarith [mul_le_mul_of_nonneg_right ht' hD]

/-- Translate both polygon winners by the same point, then decompose them
on the other side of the Minkowski equality. x,y are endpoint scores in Q
relative to q. l,r are endpoint scores in the removed sum. -/
theorem transfer (D t p p' z x y l r X Y L R : ℝ)
    (hD : 0 ≤ D) (ht : 1/8 ≤ t) (ht' : t ≤ 1/4)
    (hx : x ≤ D) (hy : y ≤ D) (hw : 0 ≤ read x y t)
    (hX : X ≤ D) (hY : Y ≤ D) (hW : 0 ≤ read X Y t)
    (first : p + z = y-x + (r-l)) (second : p' + z = Y-X + (R-L))
    (gap : 10*D < p'-p) :
    0 < R-L-(r-l) ∧ p'-p-10*D ≤ R-L-(r-l) := by
  have a := (slope D t x y hD ht ht' hx hy hw).1
  have b := (slope D t X Y hD ht ht' hX hY hW).2
  constructor <;> linarith

/-- Two active forms with distinct slopes exclude any affine neighborhood.
Only domination on one side of each form is needed. -/
theorem knot (l r L R t e a b c : ℝ) (he : 0 < e)
    (left : read l r (t-e) ≤ a) (mid : read l r t = b)
    (other : read L R t = b) (right : read L R (t+e) ≤ c)
    (gap : 0 < R-L-(r-l)) : 2*b < a+c := by
  unfold read at *
  linarith [mul_pos he gap]

#print axioms adjacent
#print axioms jump
#print axioms slope
#print axioms transfer
#print axioms knot

end DefectCheck
