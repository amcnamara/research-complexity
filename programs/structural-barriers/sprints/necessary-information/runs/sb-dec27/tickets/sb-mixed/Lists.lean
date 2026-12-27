import Choice

/-! At a fixed tape, the only dependence on the supplier at the observer
comes through the first message. W is the alphabet of its report. -/

noncomputable section
open Finset Real TableChoice
open scoped BigOperators
namespace MarkedSets

variable {I M W : Type} [DecidableEq I] [Fintype I] [Fintype W] [Nonempty W]

def guesses (B : M → Finset I → (I → Bool) → W) (D : W → I → Bool)
    (m : M) (G : Finset I) : Finset I :=
  G.filter fun i => 1 / 6 ≤ score (B m G) D i

theorem capacity (B : M → Finset I → (I → Bool) → W) (D : W → I → Bool)
    (m : M) (G : Finset I) :
    ((guesses B D m G).card : ℝ) ≤ 72 * log (Fintype.card W) := by
  have h : ∑ _i ∈ guesses B D m G, (1 : ℝ) / 36 ≤ 2 * log (Fintype.card W) := by
    refine le_trans ?_ (energy (B m G) D)
    calc
      _ ≤ ∑ i ∈ guesses B D m G, score (B m G) D i ^ 2 := by
        refine sum_le_sum fun i hi => ?_
        have low : 1 / 6 ≤ score (B m G) D i := (mem_filter.mp hi).2
        nlinarith only [low, sq_nonneg (score (B m G) D i - 1 / 6)]
      _ ≤ _ := sum_le_sum_of_subset_of_nonneg (subset_univ _) fun _ _ _ => sq_nonneg _
  rw [sum_const, nsmul_eq_mul] at h
  linarith only [h]

omit [Fintype W] [Nonempty W] in
/-- Ω indexes the experiment before drawing the independent table. -/
theorem listSuccess {Ω : Type} [Fintype Ω] [Nonempty Ω]
    (B : M → Finset I → (I → Bool) → W) (D : W → I → Bool)
    (m : Ω → M) (G : Ω → Finset I) (i : Ω → I) (inSet : ∀ o, i o ∈ G o)
    (good : (1 : ℝ)/3 ≤
      𝔼 o, 𝔼 v, agree (v (i o)) (D (B (m o) (G o) v) (i o))) :
    (1 : ℝ)/5 ≤ 𝔼 o, if i o ∈ guesses B D (m o) (G o) then (1 : ℝ) else 0 := by
  let event (o : Ω) : ℝ := if i o ∈ guesses B D (m o) (G o) then 1 else 0
  have bound : (1 : ℝ)/3 ≤ 𝔼 o, (1 / 6 + 5 / 6 * event o) := by
    refine good.trans (expect_le_expect fun o _ => ?_)
    change score _ _ _ ≤ _
    by_cases yes : i o ∈ guesses B D (m o) (G o)
    · have top : score (B (m o) (G o)) D (i o) ≤ 1 := by
        apply expect_le univ_nonempty
        intro v _
        unfold agree
        split <;> norm_num
      simpa [event, yes] using top.trans
        (by norm_num : (1 : ℝ) ≤ 1 / 6 + 5 / 6 * 1)
    · have low : score (B (m o) (G o)) D (i o) < 1 / 6 :=
        lt_of_not_ge fun h => yes (mem_filter.mpr ⟨inSet o, h⟩)
      simpa [event, yes] using low.le
  rw [expect_add_distrib, Fintype.expect_const, ← Finset.mul_expect] at bound
  change (1 : ℝ)/5 ≤ 𝔼 o, event o
  linarith only [bound]

#print axioms capacity
#print axioms listSuccess
end MarkedSets
