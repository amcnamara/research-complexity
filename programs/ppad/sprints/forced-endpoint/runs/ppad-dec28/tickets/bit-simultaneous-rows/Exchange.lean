import Std

/- An arrow starts at a row and points to its one input.
   The two labels sharing a physical name in different words
   are still separate vertices here. -/
namespace CopyExchange
variable {V : Type} [DecidableEq V]

def change (f : V → V) (x y b : V) : V :=
  if b = x then f y else if b = y then f x else f b

def agrees (f : V → V) (v : V → Bool) := ∀ b, v b = v (f b)

def rest (f : V → V) (x y : V) (v : V → Bool) :=
  ∀ b, b ≠ x → b ≠ y → v b = v (f b)

-- Each deleted edge was on a cycle disjoint from the other.
-- The original cycle minus this edge supplies the required equalities.
theorem join (f : V → V) (x y : V) (hne : x ≠ y)
    (paths : ∀ v, rest f x y v → v x = v (f x) ∧ v y = v (f y))
    (v : V → Bool) :
    agrees (change f x y) v ↔ agrees f v ∧ v x = v y := by
  constructor
  · intro hv
    have r : rest f x y v := by
      intro b l m
      simpa only [change, if_neg l, if_neg m] using hv b
    obtain ⟨hx,hy⟩ := paths v r
    constructor
    · intro b
      by_cases l : b = x
      · exact l.symm ▸ hx
      by_cases m : b = y
      · exact m.symm ▸ hy
      exact r b l m
    · have a : v x = v (f y) := by simpa [change] using hv x
      exact a.trans hy.symm
  · rintro ⟨hv,eq⟩ b
    by_cases l : b = x
    · subst b
      simpa [change] using eq.trans (hv y)
    by_cases m : b = y
    · subst b
      simpa [change,Ne.symm hne] using eq.symm.trans (hv x)
    simpa [change,l,m] using hv b

theorem price (f : V → V) (x y : V) (hne : x ≠ y) (t : V) :
    (decide (change f x y x = t)).toNat + (decide (change f x y y = t)).toNat =
      (decide (f x = t)).toNat + (decide (f y = t)).toNat := by
  simp [change,Ne.symm hne,Nat.add_comm]

#print axioms join
#print axioms price
end CopyExchange
