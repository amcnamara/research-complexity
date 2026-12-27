import Errors
import Mathlib.Tactic.Positivity

/-! Numerical choices of group width and depth. -/
namespace Critical
open Finset RareTransition

structure Params (t r q p g : ℕ) : Prop where
  range : 6 ≤ r ∧ r ≤ t
  chunk : q = r/6
  count : p = (t-1)/q + 1
  width : g = q*(q*2^q)

namespace Params
variable {t r q p g : ℕ} (P : Params t r q p g)
include P

theorem levels : 1 ≤ q ∧ 1 ≤ p ∧ p ≤ t ∧ t ≤ p*q ∧ p*r ≤ 24*t := by
  obtain ⟨⟨hr,rt⟩,rfl,rfl,rfl⟩ := P
  let q := r/6
  have qp : 0 < q := by unfold q; omega
  have qr : r ≤ 12*q := by unfold q; omega
  have qt : q ≤ t := by unfold q; omega
  have up : (t-1)/q * q ≤ t-1 := Nat.div_mul_le_self _ _
  have down := Nat.mod_add_div (t-1) q
  rw [mul_comm q] at down
  have md := Nat.mod_lt (t-1) qp
  have height : ((t-1)/q+1)*r ≤ 24*t := by
    have e := Nat.mul_le_mul_left ((t-1)/q+1) qr
    linarith only [e,up.trans (Nat.sub_le (t:ℕ) 1),qt]
  change 1 ≤ q ∧ 1 ≤ (t-1)/q+1 ∧ (t-1)/q+1 ≤ t ∧
    t ≤ ((t-1)/q+1)*q ∧ ((t-1)/q+1)*r ≤ 24*t
  rw [add_mul,one_mul]
  exact ⟨qp,Nat.succ_pos _,by have := Nat.div_le_self (t-1) q; omega, by omega,height⟩

theorem square : g^2 ≤ 2^r := by
  have inc : q ≤ 2^q := Nat.lt_two_pow_self.le
  calc
    _ = q^4 * (2^q)^2 := by rw [P.width]; ring
    _ ≤ (2^q)^4 * (2^q)^2 := Nat.mul_le_mul_right _ (Nat.pow_le_pow_left inc _)
    _ = 2^(6*q) := by rw [← pow_add,← pow_mul,mul_comm q]
    _ ≤ _ := Nat.pow_le_pow_right (by decide) (by rw [P.chunk]; omega)

theorem room :
    2*(p*g) ≤ 2^(4*t) ∧ p*g^2 ≤ t*2^r ∧ (p*g)^3 ≤ 2^(4*t)*(t*2^r) := by
  have tg : t ≤ 2^t := Nat.lt_two_pow_self.le
  have pt := P.levels.2.2.1
  have rt := P.range.2
  have ht := P.range.1
  have g₁ : g ≤ 2^r := (by nlinarith : g ≤ g^2).trans P.square
  have pair := Nat.mul_le_mul pt P.square
  have many : p*g ≤ 2^(t+r) := by
    rw [pow_add]
    exact Nat.mul_le_mul (pt.trans tg) g₁
  refine ⟨(Nat.mul_le_mul_left 2 many).trans ?_,pair,?_⟩
  · rw [← pow_succ']
    exact Nat.pow_le_pow_right (by decide) (by omega)
  calc
    _ = p * (p*g) * (p*g^2) := by ring
    _ ≤ 2^t * 2^(t+r) * (t*2^r) := Nat.mul_le_mul (Nat.mul_le_mul (pt.trans tg) many) pair
    _ ≤ _ := Nat.mul_le_mul_right _ (by
      rw [← pow_add]
      exact Nat.pow_le_pow_right (by decide) (by omega))

theorem errors {I : Type} [Fintype I] [DecidableEq I] (n : Fintype.card I = 2^(4*t))
    (x y : Word I) (ne : x ≠ y) (L : Finset (Finset I))
    (W : Finset (Equiv.Perm I)) (size : L.card ≤ p) (sz : ∀ G ∈ L, G.card ≤ g)
    (outside : ∀ σ ∈ W, (diff x y).image σ ⊆ L.biUnion id)
    (parities : ∀ σ ∈ W, ∀ G ∈ L, check G σ x = check G σ y) :
    W.card * (Fintype.card I)^2 ≤ Fintype.card (Equiv.Perm I) * (t*2^r) := by
  apply false_accept x y ne L W g _ outside parities sz
  · exact (Nat.mul_le_mul_right _ size).trans P.room.2.1
  have c : (L.biUnion id).card ≤ p*g := by
    apply card_biUnion_le.trans
    exact (sum_le_card_nsmul _ _ _ sz).trans (by simpa using Nat.mul_le_mul_right g size)
  rw [n]
  exact (Nat.pow_le_pow_left c _).trans P.room.2.2

def inventory (n c g p L : ℕ) :=
  8*g*L + 3*p*2^n + L*(2^c-1) + 6*2^c*(2^(n-c)-1) + 4*2^n + 2

theorem gates (n L : ℕ) (hn : n = 2^(4*t)) (hl : L ≤ 2^(p*g)) :
    inventory n (p*g) g p L * (1+r) ≤ 200*(2^n)*t := by
  let c := p*g
  have fit : 2*c ≤ n := hn.symm ▸ P.room.1
  have grid : 2^c * 2^c ≤ 2^n := by
    rw [← pow_add]
    exact Nat.pow_le_pow_right (by decide) (by omega)
  have gx : g ≤ 2^c := (Nat.le_mul_of_pos_left g P.levels.2.1).trans Nat.lt_two_pow_self.le
  have input := (Nat.mul_le_mul gx hl).trans grid
  have pre := (Nat.mul_le_mul hl (Nat.sub_le (2^c) 1)).trans grid
  have post : 2^c * (2^(n-c)-1) ≤ 2^n :=
    (Nat.mul_le_mul_left _ (Nat.sub_le _ 1)).trans (by
      rw [mul_comm,Nat.pow_sub_mul_pow 2 (by omega)])
  have bound : inventory n (p*g) g p L ≤ (3*p+20)*2^n := by
    unfold inventory
    change L ≤ 2^c at hl
    change L * (2^c-1) ≤ 2^n at pre
    change 8*g*L + 3*p*2^n + L*(2^c-1) + 6*2^c*(2^(n-c)-1) + 4*2^n + 2 ≤ _
    linarith only [input,pre,post,show 2 ≤ 2^n by
      exact Nat.pow_le_pow_right (i := 1) (show 0 < (2 : ℕ) by decide) (by rw [hn]; exact Nat.two_pow_pos _)]
  have price : (3*p+20)*(1+r) ≤ 200*t := by
    linarith only [P.levels.2.2.2.2,P.levels.2.2.1,P.range.1,P.range.2]
  exact (Nat.mul_le_mul_right _ bound).trans (by
    have := Nat.mul_le_mul_right (2^n) price
    linarith)

#print axioms errors
#print axioms gates
end Params
end Critical
