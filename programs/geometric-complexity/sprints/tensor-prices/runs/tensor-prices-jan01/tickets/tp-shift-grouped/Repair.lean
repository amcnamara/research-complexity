import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Field
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Module.Pi
import Mathlib.Algebra.Module.Prod
import Mathlib.LinearAlgebra.Span.Basic
import Mathlib.Tactic.Linarith

/- A group of signed labels may be replaced by entirely new nonnegative
   products. Only the linear span of the paired row values matters. -/
namespace Repair
noncomputable section

variable {X Y A B : Type} [Fintype A] [Fintype B]

def pair (f g : A → ℝ) := ∑ i, f i * g i

lemma pair_add (f g h : A → ℝ) : pair (f+g) h = pair f h + pair g h := by
  simp [pair, add_mul, Finset.sum_add_distrib]

lemma pair_scale (t : ℝ) (f g : A → ℝ) : pair (t • f) g = t * pair f g := by
  simp [pair, Finset.mul_sum, mul_assoc]

def joint (a : X → A → ℝ) (u : X → B → ℝ) :=
  Submodule.span ℝ (Set.range (fun x => (a x, u x)))

theorem propagate (a : X → A → ℝ) (b : Y → A → ℝ)
    (u : X → B → ℝ) (v : Y → B → ℝ)
    (hg : ∀ x y, pair (a x) (b y) = pair (u x) (v y))
    (z : (A → ℝ) × (B → ℝ)) (hz : z ∈ joint a u) (y : Y) :
    pair z.1 (b y) = pair z.2 (v y) := by
  unfold joint at hz
  induction hz using Submodule.span_induction with
  | mem z hz =>
    obtain ⟨x,rfl⟩ := hz
    exact hg x y
  | zero => simp [pair]
  | add p q _ _ hp hq =>
    change pair (p.1+q.1) _ = pair (p.2+q.2) _
    rw [pair_add, pair_add, hp, hq]
  | smul c p _ hp =>
    change pair (c • p.1) _ = pair (c • p.2) _
    rw [pair_scale, pair_scale, hp]

/-- Both actual membership and the diagonal contradiction, for arbitrary
    finite index sets of old and replacement labels in each group. -/
theorem groups {G : Type} [Fintype G] (I J : G → Type)
    [∀ g, Fintype (I g)] [∀ g, Fintype (J g)]
    (a : ∀ g, X → I g → ℝ) (b : ∀ g, Y → I g → ℝ)
    (u : ∀ g, X → J g → ℝ) (v : ∀ g, Y → J g → ℝ)
    (hu : ∀ g x i, 0 ≤ u g x i) (hv : ∀ g y i, 0 ≤ v g y i)
    (hg : ∀ g x y, pair (a g x) (b g y) = pair (u g x) (v g y)) :
    (∀ x, ∃ w : ∀ g, J g → ℝ,
      (∀ g i, 0 ≤ w g i) ∧ (∀ g, (a g x,w g) ∈ joint (a g) (u g))) ∧
    ∀ (z : ∀ g, I g → ℝ) (w : ∀ g, J g → ℝ),
      (∀ g i, 0 ≤ w g i) → (∀ g, (z g,w g) ∈ joint (a g) (u g)) →
      ∀ (y : Y) (e c : ℝ), 0 < e → 0 < c →
        (∑ g, pair (z g) (b g y)) ≠ -e*c := by
  constructor
  · intro x
    refine ⟨fun g => u g x, fun g i => hu g x i, fun g => ?_⟩
    exact Submodule.subset_span (Set.mem_range_self x)
  intro z w hw hmem y e c he hc
  have h : 0 ≤ ∑ g, pair (z g) (b g y) := by
    apply Finset.sum_nonneg
    intro g _
    have eq : pair (z g) (b g y) = pair (w g) (v g y) :=
      propagate _ _ _ _ (hg g) (z g,w g) (hmem g) y
    rw [eq]
    exact Finset.sum_nonneg (fun i _ => mul_nonneg (hw g i) (hv g y i))
  exact ne_of_gt (lt_of_lt_of_le (mul_neg_of_neg_of_pos (neg_lt_zero.mpr he) hc) h)

/-- In the common-direction test (17), projecting onto h gives a square
    coefficient for each label, even when the probe weights have both signs. -/
theorem diagonal (e c : ℝ) (he : 0 < e) (hc : 0 < c)
    (p q a : A → ℝ) (hp : ∀ i, 0 ≤ p i) (hq : ∀ i, 0 ≤ q i) :
    -2*e*c - ∑ i, p i * q i * (a i)^2 < 0 := by
  have h : 0 ≤ ∑ i, p i * q i * (a i)^2 :=
    Finset.sum_nonneg (fun i _ => mul_nonneg (mul_nonneg (hp i) (hq i)) (sq_nonneg _))
  linarith [mul_pos he hc]

#print axioms Repair.propagate
#print axioms Repair.groups
#print axioms Repair.diagonal

end
end Repair
