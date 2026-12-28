import Std

/- Only the cost comparison. The finite-state realization and the uniform
   quantifiers on census estimates are hand arguments. -/
namespace OneDeadline

def ticks (R u : Nat) : Nat :=
  8 * R + 8 * min R u + 16 * (u - R)

theorem clock (R u : Nat) :
    ticks R u = max (8 * R + 8 * u) (16 * u) := by
  unfold ticks
  omega

/-- A nonempty final group may stop early internally. It is billed in full. -/
theorem grouped {R N K t u : Nat} (fits : R ≤ N)
    (endGroup : t ≤ u * K) (first : u = 0 ∨ (u-1) * K < t) :
    ticks R u ≤ 16 * N ↔ t ≤ N * K := by
  rw [clock]
  constructor
  · intro h
    exact Nat.le_trans endGroup (Nat.mul_le_mul_right K (by omega : u ≤ N))
  · intro h
    by_cases le : u ≤ N
    · omega
    have m := Nat.mul_le_mul_right K (by omega : N ≤ u-1)
    omega

theorem stretched {t H D : Nat} (pos : 0 < D) :
    t * D ≤ H * D ↔ t ≤ H := by
  exact Nat.mul_le_mul_right_iff pos

/-- In units of one grid spacing, d is the last positive index, with
    d = 0 for an empty set. A later refinement stays inside the old bounds. -/
theorem refine {q d lo hi a b : Nat}
    (left : d - 1 ≤ lo) (right : hi ≤ min q (d + 2))
    (narrow : lo ≤ a) (narrow' : b ≤ hi) :
    b ≤ a + 3 := by
  omega

#print axioms clock
#print axioms grouped
#print axioms stretched
#print axioms refine
end OneDeadline
