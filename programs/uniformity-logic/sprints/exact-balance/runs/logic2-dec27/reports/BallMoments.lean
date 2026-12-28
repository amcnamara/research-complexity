import Mathlib.Tactic.Linarith
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma

namespace BallMoments

/- The variables are linear evaluations of formal expressions, with
   b2 = L(B^2), db = L(D B) and d2 = L(D^2). No global law is used. -/
theorem vanish (n b b2 d db d2 diag pairs : ℚ)
    (total : d + 2 * b = n + 1)
    (withVote : db + 2 * b2 = (n + 1) * b)
    (withDefect : d2 + 2 * db = (n + 1) * d)
    (expand : d2 - d = diag + pairs)
    (u : 0 ≤ diag) (v : 0 ≤ pairs)
    (test : n * (n + 1) - (4 * n + 2) * b + 4 * b2 ≤ 0) :
    diag = 0 ∧ pairs = 0 := by
  have scale := congrArg (fun x : ℚ => n * x) total
  dsimp only at scale
  have bound : diag + pairs ≤ 0 := by
    linarith only [withVote, withDefect, expand, scale, test]
  constructor <;> linarith

/- A deterministic search partitions a finite set of leaves by the
   corner answer found. Each prescribed answer can survive only on its
   own leaves. This also holds after fixing a query of interest. -/
theorem average {ι κ : Type} (answers : Finset ι) (leaves : Finset κ)
    (joint : ι → κ → ℚ) (p : ι → ℚ) (q : κ → ℚ)
    (rows : ∀ i ∈ answers, ∑ j ∈ leaves, joint i j = p i)
    (cols : ∀ j ∈ leaves, ∑ i ∈ answers, joint i j = q j) :
    (∑ i ∈ answers, p i) = ∑ j ∈ leaves, q j := by
  calc
    _ = ∑ i ∈ answers, ∑ j ∈ leaves, joint i j :=
      Finset.sum_congr rfl (fun i hi => (rows i hi).symm)
    _ = ∑ j ∈ leaves, ∑ i ∈ answers, joint i j := Finset.sum_comm
    _ = _ := Finset.sum_congr rfl cols

#print axioms vanish
#print axioms average
end BallMoments
