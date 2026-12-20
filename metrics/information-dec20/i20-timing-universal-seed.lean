import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace UniversalSeed

/-- Real common randomness is the difference of two truncated binning
rates, even if the conditional entropy of a symbol is below the slack. -/
theorem rates (g h b δ : ℝ) (hg : 0 ≤ g) (hgh : g ≤ h)
    (hhb : h ≤ b) (hd : 0 < δ) :
    let k := max (h-δ) 0
    let j := max (g-δ) 0
    0 ≤ k-j ∧ k-j ≤ h-g ∧ 0 ≤ b-k+δ ∧ b-k+δ ≤ b-h+2*δ ∧
      k+(b-k+δ)=b+δ := by
  dsimp
  have h1 : max (h-δ) 0 ≤ h := max_le (by linarith) (by linarith)
  have h2 : max (g-δ) 0 ≤ max (h-δ) 0 :=
    max_le_max (by linarith) le_rfl
  have h3 : max (h-δ) 0 ≤ h-g+max (g-δ) 0 := by
    apply max_le
    · linarith [le_max_left (g-δ) (0:ℝ)]
    · linarith [le_max_right (g-δ) (0:ℝ)]
  have h4 := le_max_left (h-δ) (0:ℝ)
  constructor
  · linarith
  constructor
  · linarith
  constructor
  · linarith
  constructor
  · linarith
  · ring

/-- Trimmed mass in one conditional extractor. -/
theorem squareMass {I : Type} [Fintype I] (p : I → ℝ) (t : ℝ)
    (hp : ∀ i, 0 ≤ p i) (small : ∀ i, p i ≤ t) (ht : 0 ≤ t)
    (total : ∑ i, p i ≤ 1) :
    ∑ i, p i ^ 2 ≤ t := by
  calc
    _ ≤ ∑ i, t * p i := Finset.sum_le_sum fun i _ => by
      simpa only [sq] using mul_le_mul_of_nonneg_right (small i) (hp i)
    _ = t * ∑ i, p i := (Finset.mul_sum _ _ _).symm
    _ ≤ t := by simpa using mul_le_mul_of_nonneg_left total ht

/-- A retained forbidden output and positive membership each
contribute a threshold factor under the conditional product law. -/
theorem forbidden (t q b w : ℝ) (ht : 0 ≤ t) (hq : t ≤ q)
    (hb : t ≤ b) (hw : 0 ≤ w) :
    t^2*w ≤ q*b*w := by
  apply mul_le_mul_of_nonneg_right _ hw
  rw [sq]
  exact mul_le_mul hq hb ht (ht.trans hq)

/-- Rescaling a supported approximation makes the correction
lottery valid, using a lower bound on positive target entries. -/
theorem residual (p p' m θ : ℝ) (h1 : θ ≤ 1) (h0 : 0 ≤ θ)
    (hp : 0 ≤ p) (hm : m ≤ p) (err : p' ≤ p + θ*m) :
    (1-θ)*p' ≤ p := by
  have aux : p' ≤ p + θ*p := by nlinarith
  calc
    _ ≤ (1-θ)*(p+θ*p) := mul_le_mul_of_nonneg_left aux (by linarith)
    _ ≤ p := by
      nlinarith [mul_nonneg (sq_nonneg θ) hp]
#print axioms rates
#print axioms squareMass
#print axioms forbidden
#print axioms residual
end UniversalSeed
