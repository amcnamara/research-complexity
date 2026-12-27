import Std

/- The global restriction is paid once for a fixed seed. The local
   restriction can recur at every cut. Only its maximum enters each page. -/
namespace Deficit

theorem expOrder {x y : Nat} (h : 2^x ≤ 2^y) : x ≤ y := by
  apply Nat.le_of_not_lt
  intro gt
  have he := Nat.pow_le_pow_right (show 2 > 0 by decide) gt
  rw [Nat.pow_succ] at he
  have : 0 < 2^y := Nat.pow_pos (by decide)
  omega

-- R bits to choose a program and a planted acceptance fraction at least 2^(-3s).
-- n is the number of coordinates, G the total frozen in the chosen cylinder.
theorem globalCost (n s R G a b : Nat) (hg : G ≤ n)
    (dense : 2^(3*s*n) ≤ 2^(R+3*s)*a)
    (maximal : a ≤ b*2^(2*s*G))
    (room : b ≤ 2^(3*s*(n-G))) : s*G ≤ R+3*s := by
  have h := Nat.le_trans dense (Nat.mul_le_mul_left _ (Nat.le_trans maximal
      (Nat.mul_le_mul_right _ room)))
  rw [← Nat.pow_add, ← Nat.pow_add] at h
  have h' := expOrder h
  have eq : 3*s*n = 3*s*(n-G) + 3*(s*G) := by
    calc
      _ = 3*s*((n-G)+G) := by rw [Nat.sub_add_cancel hg]
      _ = _ := by rw [Nat.mul_add, Nat.mul_assoc 3 s G]
  rw [Nat.mul_assoc 2 s G] at h'
  omega

theorem residual (u g f b c : Nat)
    (best : c*2^(u*(g+f)) ≤ b*2^(u*g)) :
    c*2^(u*f) ≤ b := by
  rw [Nat.add_comm g f, Nat.mul_add, Nat.pow_add, ← Nat.mul_assoc] at best
  exact Nat.le_of_mul_le_mul_right best (Nat.pow_pos (by decide))

-- b elements in the global block, a in the current remainder, c selected.
theorem localCost (s w f a b c : Nat) (pos : 0 < b)
    (large : b ≤ a*2^(w+s)) (best : a ≤ c*2^(s*f))
    (spread : c*2^(2*s*f) ≤ b) : s*f ≤ w+s := by
  have chain := Nat.le_trans spread (Nat.le_trans large (Nat.mul_le_mul_right _ best))
  have pc : 0 < c := by
    by_cases eq : c = 0
    · rw [eq, Nat.zero_mul] at best
      have : a = 0 := by omega
      rw [this, Nat.zero_mul] at large
      omega
    · omega
  rw [Nat.mul_assoc c, ← Nat.pow_add] at chain
  have h := expOrder (Nat.le_of_mul_le_mul_left chain pc)
  rw [Nat.mul_assoc 2 s f] at h
  omega

-- Each list entry is the count already fixed on one page. If all pages
-- support a full clique then the following total budget is necessary.
theorem pagesCost (g : List Nat) (s k w : Nat)
    (all : ∀ x ∈ g, ∃ f, s*f ≤ w+s ∧ k ≤ x+f+2) :
    g.length*(s*k) ≤ s*g.sum + g.length*(w+3*s) := by
  induction g with
  | nil => simp
  | cons x xs ih =>
    obtain ⟨f, small, size⟩ := all x (by simp)
    have tail := ih (fun y hy => all y (by simp [hy]))
    have one := Nat.mul_le_mul_left s size
    rw [Nat.mul_add, Nat.mul_add, Nat.mul_comm s 2] at one
    rw [List.length_cons, List.sum_cons, Nat.succ_mul, Nat.succ_mul, Nat.mul_add]
    omega

#print axioms globalCost
#print axioms residual
#print axioms localCost
#print axioms pagesCost
end Deficit
