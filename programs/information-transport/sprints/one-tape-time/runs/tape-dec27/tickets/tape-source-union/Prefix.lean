import Mixtures

/-! The conditional rank criterion in unnormalized expectation form.
The list records a prefix of hits, including repeats. -/
noncomputable section
namespace AffineUnion
open Finset SpanSource

variable {X I : Type} [Fintype I]

def countHits (A : I → X → ℝ) (x : X) := ∑ i, A i x

def simultaneous (A : I → X → ℝ) (l : List I) (x : X) :=
  (l.map (fun i => A i x)).prod

def weightedMoment (G : Finset X) (A : I → X → ℝ) (l : List I) (j : ℕ) :=
  mean G fun x => simultaneous A l x * (countHits A x)^j

lemma extend (G : Finset X) (A : I → X → ℝ) (l : List I) (j : ℕ) :
    weightedMoment G A l (j+1) = ∑ i, weightedMoment G A (i :: l) j := by
  simp only [weightedMoment,mean,simultaneous,List.map_cons,List.prod_cons,
    ← sum_div,pow_succ]
  rw [sum_comm (s := univ) (t := G)]
  apply congrArg (fun z : ℝ => z / G.card)
  apply sum_congr rfl
  intro x _
  rw [← sum_mul,← sum_mul]
  unfold countHits
  ring

theorem moment_bound {G : Finset X} (hg : G.Nonempty) (A : I → X → ℝ)
    {L : ℝ} (hl : 0 ≤ L) (k : ℕ)
    (step : ∀ l : List I, l.length < k →
      ∑ i, mean G (simultaneous A (i :: l)) ≤ L * mean G (simultaneous A l)) :
    mean G (fun x => (countHits A x)^k) ≤ L^k := by
  have aux (j : ℕ) (l : List I) (fit : l.length + j ≤ k) :
      weightedMoment G A l j ≤ L^j * mean G (simultaneous A l) := by
    induction j generalizing l with
    | zero => simp only [weightedMoment,pow_zero,mul_one,one_mul,le_refl]
    | succ j ih =>
      rw [extend,pow_succ,mul_assoc]
      have h (i : I) := ih (i :: l) (by simp only [List.length_cons]; omega)
      apply (sum_le_sum (s := univ) (fun i _ => h i)).trans
      rw [← mul_sum]
      exact mul_le_mul_of_nonneg_left (step l (by omega)) (pow_nonneg hl _)
  have u : simultaneous A [] = fun _ => (1:ℝ) := by funext x; rfl
  simpa only [weightedMoment,u,one_mul,mean_const hg,mul_one] using aux k [] (by simp)

end AffineUnion

#print axioms AffineUnion.extend
#print axioms AffineUnion.moment_bound
