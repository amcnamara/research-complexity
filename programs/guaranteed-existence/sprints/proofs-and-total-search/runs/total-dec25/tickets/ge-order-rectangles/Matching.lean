import Mathlib.Algebra.BigOperators.Group.Finset.Powerset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring

open Finset

namespace AlternatingRectangle

variable {α β : Type*} [DecidableEq α]

/-- In (17) only the contribution with exact support N survives. -/
theorem alternatingSupport (N : Finset α) (v : Finset α → ℝ) :
    (∑ B ∈ N.powerset, (-1 : ℝ)^B.card * ∑ J ∈ B.powerset, v J) =
      (-1 : ℝ)^N.card * v N := by
  induction N using Finset.induction_on generalizing v with
  | empty => simp
  | @insert a s ha ih =>
    rw [sum_powerset_insert ha, ← sum_add_distrib]
    calc
      _ = -∑ B ∈ s.powerset, (-1 : ℝ)^B.card *
          ∑ J ∈ B.powerset, v (insert a J) := by
            rw [← sum_neg_distrib]
            refine sum_congr rfl ?_
            intro B hB
            have hb : a ∉ B := fun h => ha (mem_powerset.mp hB h)
            rw [sum_powerset_insert hb, card_insert_of_not_mem hb, pow_succ]
            ring
      _ = _ := by
            rw [ih (fun J => v (insert a J)), card_insert_of_not_mem ha, pow_succ]
            ring

/-- A cell of each sign or the empty cell for each pair (support, cone).
The supply of these signs by a triangulation is a geometric hypothesis. -/
theorem mixedCoefficient (N : Finset α) (parts : Finset β)
    (H : Finset α → ℝ) (cell : Finset α → β → ℝ)
    (counts : ∀ B ⊆ N, H B = ∑ J ∈ B.powerset, ∑ F ∈ parts, cell J F)
    (unit : ∀ F ∈ parts, |cell N F| ≤ 1) :
    |∑ B ∈ N.powerset, (-1 : ℝ)^B.card * H B| ≤ (parts.card : ℝ) := by
  have eq : (∑ B ∈ N.powerset, (-1 : ℝ)^B.card * H B) =
      (-1 : ℝ)^N.card * ∑ F ∈ parts, cell N F := by
    rw [← alternatingSupport N (fun J => ∑ F ∈ parts, cell J F)]
    exact sum_congr rfl fun B hB => by rw [counts B (mem_powerset.mp hB)]
  rw [eq, abs_mul, abs_pow, abs_neg, abs_one, one_pow, one_mul]
  apply (abs_sum_le_sum_abs _ _).trans
  simpa using (sum_le_sum unit)

/-- H00, H10, H01 and H11 mark feasibility with neither, the first,
the second or both optional edges. The swap and cut premises are separate. -/
theorem diagonal (a b c d : Prop) [Decidable a] [Decidable b]
    [Decidable c] [Decidable d]
    (mono₁ : a → b) (mono₂ : a → c)
    (mono₃ : b → d) (mono₄ : c → d)
    (swap : d → b ∨ c) (cut : b → c → a) :
    (if a then (1:ℝ) else 0) - (if b then 1 else 0) -
      (if c then 1 else 0) + (if d then 1 else 0) = 0 := by
  by_cases hb : b
  · by_cases hc : c
    · simp [hb, hc, cut hb hc, mono₃ hb]
    · simp [hb, hc, mt mono₂ hc, mono₃ hb]
  · by_cases hc : c
    · simp [hb, hc, mt mono₁ hb, mono₄ hc]
    · have hd : ¬d := fun h => (swap h).elim hb hc
      simp [hb, hc, mt mono₁ hb, hd]

#print axioms alternatingSupport
#print axioms mixedCoefficient
#print axioms diagonal
end AlternatingRectangle
