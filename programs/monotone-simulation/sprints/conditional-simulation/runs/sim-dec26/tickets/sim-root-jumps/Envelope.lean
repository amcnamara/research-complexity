import Std

namespace UnaryJump

/- The address supplied on a low word is u.  Compare with an upper
   negative of weight w, whose required input address is v. -/
theorem forced (m t w r s v u : Nat) (a : Nat → Nat)
    (low : t + u = m) (upper : w + v = m + r)
    (left : t + s < w) (right : w + s < t + 2*r)
    (paid : w + a v ≤ m + s)
    (mono : u ≤ v → a u ≤ a v)
    (slope : v ≤ u → a u ≤ a v + 2*(u-v)) :
    a u < u := by
  by_cases order : u ≤ v
  · have := mono order
    omega
  · have := slope (by omega)
    omega

def tent (u v : Nat) := u - 2*(u-v)

theorem exactWindow (m t w r s v u : Nat) (size : w ≤ m)
    (low : t + u = m) (upper : w + v = m + r) :
    w + tent u v > m + s ↔ t + s < w ∧ w + s < t + 2*r := by
  unfold tent
  omega

theorem atPeak (u : Nat) : tent u u = u := by
  simp [tent]

theorem climb (u v : Nat) :
    tent u v ≤ tent u (v+1) ∧ tent u (v+1) ≤ tent u v + 2 := by
  unfold tent
  omega

/- A single translated start for each possible negative. -/
theorem denseCover (k p w s d : Nat)
    (lo : k + s < p) (width : s < d) (inside : p ≤ w ∧ w ≤ p+d) :
    ∃ t, k ≤ t ∧ t ≤ p ∧ t + s < w ∧ w ≤ t+d := by
  exact ⟨max k (w-d), by omega⟩

/- A chain of reductions can cover a gap without forming a composed
   address having a much larger slope. -/
inductive Path : Nat → Nat → List (Nat × Nat) → Prop where
  | last (b : Nat) : Path b b []
  | step {b r s xs} (drop : s < r) (rest : Path s b xs) :
      Path r b ((r,s)::xs)

theorem covers {r b xs} (h : Path r b xs) (w : Nat)
    (inside : b < w ∧ w ≤ r) :
    ∃ q s, (q,s) ∈ xs ∧ s < w ∧ w + s < 2*q := by
  induction h with
  | last => omega
  | @step b r s xs drop _ ih =>
    by_cases hi : s < w
    · exact ⟨r,s,by simp,hi,by omega⟩
    obtain ⟨q,t,mem,good⟩ := ih (by omega)
    exact ⟨q,t, List.mem_cons_of_mem _ mem,good⟩

#print axioms forced
#print axioms exactWindow
#print axioms atPeak
#print axioms climb
#print axioms denseCover
#print axioms covers
end UnaryJump
