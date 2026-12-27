import Mathlib.Analysis.Convex.SpecificFunctions.Basic
import Mathlib.Algebra.Order.BigOperators.Expect
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

open Finset
open scoped BigOperators

noncomputable section
namespace SampledCover

def hit (v w : Bool) : ℝ := if v = w then 1 else 0

theorem three (p : ℝ) (lo : 2 / 3 ≤ p) (hi : p ≤ 1) :
    20 / 27 ≤ 3 * p ^ 2 - 2 * p ^ 3 := by
  have h : 0 ≤ 2 * p * (1 - p) + (10 - 3 * p) / 9 := by
    have h₁ : 0 ≤ 2 * p := by linarith
    linarith only [hi, mul_nonneg h₁ (sub_nonneg.mpr hi)]
  linarith only [mul_nonneg (sub_nonneg.mpr lo) h]

variable {X Y Z H K C W R S : Type}

/-- The second message contains the header and a vector of reports. -/
def report (rep : R → H → K → X) (β : S → X → Y → W) (r : R) (s : S)
    (h : H) (y : Y) : H × (K → W) := (h, fun j => β s (rep r h j) y)

def read (pick : R → H → Z → K) (d : S → W → Z → Bool) (r : R) (s : S)
    (w : H × (K → W)) (z : Z) : Bool := d s (w.2 (pick r w.1 z)) z

/-- Averaging for independent uniform tapes. Only the sampled cover and
the header and query determine whose amplified report will be read. -/
theorem compose [Fintype R] [Fintype S] [Nonempty S]
    (P : X → Z → Prop) (Q : Y → Z → Prop) (f : X → Y → Z → Bool)
    (α : X → C) (d₁ : C → Y → Z → Bool)
    (exactFirst : ∀ x y z, P x z → Q y z → d₁ (α x) y z = f x y z)
    (β : S → X → Y → W) (d : S → W → Z → Bool)
    (amplified : ∀ x y z, P x z → Q y z →
      20 / 27 ≤ 𝔼 s, hit (d s (β s x y) z) (f x y z))
    (A : R → X → H) (rep : R → H → K → X) (pick : R → H → Z → K)
    (covered : R → X → Z → Bool)
    (mass : ∀ x z, P x z → (9 : ℝ) / 10 ≤ 𝔼 r, if covered r x z then (1 : ℝ) else 0)
    (valid : ∀ r x z, covered r x z = true →
      let x' := rep r (A r x) (pick r (A r x) z)
      P x' z ∧ α x' = α x)
    (x : X) (y : Y) (z : Z) (hx : P x z) (hy : Q y z) :
    2 / 3 ≤ 𝔼 r, 𝔼 s,
      hit (read pick d r s (report rep β r s (A r x) y) z) (f x y z) := by
  calc
    (2 : ℝ) / 3 = 20 / 27 * (9 / 10) := by norm_num
    _ ≤ 20 / 27 * (𝔼 r, if covered r x z then (1 : ℝ) else 0) :=
      mul_le_mul_of_nonneg_left (mass x z hx) (by norm_num)
    _ ≤ _ := by
      rw [Finset.mul_expect]
      refine expect_le_expect fun r _ => ?_
      by_cases hc : covered r x z = true
      · simp only [hc, if_true, mul_one]
        let x' := rep r (A r x) (pick r (A r x) z)
        obtain ⟨hp, he⟩ := valid r x z hc
        have eq : f x' y z = f x y z := by
          rw [← exactFirst x' y z hp hy, he, exactFirst x y z hx hy]
        rw [← eq]
        exact amplified x' y z hp hy
      · rw [if_neg hc, mul_zero]
        apply expect_nonneg
        intro s _
        unfold hit
        split <;> norm_num

#print axioms three
#print axioms compose
end SampledCover
