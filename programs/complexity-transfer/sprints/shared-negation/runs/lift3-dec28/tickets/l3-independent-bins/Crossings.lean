import Mathlib.Tactic

namespace LiftThree.Guard.Crossings

/-- Charge the two reset events, with their union paid only once. -/
theorem excess (h p q e f n₁ n₂ ε : ℝ)
    (charge : h ≤ p + q + e)
    (left : p ≤ n₁ + ε) (right : q ≤ n₂ + ε)
    (tv : n₁ + n₂ ≤ 2 * f + ε) :
    h - 2 * f ≤ e + 3 * ε := by
  linarith

/-- An interior double drop is the first zero in its entire lower rectangle.
    The cover may cross outside the positive hits. -/
def Corner (b : ℕ → ℕ → Prop) (i j : ℕ) : Prop :=
  ¬ b (i+1) (j+1) ∧ b i (j+1) ∧ b (i+1) j

theorem rectangle {b : ℕ → ℕ → Prop}
    (mon : ∀ i j x y, i ≤ x → j ≤ y → b x y → b i j)
    {i j x y : ℕ}
    (a : Corner b i j) (c : Corner b x y)
    (cross : ¬ b (i+1) (y+1)) (op : ¬ b (x+1) (j+1)) :
    i = x ∧ j = y := by
  obtain ⟨_, u, v⟩ := a
  obtain ⟨_, w, z⟩ := c
  have h₁ : ¬ i + 1 ≤ x := fun h => cross (mon _ _ _ _ h le_rfl w)
  have h₂ : ¬ x + 1 ≤ i := fun h => op (mon _ _ _ _ h le_rfl u)
  have h₃ : ¬ y + 1 ≤ j := fun h => cross (mon _ _ _ _ le_rfl h v)
  have h₄ : ¬ j + 1 ≤ y := fun h => op (mon _ _ _ _ le_rfl h z)
  omega

/-- Replacing the mixed reset counts by the product of their marginals
    creates a second-order discrepancy. -/
theorem defect (p q r s : ℝ) :
    (p+q)/2 * ((r+s)/2) - (q*r+p*s)/2 = (q-p)*(s-r)/4 := by
  ring

/-- At fixed one-sided signals each axis injects into the mixed bits:
    compare at a common point of the other axis. -/
theorem axis_bound {I J U V W : Type} [Fintype I] [Fintype J]
    [Fintype U] [Fintype V] [Fintype W]
    (u : I → U) (v : J → V) (w : I → J → W)
    (i₀ : I) (j₀ : J)
    (col : ∀ j, Function.Injective (fun i => (u i, v j, w i j)))
    (row : ∀ i, Function.Injective (fun j => (u i, v j, w i j))) :
    Fintype.card I * Fintype.card J ≤
      Fintype.card U * Fintype.card V * Fintype.card W ^ 2 := by
  have hi : Function.Injective (fun i => (u i, w i j₀)) := by
    intro a b h
    simp only [Prod.mk.injEq] at h
    apply col j₀
    simp [h.1, h.2]
  have hj : Function.Injective (fun j => (v j, w i₀ j)) := by
    intro a b h
    simp only [Prod.mk.injEq] at h
    apply row i₀
    simp [h.1, h.2]
  have h := Nat.mul_le_mul (Fintype.card_le_of_injective _ hi)
    (Fintype.card_le_of_injective _ hj)
  simp only [Fintype.card_prod] at h
  exact h.trans_eq (by ring)

#print axioms excess
#print axioms rectangle
#print axioms defect
#print axioms axis_bound

end LiftThree.Guard.Crossings
