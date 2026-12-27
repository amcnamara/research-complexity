import Std

namespace Marker

def dist (N x y : Nat) : Nat :=
  let d := x - y + (y - x)
  min d (N-d)

variable {N m : Nat}

/-- Rotate and if needed reflect to put the marker at 0,1, reading
    out from 1 away from 0. Exact distances also work at equality
    in the lower bound on the circumference. -/
theorem outward (large : 2*m+2 ≤ N) (i z : Nat) (hi : i < m) (hz : z < N) :
    (dist N 1 z = i+1 ∧ dist N 0 z = i+2) ↔ z = i+2 := by
  simp only [dist]
  omega

/-- On either data interval the shorter distance is ordinary offset distance. -/
theorem within (large : 2*m+2 ≤ N) (i j : Nat) (hi : i < m) (hj : j < m) :
    dist N i j = i - j + (j - i) := by
  simp only [dist]
  omega

def far (N m y : Nat) := ∃ i, i < m ∧ dist N y i = m-1

theorem endpoint (large : 2*m+2 ≤ N) (y : Nat) (hy : y < m) :
    far N m y ↔ y = 0 ∨ y = m-1 := by
  constructor
  · rintro ⟨i,hi,h⟩
    rw [within large y i hy hi] at h
    omega
  · rintro (a|a)
    · exact ⟨m-1, by omega, by rw [within large y _ hy (by omega)]; omega⟩
    · exact ⟨0, by omega, by rw [within large y _ hy (by omega)]; omega⟩

theorem order (large : 2*m+2 ≤ N) (j i : Nat) (hj : j < m) :
    dist N 0 j = i ↔ j = i := by
  rw [within large 0 j (by omega) hj]
  omega

/-- For p the pairing permutation, a reversed first interval starts its
    mate list at p(m-1). The reversed last second interval starts at b
    with p(b) = m-1. Only the genuine first read can pass. -/
theorem distinguish (large : 2*m+2 ≤ N) (len : 3 ≤ m) (p : Nat → Nat)
    (range : ∀ i, i < m → p i < m)
    (inj : ∀ i j, i < m → j < m → p i = p j → i = j)
    (fixed : p 0 = 0) (moved : p (m-1) ≠ m-1)
    (b : Nat) (hb : b < m) (last : p b = m-1) :
    far N m (p 0) ∧ ¬far N m (p (m-1)) ∧ ¬far N m b := by
  have bound := range (m-1) (by omega)
  have nz : p (m-1) ≠ 0 := by
    intro h
    have := inj (m-1) 0 (by omega) (by omega) (h.trans fixed.symm)
    omega
  have bn : b ≠ 0 := by rintro rfl; omega
  have be : b ≠ m-1 := by intro e; rw [e] at last; contradiction
  rw [fixed, endpoint large 0 (by omega), endpoint large _ bound, endpoint large _ hb]
  omega

#print axioms outward
#print axioms distinguish
#print axioms order
end Marker
