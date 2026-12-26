import Std

namespace OrbitLabels

-- Counting a maximum-degree row with a named column omitted detects
-- a nonneighbor of the unique maximum using only a positive threshold.
theorem omitted {X : Type} [DecidableEq X] (x z : X) (row : X → Nat)
    (outside : X → X → Nat) (adj : X → X → Prop) [DecidableRel adj]
    (d : Nat) (top : row x = d) (strict : ∀ y, y ≠ x → row y < d)
    (split : ∀ y, y ≠ z → outside y z + (if adj y z then 1 else 0) = row y) :
    (∃ y, y ≠ z ∧ d ≤ outside y z) ↔ x ≠ z ∧ ¬adj x z := by
  constructor
  · rintro ⟨y, ne, count⟩
    have h := split y ne
    by_cases e : y = x
    · subst y
      refine ⟨ne, fun a => ?_⟩
      rw [if_pos a] at h
      omega
    · have := strict y e
      omega
  · rintro ⟨ne, no⟩
    have h := split x ne
    rw [if_neg no] at h
    exact ⟨x, ne, by omega⟩

theorem tagName {r k j u outside : Nat}
    (split : outside + (if j < u then 1 else 0) = r-j) :
    (k+j ≤ k+u ∧ r-j ≤ outside) ↔ j = u := by
  split at split <;> omega

-- Every high-degree vertex touching a named tag belongs to the data.
-- The displayed hypotheses state the frame and the decoded tag incidences.
theorem identity {X I : Type} {l : Nat} (positive : 0 < l)
    (data : I → X) (code : I → Fin l → Bool) (big : X → Prop)
    (touch : X → Fin l → Bool → Prop)
    (unique : ∀ i j, (∀ h, code i h = code j h) → i = j)
    (shape : ∀ z h b, big z → touch z h b → ∃ i, z = data i)
    (degree : ∀ i, big (data i))
    (marks : ∀ i h b, touch (data i) h b ↔ b = code i h)
    (z : X) (j : I) :
    (big z ∧ ∀ h, touch z h (code j h)) ↔ z = data j := by
  constructor
  · rintro ⟨large, bits⟩
    obtain ⟨i, rfl⟩ := shape _ _ _ large (bits ⟨0, positive⟩)
    have e := unique j i (fun h => (marks i h _).mp (bits h))
    rw [e]
  · rintro rfl
    exact ⟨degree j, fun h => (marks j h _).mpr rfl⟩

theorem edgeRead {X I : Type} (data : I → X) (name : I → X → Prop)
    (good : ∀ i z, name i z ↔ z = data i) (adj : X → X → Prop) (i j : I) :
    (∃ x y, name i x ∧ adj x y ∧ name j y) ↔ adj (data i) (data j) := by
  simp only [good]
  simp

theorem bounds {v l k a r b : Nat} (len : 2 ≤ l) (bits : r = 2*l)
    (fill : a = 2*r+1) (extra : b = r+1)
    (threshold : k = (v+1)/2) (vertices : 4 ≤ v) :
    (v+2*a+1)/2 = k+a ∧ k+r < k+a-1 ∧ r+1 < a ∧
    v+a-1+l < v+a-1+b ∧ k+r < v+a-1+b ∧
    (∀ x y : Nat, k+a ≤ x+y → y ≤ a → k ≤ x) := by
  refine ⟨by omega, by omega, by omega, by omega, by omega, ?_⟩
  intro x y pass cap
  omega

#print axioms omitted
#print axioms tagName
#print axioms identity
#print axioms edgeRead
#print axioms bounds
end OrbitLabels
