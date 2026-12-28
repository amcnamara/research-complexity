import Mathlib.Data.Nat.ModEq
import Mathlib.Tactic.Linarith

/-! Arithmetic of an arbitrary checked-cell ledger. N=cK+h, and
the tolerance is c-1+x. No geometric assumption in the silent case. -/
namespace FirstLayer

private theorem near {K c m h : ℕ} (hh : h < c)
    (low : c*K+h+2 ≤ c*m+2*c) (high : c*m+2 ≤ c*K+h+2*c) :
    m+1 = K ∨ m = K ∨ m = K+1 ∨ m = K+2 := by
  have le : K ≤ m+1 := by
    by_contra! hx
    have z := Nat.mul_le_mul_left c (show m+1+1 ≤ K by omega)
    rw [Nat.mul_succ, Nat.mul_succ] at z
    omega
  have ge : m ≤ K+2 := by
    by_contra! hx
    have z := Nat.mul_le_mul_left c (show K+1+1+1 ≤ m by omega)
    rw [Nat.mul_succ, Nat.mul_succ, Nat.mul_succ] at z
    omega
  omega

private theorem smallEq {L a b : ℕ} (ha : a < L) (hb : b < L)
    (eq : a ≡ b [MOD L]) : a = b := by
  change a % L = b % L at eq
  rwa [Nat.mod_eq_of_lt ha, Nat.mod_eq_of_lt hb] at eq

/-- With all cells passing, the residue forces just one genuine area. -/
theorem clean {L c K h x N b m a z r s : ℕ}
    (hc : 3 ≤ c) (hl : 4*c < L) (hh : h < c) (hx : x < c)
    (hk : K ≡ 1 [MOD L]) (half : N = c*K+h)
    (iso : 1 ≤ z) (vote : s = if z = 1 then 1 else 0)
    (size : 2*N+a = 2*(c*m)+z+r) (count : b+a = c*m+s)
    (budget : N+1 ≤ b+c+x) (pos : 1 ≤ a) (md : m ≡ a [MOD L]) :
    m = K ∧ a = 1 ∧ z+r = 1+2*h ∧ b+h+1 = N+s := by
  have is : (z = 1 ∧ s = 1) ∨ (2 ≤ z ∧ s = 0) := by split at vote <;> omega
  have alt : m+1 = K ∨ m = K ∨ m = K+1 ∨ m = K+2 := near hh (by omega) (by omega)
  have small : a+1 < L := by omega
  rcases alt with before | atK | after | later
  · have h1 : a+1 ≡ 1 [MOD L] := (md.symm.add_right 1).trans (before ▸ hk)
    have := smallEq small (by omega) h1
    omega
  · rw [atK] at md count size
    have := smallEq (by omega) (by omega) (md.symm.trans hk)
    omega
  · rw [after] at md size
    have := smallEq (by omega) (by omega) (md.symm.trans (hk.add_right 1))
    rw [Nat.mul_succ] at size
    omega
  · rw [later] at md size
    have := smallEq (by omega) (by omega) (md.symm.trans (hk.add_right 2))
    rw [show K+2 = K+1+1 by omega, Nat.mul_succ, Nat.mul_succ] at size
    omega

/-- d counts all missing votes. A wholly silent tail costs at least
c-1 and a noncorner costs at least c. Two silent corners are impossible. -/
theorem silent {c K h x N b m a z r d s : ℕ}
    (hh : h < c) (hx : x < c) (half : N = c*K+h)
    (iso : 1 ≤ z) (vote : s = if z = 1 then 1 else 0)
    (size : 2*N+a = 2*(c*m)+z+r) (count : b+a+d = c*m+s)
    (budget : N+1 ≤ b+c+x) (failed : c ≤ d ∨ (c ≤ d+1 ∧ 1 ≤ a)) :
    r+2 ≤ 2*c ∧ (2 ≤ a → d+2 < 2*c) ∧
    ((m = K ∧ h ≤ x) ∨
     (m = K+1 ∧ c ≤ h+x ∧ 2*(c-h)+1 ≤ a ∧ a ≤ x+(c-h)+1 ∧
       z+r+2*(c-h) = a ∧ N+1 ≥ b+c+(c-h))) := by
  have is : (z = 1 ∧ s = 1) ∨ (2 ≤ z ∧ s = 0) := by split at vote <;> omega
  have lo : c*K+h ≤ c*m+x := by omega
  have hi : c*m ≤ c*K+h+x := by omega
  have ge : K ≤ m := by
    by_contra! hx'
    have z' := Nat.mul_le_mul_left c (show m+1 ≤ K by omega)
    rw [Nat.mul_succ] at z'
    omega
  have le : m ≤ K+1 := by
    by_contra! hx'
    have z' := Nat.mul_le_mul_left c (show K+1+1 ≤ m by omega)
    rw [Nat.mul_succ, Nat.mul_succ] at z'
    omega
  refine ⟨by omega, by omega, ?_⟩
  rcases (show m = K ∨ m = K+1 by omega) with e | e
  · rw [e] at lo
    exact Or.inl ⟨e, by omega⟩
  · rw [e, Nat.mul_succ] at hi count size
    right
    omega

#print axioms clean
#print axioms silent
end FirstLayer
