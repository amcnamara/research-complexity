import Mathlib.Data.Nat.Basic

namespace Fusion

def tag (x y : ℕ) := 2*x + y

def splice (l h g : ℕ) := max l (min h g)

/-- Compose both regional tests with an arbitrary residual answer using
only monotone operations on threshold lists. -/
theorem identity (t r l h g : ℕ) :
    max (2*t + tag r l) (min (2*t + tag r h) (tag t g + 2*r)) =
    tag (t+r) (splice l h g) := by
  unfold tag splice
  omega

theorem whole {s l h g : ℕ} (bit : s ≤ 1) (side : l ≤ s)
    (pass : s ≤ h) (upper : h ≤ 1) (residual : l = 0 → h = 1 → g = s) :
    splice l h g = s := by
  unfold splice
  by_cases ll : l = 0
  · by_cases hh : h = 1
    · have := residual ll hh
      omega
    · omega
  · omega

/-- The table must admit the actual tuple, including the upper and
lower endpoints on words outside the residual. -/
theorem height {N M t r s : ℕ} (ht : t < N) (hr : r < M) (bit : s ≤ 1) :
    tag (t+r) s < 2*(N+M-1) := by unfold tag; omega

theorem rise {a b l h : ℕ} (bit : l ≤ 1) (hp : a ≤ b)
    (hc : a = b → l ≤ h) : tag a l ≤ tag b h := by unfold tag; omega

theorem fall {a b : ℕ} (cmp : tag a 1 ≤ tag b 0) : a < b := by
  unfold tag at cmp
  omega

/-- A pinned one at both ends of an edge cannot be the point at one end
and a difference direction at the other. -/
theorem pin {A D : Bool → Prop} (pts : ∀ e, A e → e = true)
    (dir : ∀ e, D e → e = false) : ¬∃ e, A e ∧ D e := by
  rintro ⟨e, ha, hd⟩
  have := (pts e ha).symm.trans (dir e hd)
  contradiction

#print axioms identity
#print axioms whole
#print axioms height
#print axioms rise
#print axioms fall
#print axioms pin
end Fusion
