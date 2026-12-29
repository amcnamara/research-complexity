import Std

/-! Local guard and integer implications in realization.md. -/
namespace CrossingRealization

-- On a fixed tag, S leaves its guard alone and P applies g.
theorem guard {X Y : Type} (s p : X → X) (g : Y → Y)
    (x u : X) (y v : Y) :
    (((s x, y) = (u, v)) ∧ ((p u, g v) = (x, y))) ↔
     (s x = u ∧ p u = x) ∧ y = v ∧ g y = y := by
  simp only [Prod.mk.injEq]
  constructor
  · rintro ⟨⟨a, rfl⟩, b, h⟩
    exact ⟨⟨a, b⟩, rfl, h⟩
  · rintro ⟨⟨a, b⟩, rfl, h⟩
    exact ⟨⟨a, rfl⟩, b, h⟩

/-- Positive entries, negative entries and rational rank after pair cancellation.
    The constructors take the path and cycle rank computations as inputs. -/
inductive Blocks : Nat → Nat → Nat → Prop
  | even (j : Nat) : Blocks j j j
  | plus (j : Nat) : Blocks (j+1) j (j+1)
  | minus (j : Nat) : Blocks j (j+1) (j+1)
  | cycle (j : Nat) (hj : 2 ≤ j) : Blocks j j (j-1)
  | join {p n r p' n' r' : Nat} : Blocks p n r → Blocks p' n' r' →
      Blocks (p+p') (n+n') (r+r')

theorem bounds {p n r : Nat} (h : Blocks p n r) :
    2*p ≤ 2*r + n ∧ 2*n ≤ 2*r + p ∧ r ≤ p+n := by
  induction h <;> omega

theorem residual {k b R : Nat} (h : Blocks (k+b) k R) :
    b ≤ R ∧ k ≤ 2*(R-b) ∧ R-b ≤ 2*k := by
  have := bounds h
  omega

/-- Multiplicities of BRR, BBRR, BRBR. At most one quadrangle type is used. -/
theorem copies {k r : Nat} (lo : k ≤ 2*r) (hi : r ≤ 2*k) :
    ∃ t u v : Nat, k = t + u + 2*v ∧ r = t + 2*u + v ∧ (u = 0 ∨ v = 0) := by
  by_cases h : r ≤ k
  · exact ⟨2*r-k, 0, k-r, by omega⟩
  · exact ⟨2*k-r, r-k, 0, by omega⟩

/-- Add alternating two-, four- and six-cycles up to a shared tuple. -/
theorem common {q k r h : Nat} (hq : q ≤ h) (hk : k ≤ h)
    (lo : k ≤ 2*r) (hi : r ≤ 2*k) :
    ∃ u v w : Nat, q+u = h ∧ k+2*v+3*w = 13*h ∧ r+v+2*w = 8*h ∧
      u ≤ h ∧ v ≤ 6*h ∧ w ≤ 3*h := by
  exact ⟨h-q, 2*h+3*r-2*k, 3*h+k-2*r, by omega⟩

#print axioms guard
#print axioms bounds
#print axioms residual
#print axioms copies
#print axioms common
end CrossingRealization
