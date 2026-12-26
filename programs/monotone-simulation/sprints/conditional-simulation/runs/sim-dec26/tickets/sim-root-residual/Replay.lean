import Std

namespace PhysicalReplay

/- All quantities are integers encoded by unary thresholds in the circuit.
   A non-forced true retained word needs no more than the cap when it
   has weight at least l. For a forced one we restore the whole input. -/
theorem cap (m l z a : Nat) (size : l ≤ z) (req : m ≤ z + a) :
    m ≤ z + min a (m-l) := by omega

theorem endpoint (m l r : Nat) (small : l ≤ m) (span : 1 < r) :
    l+(m-l+1) = m+1 ∧ l+(r-1)+(m-l+1) = m+r ∧
    l+(r-1)+(m-l) = m+(r-1) ∧ m+1 < m+r := by omega

theorem guardCases (m l u w : Nat) (fit : l ≤ m) (total : w + u = m)
    (notShort : ¬ m-l+2 ≤ u) (notLarge : ¬ l+1 ≤ w) :
    w = l ∨ w+1 = l := by omega

theorem forced (p0 p1 ov ideal : Prop) (clip : ov → ideal) (upper : ¬(p0 ∨ (ideal ∧ p1))) :
    ¬(p0 ∨ (ov ∧ p1)) ∧ ¬p0 ∧ (p1 → ¬ideal) := by
  have h0 : ¬p0 := fun h => upper (Or.inl h)
  exact ⟨fun h => h.elim h0 (fun h' => upper (.inr ⟨clip h'.1,h'.2⟩)),
    h0, fun h h' => upper (.inr ⟨h',h⟩)⟩

theorem identity {W : Type} (le : W → W → Prop) (h : W → Prop)
    (minimal : ∀ x y, h x → le y x → h y → y = x)
    (x z : W) (good : h x) (sub : le z x) (restore : Prop)
    (recovered : restore → z = x) (kept : ¬ restore → h z) : z = x := by
  by_cases ok : restore
  · exact recovered ok
  · exact minimal x z good sub (kept ok)

theorem noConflict (r m W count outside : Nat)
    (guard : m ≤ outside + W) (upper : outside + count ≤ m+r) :
    ¬ W+(r+1) ≤ count := by omega

theorem rootSums (m p l r w : Nat) (fit : l + w ≤ p) (range : p ≤ m)
    (span : 1 < r) :
    l + (p-l-w) + w + (m-p) = m ∧
    (l+r-1) + (p-l-w) + (w+1) + (m-p) = m+r := by omega

#print axioms cap
#print axioms endpoint
#print axioms guardCases
#print axioms forced
#print axioms identity
#print axioms noConflict
#print axioms rootSums
end PhysicalReplay
