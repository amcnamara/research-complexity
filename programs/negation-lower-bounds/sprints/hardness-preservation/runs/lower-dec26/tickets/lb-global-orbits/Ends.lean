import Std

namespace RankEnds

/-- Each circuit has its own number of distinct attained ranks. -/
def Minimum {ι : Type} (r : ι → Nat) (m : Nat) : Prop :=
  (∀ i, m ≤ r i) ∧ ∃ i, r i = m

-- The even comparison has e = 0. The odd comparison has e = 1.
theorem bottom {ι : Type} {r : ι → Nat} {m : Nat} (lo : Minimum r m)
    (f : Bool) (j e : Nat) :
    (∀ i, 2*j + e ≤ 2*r i + f.toNat) ↔ 2*j + e ≤ 2*m + f.toNat := by
  constructor
  · intro all
    obtain ⟨i, eq⟩ := lo.2
    have := all i
    omega
  · intro h i
    have := lo.1 i
    omega

theorem top {ι : Type} {r k : ι → Nat} {m d : Nat}
    (ok : ∀ i, r i < k i) (room : ∀ i, d ≤ k i)
    (lo : Minimum (fun i => k i - 1 - r i) m) (f : Bool) (j e : Nat) :
    (∃ i, 2*(k i - d + j) + e ≤ 2*r i + f.toNat) ↔
      2*m + 2*j + e + 2 ≤ 2*d + f.toNat := by
  constructor
  · rintro ⟨i, hi⟩
    have h : m ≤ k i - 1 - r i := lo.1 i
    specialize ok i
    specialize room i
    omega
  · intro h
    obtain ⟨i, eq⟩ := lo.2
    refine ⟨i, ?_⟩
    change k i - 1 - r i = m at eq
    specialize ok i
    specialize room i
    omega

theorem readBottom (f : Bool) (d m j : Nat) (pos : 0 < d)
    (live : j < d) :
    (2*j ≤ 2*m + f.toNat ↔ j ≤ min (d-1) m) ∧
    (2*min (d-1) m + 1 ≤ 2*m + f.toNat ↔ f = true ∨ d ≤ m) := by
  cases f <;> simp <;> omega

theorem readTop (f : Bool) (d m j : Nat) (key : 0 < j) :
    (2*m + 2*j + 2 ≤ 2*d + f.toNat ↔ j ≤ d-1-m) ∧
    (2*m + 2*(d-1-m) + 3 ≤ 2*d + f.toNat ↔ f = true ∧ m < d) := by
  cases f <;> simp <;> omega

#print axioms bottom
#print axioms top
#print axioms readBottom
#print axioms readTop
end RankEnds
