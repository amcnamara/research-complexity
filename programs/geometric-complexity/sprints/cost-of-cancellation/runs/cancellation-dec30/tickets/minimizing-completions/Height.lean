import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Topology.Connected.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MinimizingCompletions

open Finset

/-- Lower bound in (6) from both gate slacks at the mean trace. -/
theorem checkCost (b p q : ℝ) (lo : 0 ≤ b) (hi : b ≤ 1)
    (hp : 0 ≤ p) (hq : 0 ≤ q) (mass : 1 ≤ p + q) :
    min b (1-b) ≤ p * b + q * (1-b) := by
  calc
    _ ≤ (p + q) * min b (1-b) :=
      le_mul_of_one_le_left (le_min lo (sub_nonneg.mpr hi)) mass
    _ ≤ _ := by
      rw [add_mul]
      exact add_le_add (mul_le_mul_of_nonneg_left (min_le_left ..) hp)
        (mul_le_mul_of_nonneg_left (min_le_right ..) hq)

/-- Actual differing checks, counted once. The last premise drops
all other nonnegative contributions to the unscaled height. -/
theorem manyChecks {ι : Type*} (s : Finset ι) (p q : ι → ℝ)
    (hp : ∀ i ∈ s, 0 ≤ p i) (hq : ∀ i ∈ s, 0 ≤ q i)
    (mass : ∀ i ∈ s, 1 ≤ p i + q i) (gap : ℝ)
    (bound : ∑ i ∈ s, (p i * (1/2) + q i * (1-1/2)) ≤ gap) :
    (s.card : ℝ) / 2 ≤ gap := by
  have aux : ∀ i ∈ s, (1:ℝ)/2 ≤ p i * (1/2) + q i * (1-1/2) := by
    intro i hi
    apply le_trans _ (checkCost _ _ _ (by linarith) (by linarith)
      (hp i hi) (hq i hi) (mass i hi))
    exact le_min le_rfl (by linarith)
  calc
    _ = ∑ _i ∈ s, (1:ℝ)/2 := by rw [sum_const, nsmul_eq_mul]; ring
    _ ≤ _ := (sum_le_sum aux).trans bound

/-- Drop between two traces, with an arbitrary convex residual support. -/
theorem excess (M k h₁ h₂ h₀ r₁ r₂ r₀ F : ℝ) (hM : 0 ≤ M)
    (bend : k / 2 ≤ (h₁ + h₂) / 2 - h₀)
    (convex : r₀ ≤ (r₁ + r₂) / 2) (feasible : F ≤ M*h₀ + r₀) :
    M*k ≤ (M*h₁ + r₁ - F) + (M*h₂ + r₂ - F) := by
  linarith [mul_le_mul_of_nonneg_left bend hM]

/-- A full cell has only its two adjacent answers. -/
theorem cell (a j : ℤ) (η μ x phase : ℝ)
    (hη : 0 < η) (hμ : 0 < μ) (hx : 0 ≤ x) (hx' : x ≤ η)
    (hp : 0 ≤ phase) (hp' : phase ≤ η)
    (lo : (j:ℝ)*η + μ ≤ a*η + x - phase)
    (hi : (a:ℝ)*η + x - phase ≤ ((j:ℝ)+1)*η - μ) :
    (j = a - 1 ∧ x < phase) ∨ (j = a ∧ phase < x) := by
  have left : a - 1 ≤ j := by
    by_contra! h
    have h' : (j:ℝ) + 1 ≤ (a:ℝ) - 1 := by exact_mod_cast Int.add_one_le_of_lt h
    linarith [mul_le_mul_of_nonneg_right h' hη.le]
  have right : j ≤ a := by
    by_contra! h
    have h' : (a:ℝ) + 1 ≤ (j:ℝ) := by exact_mod_cast Int.add_one_le_of_lt h
    linarith [mul_le_mul_of_nonneg_right h' hη.le]
  rcases eq_or_lt_of_le right with rfl | h
  · exact Or.inr ⟨rfl, by linarith⟩
  · have e := le_antisymm (Int.le_sub_one_of_lt h) left
    subst j
    push_cast at hi
    exact Or.inl ⟨rfl, by linarith⟩

/-- If low and high witnesses can coexist only with combined excess
at least 2B, some point has no witness of either kind below B. The
witness predicates already include feasibility and the indicated label.
The two sublevel projections are closed, without a selection assumption. -/
theorem diagonal {X : Type*} [TopologicalSpace X] (D : Set X)
    (hD : IsPreconnected D) (L R : X → ℝ → Prop) (B : ℝ)
    (lclosed : IsClosed {x | ∃ e ≤ B, L x e})
    (rclosed : IsClosed {x | ∃ e ≤ B, R x e})
    (left : ∃ x ∈ D, ∀ e, ¬R x e) (right : ∃ x ∈ D, ∀ e, ¬L x e)
    (sep : ∀ x ∈ D, ∀ a b, L x a → R x b → 2*B ≤ a+b) :
    ∃ x ∈ D, ∀ e, L x e ∨ R x e → B ≤ e := by
  by_cases h : D ⊆ {x | ∃ e ≤ B, L x e} ∪ {x | ∃ e ≤ B, R x e}
  · obtain ⟨x, hx, hxr⟩ := left
    obtain ⟨y, hy, hyl⟩ := right
    have xl : ∃ e ≤ B, L x e := (h hx).resolve_right
      (fun ⟨e, _, he⟩ => hxr e he)
    have yr : ∃ e ≤ B, R y e := (h hy).resolve_left
      (fun ⟨e, _, he⟩ => hyl e he)
    obtain ⟨z, hz, ⟨a, ha, hza⟩, b, hb, hzb⟩ :=
      isPreconnected_closed_iff.mp hD _ _ lclosed rclosed h ⟨x, hx, xl⟩ ⟨y, hy, yr⟩
    refine ⟨z, hz, ?_⟩
    rintro e (he | he)
    · linarith [sep z hz e b he hzb]
    · linarith [sep z hz a e hza he]
  · obtain ⟨x, hx, hn⟩ := Set.not_subset.mp h
    refine ⟨x, hx, ?_⟩
    rintro e he
    by_contra! he'
    exact hn (he.imp (fun hL => ⟨e, he'.le, hL⟩) (fun hR => ⟨e, he'.le, hR⟩))

/-- In a binary carry the smaller answer accepts a lower candidate
and the larger rejects a higher one. With 2γ r = gap + γ, the
first clipping gate is max 0 r. At the mean trace its two slacks
are r₁/2 and -r₀/2, even if the validation gate was removed. -/
theorem carryRamp (g μ γ r₀ r₁ : ℝ) (hγ : 0 < γ) (hμ : γ ≤ μ)
    (reject : 2*γ*r₀ ≤ -g-μ+γ) (accept : g+μ+γ ≤ 2*γ*r₁) :
    g ≤ 4*γ * min (r₁/2) (-r₀/2) := by
  rcases le_total (r₁/2) (-r₀/2) with h | h
  · rw [min_eq_left h]
    linarith
  · rw [min_eq_right h]
    linarith

#print axioms carryRamp
#print axioms checkCost
#print axioms manyChecks
#print axioms excess
#print axioms cell
#print axioms diagonal

end MinimizingCompletions
