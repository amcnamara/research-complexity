import Std

/-! Discrete path comparisons in the centered, parity-constrained lattice. -/
namespace Boxes

def compatible (p q : Nat → Int) (a b : Nat) :=
  (∀ t, a ≤ t → t < b → p (t+1) ≤ p t + 1 ∧ q t ≤ q (t+1) + 1) ∧
  (∀ t, a ≤ t → t ≤ b → ∃ k : Int, p t - q t = 2*k)

/-- A later or lexicographically smaller alternative can be spliced at
    its first meeting, using positions on the exposed side until then. -/
theorem catchUp {p q : Nat → Int} {a b : Nat}
    (step : compatible p q a b) (ab : a ≤ b) (start : p a ≤ q a) (stop : q b ≤ p b) :
    ∃ t, a ≤ t ∧ t ≤ b ∧ p t = q t ∧ (∀ s, a ≤ s → s < t → p s < q s) := by
  induction b using Nat.strongRecOn with
  | ind b ih =>
    by_cases h : a = b
    · subst b
      exact ⟨a, by omega, by omega, by omega, by intros; omega⟩
    by_cases prev : ∃ s, a ≤ s ∧ s < b ∧ q s ≤ p s
    · obtain ⟨s, hs, sb, he⟩ := prev
      have restricted : compatible p q a s :=
        ⟨fun i hi hi' => step.1 i hi (by omega), fun i hi hi' => step.2 i hi (by omega)⟩
      obtain ⟨t, ht, ts, e, first⟩ := ih s sb restricted hs he
      exact ⟨t, ht, by omega, e, first⟩
    have before (s : Nat) (hs : a ≤ s) (sb : s < b) : p s < q s :=
      Int.lt_of_not_ge fun bad => prev ⟨s, hs, sb, bad⟩
    have h₁ := before (b-1) (by omega) (by omega)
    have h₂ := step.1 (b-1) (by omega) (by omega)
    rw [Nat.sub_add_cancel (by omega)] at h₂
    obtain ⟨k, hk⟩ := step.2 b ab (by omega)
    exact ⟨b, ab, by omega, by omega, before⟩

/-- Catch the reflected or the actual boundary. -/
theorem boundary {p q : Nat → Int} {a b : Nat}
    (step : compatible q (fun t => max (p t) (-p t)) a b) (ab : a ≤ b)
    (start : q a = 0) (stop : max (p b) (-p b) ≤ q b) :
    ∃ t, a ≤ t ∧ t ≤ b ∧ (p t = q t ∨ p t = -q t) ∧
      (∀ s, a ≤ s → s < t → q s < max (p s) (-p s)) := by
  obtain ⟨t, ha, hb, eq, h⟩ := catchUp step ab (by omega) stop
  refine ⟨t, ha, hb, ?_, h⟩
  omega

theorem stretch (w b : Int) (h : 3*w ≤ 4*b) : w ≤ 2*b - w/2 := by omega

#print axioms catchUp
#print axioms boundary
#print axioms stretch
end Boxes
