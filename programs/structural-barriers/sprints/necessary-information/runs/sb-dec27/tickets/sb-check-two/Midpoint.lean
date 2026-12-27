import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fin.Tuple.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring


/-!
Under a stationary alternating resampling walk of even length, the
start and end are identically and independently distributed given
the midpoint. q is the midpoint law, K is this common conditional law.
No normalization is needed on K for the implication below.
-/
namespace Midpoint

variable {S M : Type*} [Fintype S] [Fintype M]

def mass (q : M → ℝ) (K : M → S → ℝ) (i : S) : ℝ :=
  ∑ m, q m * K m i

def joint (q : M → ℝ) (K : M → S → ℝ) (i j : S) : ℝ :=
  ∑ m, q m * K m i * K m j

theorem marginal (q : M → ℝ) (K : M → S → ℝ) (b : S → ℝ) :
    ∑ i, mass q K i * b i = ∑ m, q m * (∑ i, K m i * b i) := by
  simp only [mass, Finset.sum_mul, Finset.mul_sum, mul_assoc]
  rw [Finset.sum_comm]

theorem together (q : M → ℝ) (K : M → S → ℝ) (b a : S → ℝ) :
    ∑ i, b i * (∑ j, joint q K i j * a j) =
    ∑ m, q m * ((∑ i, K m i * b i) * (∑ j, K m j * a j)) := by
  calc
    _ = ∑ i, ∑ m, q m * ((K m i * b i) * (∑ j, K m j * a j)) := by
      apply Finset.sum_congr rfl
      intro i _
      simp only [joint, Finset.sum_mul, Finset.mul_sum]
      rw [Finset.sum_comm]
      apply Finset.sum_congr rfl
      intro m _
      apply Finset.sum_congr rfl
      intro j _
      ring
    _ = _ := by
      rw [Finset.sum_comm]
      simp only [Finset.sum_mul, Finset.mul_sum]
      apply Finset.sum_congr rfl
      intro m _
      rw [Finset.sum_comm]

/-- A low-return subevent b of a has mass at most the threshold η,
    even for nonnegative weights in place of event indicators. -/
theorem lowReturn (q : M → ℝ) (K : M → S → ℝ) (b a : S → ℝ) (η : ℝ)
    (hq : ∀ m, 0 ≤ q m) (h1 : ∑ m, q m = 1)
    (hK : ∀ m i, 0 ≤ K m i) (hb : ∀ i, 0 ≤ b i) (hle : ∀ i, b i ≤ a i)
    (he : 0 ≤ η)
    (bad : ∀ i, 0 < b i → ∑ j, joint q K i j * a j ≤ η * mass q K i) :
    ∑ i, mass q K i * b i ≤ η := by
  let t := ∑ i, mass q K i * b i
  have upper : ∑ i, b i * (∑ j, joint q K i j * a j) ≤ η * t := by
    unfold t
    rw [Finset.mul_sum]
    apply Finset.sum_le_sum
    intro i _
    rcases (hb i).eq_or_lt with z|p
    · rw [← z]; simp
    · linarith only [mul_le_mul_of_nonneg_left (bad i p) (hb i)]
  have lower : t^2 ≤ ∑ i, b i * (∑ j, joint q K i j * a j) := by
    rw [together]
    calc
      t^2 = (2*t)*(∑ i, mass q K i * b i) - t^2*(∑ m, q m) := by
        rw [h1]
        change t^2 = 2*t*t - t^2*1
        ring
      _ ≤ _ := by
        rw [marginal, Finset.mul_sum, Finset.mul_sum _ _ (t^2), ← Finset.sum_sub_distrib]
        apply Finset.sum_le_sum
        intro m _
        have hn : 0 ≤ ∑ i, K m i * b i :=
          Finset.sum_nonneg (fun i _ => mul_nonneg (hK m i) (hb i))
        have hcmp : (∑ i, K m i * b i) ≤ ∑ i, K m i * a i :=
          Finset.sum_le_sum (fun i _ => mul_le_mul_of_nonneg_left (hle i) (hK m i))
        have mid : 2*t*(∑ i, K m i * b i) - t^2 ≤
            (∑ i, K m i * b i) * (∑ i, K m i * a i) := by
          nlinarith only [sq_nonneg (t - ∑ i, K m i * b i),
            mul_le_mul_of_nonneg_left hcmp hn]
        linarith only [mul_le_mul_of_nonneg_left mid (hq m)]
  change t ≤ η
  apply le_of_not_gt
  intro hgt
  have z := mul_pos (sub_pos.mpr hgt) (he.trans_lt hgt)
  linarith only [lower.trans upper, z]

#print axioms marginal
#print axioms together
#print axioms lowReturn
end Midpoint
