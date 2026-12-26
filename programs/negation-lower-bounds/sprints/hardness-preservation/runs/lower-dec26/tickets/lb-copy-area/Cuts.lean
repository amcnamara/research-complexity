import Std

namespace AreaCut

/-- n is the original order, k the total discarded, b a cumulative
    upper bound on its edge boundary. Each entry is the size removed
    and its outgoing edges to the vertices left after the step. -/
def run (n : Nat) : Nat → Nat → List (Nat × Nat) → Prop
  | _, _, [] => True
  | k, b, (s, e) :: rest =>
      2*s + k ≤ n ∧ 384*e ≤ s ∧
      min (k+s) (n-(k+s)) ≤ 96*(b+e) ∧
      run n (k+s) (b+e) rest

theorem prune (n k b : Nat) (a : 4*k < n) (budget : 3072*b ≤ n+8*k)
    (removals : List (Nat × Nat)) (h : run n k b removals) :
    4*(k + (removals.map Prod.fst).sum) < n := by
  induction removals generalizing k b with
  | nil => simpa
  | cons pair rest ih =>
    rcases pair with ⟨s, e⟩
    rw [run] at h
    obtain ⟨half, small, expand, restok⟩ := h
    have next : 4*(k+s) < n := by omega
    have remaining := ih (k+s) (b+e) next (by omega) restok
    simp only [List.map_cons, List.sum_cons]
    omega

/-- Apply the constants of (4) and (9), given the two boundary
    sums, path congestion and physical partition estimates. -/
theorem charge (n core d logical physical w : Nat)
    (mass : 3*n ≤ 4*core) (expands : core ≤ 768*logical)
    (congestion : logical ≤ 27*physical) (cut : d*physical ≤ 105*w) :
    d*n ≤ 2903040*w := by
  have bound : 3*n ≤ 82944*physical := by omega
  have h := Nat.mul_le_mul_left d bound
  rw [Nat.mul_left_comm d 3, Nat.mul_left_comm d 82944] at h
  omega

#print axioms prune
#print axioms charge

end AreaCut
