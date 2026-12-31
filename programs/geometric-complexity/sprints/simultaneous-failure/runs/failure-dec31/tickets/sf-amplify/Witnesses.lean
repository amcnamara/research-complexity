import Mathlib.Data.Fintype.Powerset
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Finset.Max
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.Field.Basic
import Mathlib.Tactic.Linarith

/-!
A common test of compatible lift points. The step permitted by target
membership enters as a strictly positive radius, with no uniform lower bound.
-/
namespace HiddenWitnesses
open Finset

/-- Eight-corner cancellation once any of the three indices is absent from
    each coordinate. The summands are arbitrary, including additive constants. -/
theorem corners (ab ac bc a0 b0 c0 a1 b1 c1 z1 z2 z3 : ℝ) :
    ab + ac + bc =
      (ab + a0 + b0) + (a1 + ac + c0) + (b1 + c1 + bc) -
      (a1 + a0 + z3) - (b1 + z2 + b0) - (z1 + c1 + c0) + (z1 + z2 + z3) := by
  linarith

variable {I : Type} [Fintype I]

/-- Choose a step compatible with every physical row and the target radius. -/
theorem commonStep (u v : I → ℝ) (hu : ∀ i, 0 ≤ u i)
    (support : ∀ i, u i = 0 → v i = 0) {ρ : ℝ} (hρ : 0 < ρ) :
    ∃ r : ℝ, 0 < r ∧ r ≤ ρ ∧ ∀ i, 0 ≤ u i + r * (u i - v i) := by
  classical
  let J := univ.filter fun i => u i < v i
  by_cases h : J.Nonempty
  · obtain ⟨i, hi, low⟩ := J.exists_min_image (fun j => u j / (v j - u j)) h
    have hvi : u i < v i := (mem_filter.mp hi).2
    have hui : 0 < u i := (hu i).lt_of_ne (by
      intro he
      have hv := support i he.symm
      linarith)
    let r := min ρ (u i / (v i - u i))
    have hr : 0 < r := lt_min hρ (div_pos hui (sub_pos.mpr hvi))
    refine ⟨r, hr, min_le_left _ _, fun j => ?_⟩
    by_cases hj : u j < v j
    · have hb : r ≤ u j / (v j - u j) :=
        (min_le_right _ _).trans (low j (mem_filter.mpr ⟨mem_univ j, hj⟩))
      have hs := (le_div_iff₀ (sub_pos.mpr hj)).mp hb
      linarith
    · exact add_nonneg (hu j) (mul_nonneg hr.le (sub_nonneg.mpr (le_of_not_gt hj)))
  · refine ⟨ρ, hρ, le_rfl, fun j => ?_⟩
    have hj : v j ≤ u j :=
      le_of_not_gt fun e => h ⟨j, mem_filter.mpr ⟨mem_univ j, e⟩⟩
    exact add_nonneg (hu j) (mul_nonneg hρ.le (sub_nonneg.mpr hj))

/-- An affine loss, zero at the center, must vanish at the second point.
    The last hypothesis is validity on the indicated segment of extrapolation. -/
theorem forcedZero (u v : I → ℝ) (hu : ∀ i, 0 ≤ u i)
    (support : ∀ i, u i = 0 → v i = 0)
    {ρ f : ℝ} (hρ : 0 < ρ) (hf : 0 ≤ f)
    (valid : ∀ r : ℝ, 0 < r → r ≤ ρ →
      (∀ i, 0 ≤ u i + r * (u i - v i)) → 0 ≤ 0 + r * (0 - f)) : f = 0 := by
  obtain ⟨r, hr, h, feasible⟩ := commonStep u v hu support hρ
  have hz := valid r hr h feasible
  by_contra hne
  have hp := mul_pos hr (lt_of_le_of_ne hf (Ne.symm hne))
  linarith

/-- Overlap of the constraints does not change the count. The witness
    type may be infinite. Each profile is identified by its full zero set. -/
theorem count {T W L : Type} [Fintype T] [Fintype L]
    (used : T → Set I) (spanLabel : T → L) (zero : T → W → Prop)
    (separate : ∀ i j, (∀ w, zero i w ↔ zero j w) → i = j)
    (recover : ∀ i j, used i = used j → spanLabel i = spanLabel j →
      ∀ w, zero i w ↔ zero j w) :
    Fintype.card T ≤ 2 ^ Fintype.card I * Fintype.card L := by
  classical
  let code (i : T) := (used i, spanLabel i)
  have inj : Function.Injective code := by
    intro i j h
    exact separate i j (recover i j (congrArg Prod.fst h) (congrArg Prod.snd h))
  simpa using Fintype.card_le_of_injective code inj

/-- On a compatible product, one zero fixes a common second witness.
    X and Q may already be restricted to the two exposed sets. -/
theorem targetTrace {X Q : Type} (g : X → ℝ) (s : Q → ℝ)
    (nonneg : ∀ x q, 0 ≤ g x + s q)
    {x₀ : X} {q₀ : Q} (hit : g x₀ + s q₀ = 0) (x : X) :
    (∃ q, g x + s q = 0) ↔ g x = g x₀ := by
  constructor
  · rintro ⟨q, hx⟩
    linarith [nonneg x q₀, nonneg x₀ q]
  · intro he
    exact ⟨q₀, by rw [he, hit]⟩

#print axioms corners
#print axioms commonStep
#print axioms forcedZero
#print axioms count
#print axioms targetTrace
end HiddenWitnesses
