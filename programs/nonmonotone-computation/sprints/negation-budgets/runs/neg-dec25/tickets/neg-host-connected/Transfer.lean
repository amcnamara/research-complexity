import CslibFrontier.Computability.Circuit.Boolean.PackedNegations
import CslibFrontier.Computability.Circuit.Boolean.Substitution

/-! From any interval through a given weight to the old band, preserving the
distribution and count of NOTs. The source layout and the embedding supply the
parameters and the substitution hypothesis by hand. -/

namespace Cslib.Circuits.Boolean.ConnectedHost

open Signed Convexity Cslib.BitString

/-- r is the number of pairs in the old family, R the core pair count,
E the core edge count, u the K₃,₃ count and d the remaining single edges. -/
theorem fit_source (a n r R E u d : ℕ) (ha : 9 ≤ a)
    (hn : n = (9 * a - 48) / 13) (hR : R = 4 * n / 24)
    (hl : R ≤ E) (hu : E ≤ 3 * R)
    (hw : 4 * n = E + 9 * u + d) (hd : d < 9) (hr : r = R + 3 * u + d) :
    0 < n ∧ r ≤ a ∧ 4 * n ≤ 3 * r := by
  omega

/-- The geometric hypotheses hold for t ≥ 450, a = t² and m < 17(t+1)². -/
theorem width (a n m t D : ℕ) (ht : 450 ≤ t) (ha : 450 * t ≤ a)
    (hm : m < 17 * (a + 2 * t + 1)) (hn : n = (9 * a - 48) / 13)
    (hD : D ≤ 3 * m + 1) : D ≤ 74 * min D n ∧ 3 * m + 1 ≤ 74 * n := by
  omega

variable {ι : Type*} [Fintype ι] {N s q : ℕ}

/-- The coins and their probabilities are fixed outside this predicate. -/
def OnBand (p : StdSimplex ℝ ι) (F : BooleanFunction N) (lo D s q : ℕ) : Prop :=
  ∃ C : ι → Circuit signature N 1,
    (∀ i, (C i).size ≤ s) ∧
    (∀ i, (C i).program.cost notCost ≤ q) ∧
    ∀ x, lo ≤ weight x → weight x < lo + D →
      (2 : ℝ) / 3 ≤ ∑ j, p.weights j *
        ((decide ((C j).eval interpretation x 0 = F x)).toNat : ℝ)

theorem restrict_band {lo D w n : ℕ} {F : BooleanFunction N} {f : BooleanFunction (4 * n)}
    (hn : 0 < n) (hl : lo ≤ w) (hr : w < lo + D)
    (embed : ∀ b : ℕ, b ≤ 4 * n → ∃ ρ : Fin N → Fin (4 * n) ⊕ Bool,
      (∀ x, F (substitute ρ x) = f x) ∧
      (∀ x, weight (substitute ρ x) + b = w + weight x))
    (p : StdSimplex ℝ ι) (good : OnBand p F lo D s q) :
    OnBand p f (2 * n) (min D n) (s + 2) q := by
  let j := min (w - lo) (min D n - 1)
  obtain ⟨ρ, hF, hw⟩ := embed (2 * n + j) (by dsimp [j]; omega)
  obtain ⟨C, size, neg, prob⟩ := good
  refine ⟨fun i => (C i).comp (substituteCircuit ρ), fun i => ?_, fun i => ?_, fun x h1 h2 => ?_⟩
  · simpa only [Circuit.size_comp, size_substituteCircuit, add_comm] using
      Nat.add_le_add_right (size i) 2
  · simpa only [Circuit.cost_program_comp, cost_program_substituteCircuit, notCost_const,
      zero_add, add_zero] using neg i
  · have hx := hw x
    dsimp [j] at hx
    have hin : lo ≤ weight (substitute ρ x) ∧ weight (substitute ρ x) < lo + D := by
      omega
    simpa only [Circuit.eval_comp, eval_substituteCircuit, hF] using
      prob (substitute ρ x) hin.1 hin.2

#print axioms fit_source
#print axioms width
#print axioms restrict_band

end Cslib.Circuits.Boolean.ConnectedHost
