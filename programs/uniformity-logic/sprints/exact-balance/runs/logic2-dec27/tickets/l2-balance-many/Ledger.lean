import Mathlib.Data.Nat.ModEq

/-! Remaining arithmetic for the many-square order. Each T is the
number of vertices left after the cell components. -/
namespace BalanceMany

variable {L c h x t m M q H s a T : ℕ}

private theorem small {i j : ℕ} (hi : i < L) (hj : j < L)
    (mod : i ≡ j [MOD L]) : i = j := by
  change i % L = j % L at mod
  rwa [Nat.mod_eq_of_lt hi, Nat.mod_eq_of_lt hj] at mod

/-- Clean sums at the four counts. M-1 violates the vote bound and M+2
violates the spare vertex bound when the direct false positive is absent. -/
theorem clean (hl : 4*c < L) (hx : x < c) (hh : h < c)
    (ht : 1 ≤ t) (cap : h+t ≤ x+c) (pay : x+2 ≤ h+t)
    (res : M ≡ t [MOD L]) (trueAreas : m ≡ q [MOD L]) (limit : q < 4*c)
    (near : m+1 = M ∨ m = M ∨ m = M+1 ∨ m = M+2)
    (spare : 2*(c*m)+1 ≤ 2*(c*M+h)+q)
    (votes : c*M+h+q ≤ c*m+c+x) :
    (m = M ∧ q = t) ∨ (m = M+1 ∧ q = t+1 ∧ 2*(c-h) ≤ t) := by
  rcases near with e | e | e | e
  · have next := (trueAreas.add_right 1).symm
    rw [e] at next
    have eq := small (by omega) (by omega) (next.trans res)
    rw [← e, Nat.mul_succ] at votes
    omega
  · rw [e] at trueAreas
    exact Or.inl ⟨e, small (by omega) (by omega) (trueAreas.symm.trans res)⟩
  · rw [e] at trueAreas
    have eq := small (by omega) (by omega) (trueAreas.symm.trans (res.add_right 1))
    rw [e,Nat.mul_succ] at spare
    exact Or.inr ⟨e,eq,by omega⟩
  · rw [e] at trueAreas
    have eq := small (by omega) (by omega) (trueAreas.symm.trans (res.add_right 2))
    rw [e,Nat.mul_succ,Nat.mul_succ] at spare
    omega

/-- No cut in one direction. Every corner then belongs to a genuine square. -/
theorem bounded (hl : 4*c < L) (hc : 110683 ≤ c) (hx : x < c)
    (cap : t ≤ x+c) (res : M ≡ t [MOD L]) (lim : q ≤ x+c)
    (hm : m = M ∨ m = M+1) (hH : 1 ≤ H ∧ H ≤ 63180)
    (pieces : m ≡ q+H [MOD L]) :
    q ≤ t ∧ (m = M → q < t) := by
  rcases hm with e | e
  · rw [e] at pieces
    have eq := small (by omega) (by omega) (pieces.symm.trans res)
    omega
  · rw [e] at pieces
    have eq := small (by omega) (by omega) (pieces.symm.trans (res.add_right 1))
    omega

/-- Exact charge for the upper rectangle at its minimum tail loss, including
the lost singleton vote for two otherwise unused vertices. -/
theorem upper (hh : h < c) (left : T+2*c = 2*h+s+1) :
    (1 ≤ T ∧ h+s+(if a = 2 then 1 else 0)+(if T = 2 then 1 else 0) ≤ x+c) ↔
    (2*(c-h) ≤ s ∧
      s+(if a = 2 then 1 else 0)+(if s = 2*(c-h)+1 then 1 else 0) ≤ x+(c-h)) := by
  split_ifs <;> omega

theorem direct (hx : 2 ≤ x) (ht : 1 ≤ t) (left : T = 2*h+t) :
    (h+t+(if T = 2 then 1 else 0) ≤ x+1) ↔ h+t ≤ x+1 := by
  split_ifs <;> omega

#print axioms clean
#print axioms bounded
#print axioms upper
#print axioms direct
end BalanceMany
