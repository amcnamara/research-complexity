import Count

/-! Parameter estimates. The pinned forecast theorem uses a fixed
window of length 2^((n+k+1)/2) at each pivot. Reserve room for it in Q. -/
namespace Revisit.Gap
open Finset
open scoped Classical
noncomputable section

variable {I V G : Type} [Fintype I] [DecidableEq I]
  {R : Records I V} {x : Table I} {n k : ℕ} {P : Paths R x n k}

structure Scale (n k r b : ℕ) : Prop where
  log : n ≤ 2^r
  base : 4*(k+r+2) ≤ b
  space : 16*b ≤ n

variable {r b : ℕ} (h : Scale n k r b)
include h

lemma room : (2*n+k+1)*2^(n-8*b) + spanSize (n+k) < 2^(n-7*b) := by
  obtain ⟨log,base,space⟩ := h
  have one := Nat.two_pow_pos r
  have small : 2*n+k+1 ≤ 2^(r+2) := by rw [pow_add]; norm_num; omega
  have a := Nat.mul_le_mul_right (2^(n-8*b)) small
  rw [← pow_add] at a
  have ab := a.trans (Nat.pow_le_pow_right (by decide)
    (show r+2+(n-8*b) ≤ n-7*b-2 by omega))
  have bb : spanSize (n+k) ≤ 2^(n-7*b-2) :=
    Nat.pow_le_pow_right (by decide) (by omega)
  rw [show n-7*b = n-7*b-2+2 by omega,pow_add]
  have := Nat.two_pow_pos (n-7*b-2)
  norm_num
  omega

variable [Fintype V] [Fintype G]

lemma rare (P : Paths R x n k)
    (small : Fintype.card V ≤ 2^k*(n*2^n)) (hard : ∀ u, (R.served u x).card < 6*n) :
    P.late.card ≤ 2^(n-b) := by
  obtain ⟨log,base,space⟩ := h
  apply Nat.le_of_mul_le_mul_right _ (Nat.two_pow_pos ((n+k+1)/2))
  refine (P.deep hard).trans ((Nat.mul_le_mul_right _ small).trans ?_)
  have six : 6*n ≤ 2^(3+r) := by rw [pow_add]; norm_num; omega
  apply (Nat.mul_le_mul (Nat.mul_le_mul_left (2^k) (Nat.mul_le_mul_right (2^n) log)) six).trans
  simp only [← pow_add]
  exact Nat.pow_le_pow_right (by decide) (by omega)

lemma cheap (R : Records I V) (x : Table I)
    (small : Fintype.card V ≤ 2^k*(n*2^n)) :
    ((many R x (2^(n-2*b))).card+2)^2 * 2^(n-6*b) ≤ 2^(n-b) := by
  obtain ⟨log,base,space⟩ := h
  have few : (many R x (2^(n-2*b))).card ≤ 2^(k+r+2*b) := by
    apply Nat.le_of_mul_le_mul_right _ (Nat.two_pow_pos (n-2*b))
    refine ((cost R x _).trans small).trans ?_
    apply (Nat.mul_le_mul_left (2^k) (Nat.mul_le_mul_right (2^n) log)).trans
    simp only [← pow_add]
    exact Nat.pow_le_pow_right (by decide) (by omega)
  have two : 2^1 ≤ 2^(k+r+2*b) := Nat.pow_le_pow_right (by decide) (by omega)
  have plus : (many R x (2^(n-2*b))).card + 2 ≤ 2^(k+r+2*b+1) := by rw [pow_succ]; omega
  rw [sq]
  apply (Nat.mul_le_mul_right _ (Nat.mul_le_mul plus plus)).trans
  simp only [← pow_add]
  exact Nat.pow_le_pow_right (by decide) (by omega)

omit h in
lemma double (b : ℕ) (hb : 4 ≤ b) : 2*b + 2 ≤ 2^b := by
  induction b, hb using Nat.le_induction with
  | base => decide
  | succ b _ ih => rw [pow_succ]; omega

theorem single (P : Paths R x n k) (S : Scan P G) (size : Fintype.card I = 2^n)
    (enough : 2^n ≤ Fintype.card G)
    (small : Fintype.card V ≤ 2^k*(n*2^n)) (hard : ∀ u, (R.served u x).card < 6*n) :
    b*(absent P S (2^(n-8*b)) (2^(n-2*b))).card ≤ 4*Fintype.card G := by
  have big := h.base
  have sp := h.space
  have main := estimate P S _ _ _ _ size (room h) _ (cheap h R x small)
  rw [show n-6*b-(n-7*b) = b by omega] at main
  have deep := rare h P small hard
  have loss := Nat.mul_le_mul_left b deep
  have cap := Nat.mul_le_mul_right (2^(n-b)) (double b (by omega))
  rw [Nat.mul_comm (2^b),Nat.pow_sub_mul_pow 2 (show b ≤ n by omega)] at cap
  rw [Nat.add_mul,Nat.mul_assoc] at cap
  rw [Nat.mul_add b] at main
  omega

#print axioms single
end
end Revisit.Gap
