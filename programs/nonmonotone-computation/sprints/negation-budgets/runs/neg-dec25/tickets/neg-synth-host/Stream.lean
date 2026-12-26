import Std

/- Counts of selected edges at the ports of one gadget in the projected graph.
   Connectivity edges are fixed low. Incoming arcs end at R1,R2 and outgoing
   arcs start at L2,L3. The input x controls the central diagonal L2--R2.
   Nat counts with total one at each vertex automatically lie in {0,1}. -/
namespace MatchingStream

def Old (x i₁ i₂ o₂ o₃ : Nat) :=
  ∃ m : Nat, m ≤ x ∧ i₁ + i₂ + m = 1 ∧ o₂ + o₃ + m = 1

def Split (x i₁ i₂ o₂ o₃ : Nat) :=
  ∃ a m c f g : Nat, m ≤ x ∧
    a + f = 1 ∧ m + g + o₂ = 1 ∧ c + o₃ = 1 ∧
    a + i₁ = 1 ∧ m + f + i₂ = 1 ∧ c + g = 1

theorem split_iff (x i₁ i₂ o₂ o₃ : Nat) :
    Split x i₁ i₂ o₂ o₃ ↔ Old x i₁ i₂ o₂ o₃ := by
  constructor
  · rintro ⟨a, m, c, f, g, hm, l₁, l₂, l₃, r₁, r₂, r₃⟩
    exact ⟨m, hm, by omega, by omega⟩
  · rintro ⟨m, hm, r, l⟩
    refine ⟨1 - i₁, m, 1 - o₃, i₁, o₃, hm, ?_⟩
    omega

/-- At a cut of a subcubic graph with t pairs, matched internally,
    a-1 prior binary mergers account for two distinct extra edges each.
    The parameter z bounds pairs beyond one per leaf. -/
theorem cut_bound (t a z inside boundary : Nat)
    (leaf : 1 ≤ a) (excess : t ≤ a + z)
    (used : t + 2 * (a - 1) ≤ inside)
    (degree : 2 * inside + boundary ≤ 6 * t) :
    boundary ≤ 4 * (z + 1) := by
  omega

#print axioms split_iff
#print axioms cut_bound
end MatchingStream
