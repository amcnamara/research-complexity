import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Field
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Module.Pi
import Mathlib.Algebra.Module.Prod
import Mathlib.LinearAlgebra.Span.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- The span in (5) keeps only the doubly unrestricted labels, two copies
   of the feature dimension and one final inequality. -/
namespace Slice
noncomputable section

variable {I J D K : Type} [Fintype D] [Fintype K]

def pair (a b : D → ℝ) := ∑ i, a i * b i

lemma pair_add (a b c : D → ℝ) : pair (a+b) c = pair a c + pair b c := by
  simp [pair, add_mul, Finset.sum_add_distrib]

lemma pair_scale (t : ℝ) (a b : D → ℝ) : pair (t • a) b = t * pair a b := by
  simp [pair, Finset.mul_sum, mul_assoc]

abbrev Lift (D K : Type) := (D → ℝ) × (K → ℝ) × (D → ℝ)

def passes (E : Submodule ℝ (Lift D K)) (z : D → ℝ) : Prop :=
  ∃ (r : K → ℝ) (p : D → ℝ), (∀ i, 0 ≤ r i) ∧ 0 ≤ pair p z ∧ (z,r,p) ∈ E

/-- h y represents the affine distance from the rejecting word y, after shifting.
    The two conclusions are conditional only on the corresponding diagonal
    inequalities. The test does not contain the chosen shift or any column. -/
theorem separate (z : I → D → ℝ) (w : J → D → ℝ)
    (p : I → D → ℝ) (q h : J → D → ℝ) (r : I → K → ℝ) (s : J → K → ℝ)
    (hr : ∀ x i, 0 ≤ r x i) (hs : ∀ y i, 0 ≤ s y i)
    (heq : ∀ x y, pair (z x) (h y) =
      pair (p x) (w y) + pair (z x) (q y) + pair (r x) (s y))
    (neg : ∀ y, pair (w y) (h y) < 0) :
    ∃ E : Submodule ℝ (Lift D K),
      (∀ x, 0 ≤ pair (p x) (z x) → passes E (z x)) ∧
      (∀ y, 0 ≤ pair (w y) (q y) → ¬passes E (w y)) := by
  let v : I → Lift D K := fun x => (z x, r x, p x)
  let E := Submodule.span ℝ (Set.range v)
  refine ⟨E, ?_, ?_⟩
  · intro x hx
    exact ⟨r x, p x, hr x, hx, Submodule.subset_span (Set.mem_range_self x)⟩
  intro y hy
  have rel (a : Lift D K) (ha : a ∈ E) :
      pair a.1 (h y) = pair a.2.2 (w y) + pair a.1 (q y) + pair a.2.1 (s y) := by
    change a ∈ Submodule.span ℝ (Set.range v) at ha
    induction ha using Submodule.span_induction with
    | mem a ha =>
      obtain ⟨x,rfl⟩ := ha
      exact heq x y
    | zero => simp [pair]
    | add a b _ _ ia ib =>
      change pair (a.1+b.1) (h y) =
        pair (a.2.2+b.2.2) (w y) + pair (a.1+b.1) (q y) + pair (a.2.1+b.2.1) (s y)
      simp only [pair_add, ia, ib]
      ring
    | smul t a _ ia =>
      change pair (t • a.1) (h y) =
        pair (t • a.2.2) (w y) + pair (t • a.1) (q y) + pair (t • a.2.1) (s y)
      simp only [pair_scale, ia]
      ring
  rintro ⟨u,f,hu,hf,hmem⟩
  have e : pair (w y) (h y) = pair f (w y) + pair (w y) (q y) + pair u (s y) :=
    rel (w y,u,f) hmem
  have ht : 0 ≤ pair u (s y) :=
    Finset.sum_nonneg (fun i _ => mul_nonneg (hu i) (hs y i))
  linarith [neg y]

#print axioms Slice.separate

end
end Slice
