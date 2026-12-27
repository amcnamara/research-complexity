import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace EdgeCoupling

/-- The separator uses threshold tests of the rank only. -/
def rankOutput {X : Type*} (rank : X → ℕ) (query : ℕ → X → Prop)
    (x : X) : Prop :=
  ∃ j, j ≤ rank x ∧ query j x

theorem levelQueries {X : Type*} (Y Z : X → Prop)
    (rank : X → ℕ) (query : ℕ → X → Prop)
    (wins : ∀ j y, Y y → rank y = j → query j y)
    (losses : ∀ j z, Z z → j ≤ rank z → ¬query j z) :
    (∀ y, Y y → rankOutput rank query y) ∧
    (∀ z, Z z → ¬rankOutput rank query z) := by
  constructor
  · intro y hy
    exact ⟨rank y, le_rfl, wins _ _ hy rfl⟩
  · rintro z hz ⟨j, hj, hq⟩
    exact losses j z hz hj hq

/-- The distribution-to-order step uses a coupled disagreement penalty. -/
theorem dyadic {g D t : ℝ} (hg : 0 ≤ g)
    (lo : g ≤ 4*t*D) (hi : 2*t*D ≤ g) :
    g^2 ≤ 8*D*(t*g - t^2*D) := by
  have h₁ := mul_nonneg (sub_nonneg.mpr lo) hg
  have h₂ := mul_nonneg (show 0 ≤ t*D by linarith) (sub_nonneg.mpr hi)
  nlinarith

/-- Scalar implication in (28) after the two fixed-input tests. -/
theorem independentBound {p r η : ℝ} (hη : 0 ≤ η) (h : r ≤ η)
    (step : r ≤ p → (p-r)^2 ≤ η*(p+r)) :
    p ≤ 3*η := by
  by_contra! hbad
  have h₁ : 2*η*(p-r) < (p-r)*(p-r) :=
    mul_lt_mul_of_pos_right (by linarith) (by linarith)
  have h₂ : η*(p+r) ≤ η*(2*(p-r)) :=
    mul_le_mul_of_nonneg_left (by linarith) hη
  nlinarith [step (by linarith)]

/-- Antichain condition on pivotal extrema with opposite labels. -/
theorem incomparable {X : Type*} [Preorder X] (target guard : X → Prop)
    (ht : ∀ {x y}, x ≤ y → target x → target y)
    (hg : ∀ {x y}, x ≤ y → guard x → guard y)
    {y z : X} (wy : target y) (lz : ¬target z)
    (gy : ¬guard y) (gz : guard z) :
    ¬y ≤ z ∧ ¬z ≤ y :=
  ⟨fun h => lz (ht h wy), fun h => gy (hg h gz)⟩

#print axioms levelQueries
#print axioms dyadic
#print axioms independentBound
#print axioms incomparable

end EdgeCoupling
