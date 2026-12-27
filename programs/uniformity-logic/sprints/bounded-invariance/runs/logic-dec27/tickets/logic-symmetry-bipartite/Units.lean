import Mathlib.Combinatorics.SimpleGraph.Bipartite

namespace BipartiteUnits

open Finset SimpleGraph

variable {A : Type} [Fintype A] {G : SimpleGraph A} [DecidableRel G.Adj]

def missing (G : SimpleGraph A) [DecidableRel G.Adj] (S : Finset A) :=
  ∑ x ∈ S, (3 - G.degree x)

theorem accounting (S : Finset A) (cap : ∀ x, G.degree x ≤ 3) :
    missing G S + (∑ x ∈ S, G.degree x) = S.card * 3 := by
  unfold missing
  rw [← sum_add_distrib]
  simp [Nat.sub_add_cancel (cap _)]

-- With at most two deficits, either there are none or each side has one.
theorem exits {S T : Finset A} (bip : G.IsBipartiteWith S T)
    (cap : ∀ x, G.degree x ≤ 3) (few : missing G S + missing G T ≤ 2) :
    S.card = T.card ∧ ((missing G S = 0 ∧ missing G T = 0) ∨
                      (missing G S = 1 ∧ missing G T = 1)) := by
  have left := accounting S cap
  have right := accounting T cap
  rw [isBipartiteWith_sum_degrees_eq bip] at left
  omega

def cost (k : ℕ) := 2 + 6*((k-1)*8 + 14)
def votes (k : ℕ) := 1 + 6*((k-1)*4 + 7)

theorem budget {k : ℕ} (hk : 1 ≤ k) :
    cost k = 48*k+38 ∧ cost k = 2*votes k ∧ 0 < votes k := by
  unfold cost votes
  omega

-- A unit with m pieces has a direct edge and a detour of 4m+1 edges.
-- d is the distance along the detour from the nearer end.
theorem eligible {m d : ℕ} (lo : 1 ≤ m) (hi : m ≤ 2) (near : d ≤ m) :
    d + 1 < 4*m+1-d ∧ d+6 > 2*m+1 := by omega

-- Layer offset of the first detour vertex, the maximum offset reached
-- through it, and the remaining distance to that maximum from the far port.
theorem profile {m : ℕ} (lo : 1 ≤ m) (hi : m ≤ 2) :
    (2*m+1 = 5 ↔ m = 2) ∧ 2*m+1 < 6 ∧ 2*m+1-2 < 4 := by omega

theorem distances {k i : ℕ} (hk : 6 ≤ k) (hi : i ≤ 2*k) :
    i+6 ≤ 4*k ∧ i < 4*k+1-i := by omega

#print axioms exits
#print axioms budget
#print axioms eligible
#print axioms profile
#print axioms distances
end BipartiteUnits
