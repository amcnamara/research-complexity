import Mathlib.Topology.Algebra.Ring.Real
import Mathlib.Topology.Separation.Hausdorff
import Mathlib.Tactic.Linarith

namespace RadonCoverage

variable {E I : Type*} [AddCommGroup E]

def Flat (f : E → ℝ) (K : Set E) : Prop :=
  ∀ x ∈ K, ∀ y ∈ K, f (x + y) = f x + f y

/-- On a cone with fixed upper and lower labels, exact widths carry
    vanishing relative gaps from the opposite orientation. -/
theorem across {K L : Set E} {f h : E → ℝ} (reverse : ∀ x ∈ K, -x ∈ L)
    (width : ∀ x, f x + f (-x) = h x + h (-x))
    (top : Flat h K) (bottom : Flat h L) (other : Flat f L) : Flat f K := by
  intro x hx y hy
  have hx' := reverse x hx
  have hy' := reverse y hy
  have w := width (x + y)
  rw [neg_add] at w
  linarith only [w, width x, width y, top x hx y hy, bottom _ hx' _ hy', other _ hx' _ hy']

section

variable [TopologicalSpace E]

/-- 'seen' contains all signed rays of located observations and zero.
    A cone omitted from both allowable orientations must have its
    whole interior in their closure. Flatness includes all boundary ties. -/
theorem coverage (K : I → Set E) (rev : I → I) (seen : Set E) (tested : Set I)
    (withWidths : Prop) (f h : E → ℝ)
    (regular : ∀ i, K i ⊆ closure (interior (K i)))
    (unique : ∀ i j x, x ∈ interior (K i) → x ∈ K j → i = j)
    (add : ∀ i x y, x ∈ K i → y ∈ K i → x + y ∈ K i)
    (flip : ∀ i x, x ∈ K i → -x ∈ K (rev i))
    (cover : ∀ x, x ∈ closure seen ∨
      ∃ i, x ∈ K i ∧ (i ∈ tested ∨ (withWidths ∧ rev i ∈ tested)))
    (cf : Continuous f) (ch : Continuous h)
    (absData : Set.EqOn f h seen)
    (width : withWidths → ∀ x, f x + f (-x) = h x + h (-x))
    (top : ∀ i, Flat h (K i)) (data : ∀ i ∈ tested, Flat f (K i)) :
    ∀ i, Flat f (K i) := by
  classical
  intro i
  by_cases used : i ∈ tested ∨ (withWidths ∧ rev i ∈ tested)
  · rcases used with direct | ⟨hw, hr⟩
    · exact data i direct
    exact across (flip i) (width hw) (top i) (top (rev i)) (data _ hr)
  have inside : interior (K i) ⊆ closure seen := by
    intro x hx
    rcases cover x with present | ⟨j, hj, good⟩
    · exact present
    obtain rfl := unique i j x hx hj
    exact (used good).elim
  have sub := Set.Subset.trans (regular i) (closure_minimal inside isClosed_closure)
  have same := (absData.closure cf ch).mono sub
  intro x hx y hy
  rw [same (add i x y hx hy), same hx, same hy, top i x hx y hy]

end

/-- The missed comparison witnesses strict failure of subadditivity
    for every size of the added positive displacement. -/
theorem missed {f b : E → ℝ} {x y : E} (base : f (x + y) = f x + f y)
    (first : b x = 0) (second : b y = 0) (joint : 0 < b (x + y)) :
    (f + b) x + (f + b) y < (f + b) (x + y) := by
  simp only [Pi.add_apply, base, first, second, add_zero]
  exact lt_add_of_pos_right _ joint

#print axioms across
#print axioms coverage
#print axioms missed

end RadonCoverage
