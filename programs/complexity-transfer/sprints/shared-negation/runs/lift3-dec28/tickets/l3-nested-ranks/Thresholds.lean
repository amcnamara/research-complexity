import Mathlib.Tactic

/-! A necessary outer count from three applications of the terminal
obstruction. The underlying matrix construction is an explicit premise. -/
namespace NestedThresholds

def cost (s z u g k a : ℕ) :=
  min (s*z+9*g) (min (k*(s+9*g)) (k*a*(32*u+9*g)))

theorem scale {s z u g k a : ℕ} (h : g ≤ u) (hu : u ≤ s) (hk : k ≤ z) :
    k * min s (a*u) ≤ cost s z u g k a ∧
      cost s z u g k a ≤ 41 * (k * min s (a*u)) := by
  unfold cost
  constructor
  · apply le_min
    · calc
        _ ≤ z * s := Nat.mul_le_mul hk (min_le_left _ _)
        _ ≤ _ := by rw [mul_comm]; omega
    · apply le_min
      · exact Nat.mul_le_mul_left _ (by omega)
      · rw [Nat.mul_assoc]
        exact Nat.mul_le_mul_left _ ((min_le_right _ _).trans (Nat.mul_le_mul_left _ (by omega)))
  · by_cases he : s ≤ a*u
    · rw [min_eq_left he]
      apply (min_le_right _ _).trans
      apply (min_le_left _ _).trans
      calc
        _ ≤ k * (41*s) := Nat.mul_le_mul_left _ (by omega)
        _ = _ := by ring
    · rw [min_eq_right (le_of_lt (not_le.mp he))]
      apply (min_le_right _ _).trans
      apply (min_le_right _ _).trans
      calc
        _ ≤ k*a*(41*u) := Nat.mul_le_mul_left _ (by omega)
        _ = _ := by ring

variable {M I J L : Type*}

/-- A failure population counts the fixed selected centers only. -/
noncomputable def lost (Z : Finset J) (V : Finset L) (a : ℕ)
    (bad : M → I → J → Prop) (leaf : M → I → J → L → Prop) (x : M) (i : I) :
    Finset J := by
  classical
  exact Z.filter fun j => bad x i j ∨ a ≤ (V.filter (leaf x i j)).card

/-- Choose k fixed centers and a fixed leaves in each. If the whole
menu must have a surviving trial for every mask, each of the three
terminal obstruction bounds must be avoided. -/
theorem menu (trials : Finset I) (Z : Finset J) (V : Finset L)
    (s z u g d : ℕ) (bad₀ : M → I → Prop) (bad : M → I → J → Prop)
    (leaf : M → I → J → L → Prop)
    (coarse : trials.card * (s*z+9*g) < d → ∃ x, ∀ i ∈ trials, bad₀ x i)
    (centers : trials.card * (Z.card*(s+9*g)) < d →
      ∃ x, ∀ i ∈ trials, ∀ j ∈ Z, bad x i j)
    (leaves : trials.card * (Z.card*V.card*(32*u+9*g)) < d →
      ∃ x, ∀ i ∈ trials, ∀ j ∈ Z, ∀ l ∈ V, leaf x i j l)
    (survive : ∀ x, ∃ i ∈ trials, ¬ bad₀ x i ∧ (lost Z V V.card bad leaf x i).card < Z.card) :
    d ≤ trials.card * cost s z u g Z.card V.card := by
  classical
  unfold cost
  have distrib (b c : ℕ) : trials.card * min b c =
      min (trials.card * b) (trials.card * c) := by
    rcases le_total b c with h|h
    · rw [min_eq_left h, min_eq_left (Nat.mul_le_mul_left _ h)]
    · rw [min_eq_right h, min_eq_right (Nat.mul_le_mul_left _ h)]
  rw [distrib, distrib]
  apply le_min
  · by_contra! h
    obtain ⟨x, hx⟩ := coarse h
    obtain ⟨i, hi, hgood, _⟩ := survive x
    exact hgood (hx i hi)
  apply le_min
  · by_contra! h
    obtain ⟨x, hx⟩ := centers h
    obtain ⟨i, hi, _, hgood⟩ := survive x
    apply (not_le.mpr hgood)
    apply Finset.card_le_card
    intro j hj
    exact Finset.mem_filter.mpr ⟨hj, Or.inl (hx i hi j hj)⟩
  · by_contra! h
    obtain ⟨x, hx⟩ := leaves h
    obtain ⟨i, hi, _, hgood⟩ := survive x
    apply (not_le.mpr hgood)
    apply Finset.card_le_card
    intro j hj
    refine Finset.mem_filter.mpr ⟨hj, Or.inr (Finset.card_le_card ?_)⟩
    intro l hl
    exact Finset.mem_filter.mpr ⟨hl, hx i hi j hj l hl⟩

#print axioms scale
#print axioms menu
end NestedThresholds
