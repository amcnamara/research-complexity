import Mathlib.Order.Monotone.Basic

/- Middle closures and the switch in (9). No sign condition on sep. -/
namespace BandSwitch

variable {W : Type*} [Preorder W]
variable (wt : W → ℕ) (k t : ℕ) (Y Z sep J mask L : W → Prop)

def mid (z : W) := k < wt z ∧ wt z ≤ t

def output (z : W) := (J z ∧ mask z) ∨ (L z ∧ wt z ≤ k)

theorem join
    (left : Monotone L)
    (inc : Monotone J) (upper : Monotone mask)
    (cons : ∀ x z, x ≤ z → Y x → Z z → False)
    (loL : ∀ z, wt z ≤ k → (L z ↔ Y z))
    (loJ : ∀ z, wt z ≤ k → ¬J z)
    (hiJ : ∀ z, t < wt z → J z)
    (hiMask : ∀ z, t < wt z → (mask z ↔ Y z))
    (highCover : ∀ z, t < wt z → Y z ∨ Z z)
    (sepY : ∀ x z, x ≤ z → Y x → mid wt k t z → sep z)
    (sepZ : ∀ x z, x ≤ z → Z z → mid wt k t x → ¬sep x)
    (unionExact : ∀ z, mid wt k t z →
        (J z ↔ ∃ x, x ≤ z ∧ mid wt k t x ∧ sep x))
    (maskExact : ∀ z, mid wt k t z →
        (mask z ↔ ∀ b, z ≤ b → t < wt b → ¬ Z b)) :
    Monotone (output wt k J mask L) ∧
    (∀ z, Y z → output wt k J mask L z) ∧
    (∀ z, Z z → ¬output wt k J mask L z) := by
  have above : ∀ x z, x ≤ z → Y x → k < wt z → J z ∧ mask z := by
    intro x z xz y hz
    rcases le_or_gt (wt z) t with h | h
    · have m : mid wt k t z := ⟨hz,h⟩
      refine ⟨(unionExact z m).mpr ⟨z, le_rfl, m, sepY x z xz y m⟩,
        (maskExact z m).mpr ?_⟩
      intro b zb _
      exact cons x b (xz.trans zb) y
    · refine ⟨hiJ z h, (hiMask z h).mpr ?_⟩
      exact (highCover z h).resolve_right (cons x z xz y)
  refine ⟨?_, ?_, ?_⟩
  · intro x z xz hx
    rcases hx with ⟨a,b⟩ | ⟨a,b⟩
    · exact Or.inl ⟨inc xz a, upper xz b⟩
    · rcases le_or_gt (wt z) k with hz | hz
      · exact Or.inr ⟨left xz a, hz⟩
      · exact Or.inl (above x z xz ((loL x b).mp a) hz)
  · intro z y
    rcases le_or_gt (wt z) k with h | h
    · exact Or.inr ⟨(loL z h).mpr y,h⟩
    · exact Or.inl (above z z le_rfl y h)
  · intro z no h
    rcases h with ⟨a,b⟩ | ⟨a,b⟩
    · have gt : k < wt z := lt_of_not_ge fun h => loJ z h a
      rcases le_or_gt (wt z) t with h | h
      · obtain ⟨x, xz, m, yes⟩ := (unionExact z ⟨gt,h⟩).mp a
        exact sepZ x z xz no m yes
      · exact cons z z le_rfl ((hiMask z h).mp b) no
    · exact cons z z le_rfl ((loL z b).mp a) no

end BandSwitch
#print axioms BandSwitch.join
