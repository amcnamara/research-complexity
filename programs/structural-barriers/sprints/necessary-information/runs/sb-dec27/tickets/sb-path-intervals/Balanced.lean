import Route

/-!
An integer sufficient condition for a balanced k-group scan. For the
cap in the question k is the least positive integer with 2^n ≤ n^k.
-/

namespace Grouped

def boundary (n k g : Nat) := g*(n/k) + min g (n%k)

theorem edge {n k g : Nat} :
    n/k ≤ boundary n k (g+1) - boundary n k g ∧
    boundary n k (g+1) - boundary n k g ≤ n/k + 1 := by
  unfold boundary
  rw [Nat.succ_mul]
  have q := Nat.zero_le (n/k)
  omega

theorem radix_bound {n k : Nat} (hk : 0 < k) (h : 2^n ≤ n^k) : 2^(n/k) ≤ n := by
  have small : (2^(n/k))^k ≤ 2^n := by
    rw [← Nat.pow_mul]
    exact Nat.pow_le_pow_right (by decide) (Nat.div_mul_le_self n k)
  exact Nat.le_of_not_lt (fun lt =>
    (Nat.not_lt_of_ge (Nat.le_trans small h)) (Nat.pow_lt_pow_left lt (by omega)))

def balanced (n k : Nat) (hk : 0 < k) (le : k ≤ n) (h : 2^n ≤ n^k) : Layout where
  n := n
  k := k
  cut := boundary n k
  first := by simp [boundary]
  last := by
    have rem := Nat.mod_lt n hk
    unfold boundary
    rw [Nat.min_eq_right (Nat.le_of_lt rem),Nat.div_add_mod]
  positive := hk
  grows := by
    intro g _
    have := (edge (n := n) (k := k) (g := g)).1
    have := Nat.div_pos le hk
    omega
  inside := by
    intro g hg
    unfold boundary
    have := Nat.mul_le_mul_right (n/k) (show g+1 ≤ k from hg)
    have := Nat.div_add_mod n k
    omega
  radix := by
    intro g _
    have e := (edge (n := n) (k := k) (g := g)).2
    have pow : 2^(boundary n k (g+1) - boundary n k g) ≤ 2^(n/k+1) :=
      Nat.pow_le_pow_right (by decide) e
    rw [Nat.pow_succ] at pow
    have := radix_bound hk h
    omega

/-- The full trace, exact terminal answer and uniform width bound
for the specified positive number of groups. -/
theorem scan {n k : Nat} (hk : 0 < k) (le : k ≤ n) (h : 2^n ≤ n^k)
    (z : AdaptiveScan.Wire → Bool) :
    let L := balanced n k hk le h
    let out := if ∀ j < n, z (.x j) = z (.i j) then z (.v (AdaptiveScan.pos n z n)) else false
    (∃ r, r+1 ≤ k ∧ L.Path z (2*n+2^n) (.saved out) n n (2^n) true r) ∧
    L.state z (2*n+2^n) = .saved out ∧
    (∀ t, L.code (L.state z t) < 16*n*k) ∧
    (∀ y t u, L.code (L.state z t) = L.code (L.state y u) → L.state z t = L.state y u) := by
  intro L out
  have answer : L.state z (2*n+2^n) = .saved out := L.exact_output z
  refine ⟨?_,answer,?_,fun y t u => L.injective (L.reachable z t) (L.reachable y u)⟩
  · obtain ⟨r,bound,path⟩ := L.complete z
    have e := L.follows z path
    change L.state z (2*n+2^n) = _ at e
    rw [answer] at e
    rw [e]
    exact ⟨r,bound,path⟩
  · intro t
    have bound := L.width _ (L.reachable z t)
    have cost : L.k * L.stride + 2 ≤ 16*n*k := by
      change k*(16*n-6)+2 ≤ 16*n*k
      have q : 16*n*k = k*((16*n-6)+6) := by
        rw [Nat.mul_comm (16*n) k,show 16*n-6+6=16*n by omega]
      rw [q,Nat.mul_add]
      omega
    exact Nat.lt_of_lt_of_le bound cost

#print axioms scan
end Grouped
