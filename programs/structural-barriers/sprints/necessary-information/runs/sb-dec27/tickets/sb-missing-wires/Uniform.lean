import Lower

/-! Both uniform lower bounds. Inputs to this interface are the
diagonal path hypotheses, and for the exact case the prefix hypotheses.
There is no lower cutoff on the number of scales in these statements. -/

namespace PartialRead.Paths
open Finset FullRead
open scoped Classical BigOperators
noncomputable section
variable {I V : Type} [DecidableEq I] {n L s u m c : ℕ} [Fintype I] [Fintype V]

lemma spacing (hm : 32 ≤ m) (hu : u+m = n) (hs : s+1 < 2^(u+1)) :
    32*s ≤ 2^(n-m/2) ∧ n ≤ 2^(n-m/2-6)*m := by
  constructor
  · calc
      32*s ≤ 2^5*2^(u+1) := Nat.mul_le_mul_left 32 (by omega)
      _ ≤ 2^(n-m/2) := by
        rw [← pow_add]
        exact Nat.pow_le_pow_right (by decide) (by omega)
  have hp : n-m/2-6 < 2^(n-m/2-6) := Nat.lt_two_pow_self
  exact le_trans (by omega : n ≤ 2^(n-m/2-6)*32) (Nat.mul_le_mul_left _ hm)

theorem uniform (P : Paths n L s I V)
    (hu : u+m = n) (hs : s+1 < 2^(u+1))
    (count : Fintype.card I = 2^n) (fill : 2^n ≤ L)
    (label : V → Option I) (target : ∀ x i, P.live x i → ∃ v, label v = some i)
    (good : (2:ℝ)/3 * Fintype.card I ≤ 𝔼 x, P.correct x)
    (price : 32 ≤ m → P.Prices (m/2) m c) (budget : 32 ≤ m → c ≤ n-m/2-6) :
    (1+c+m)*2^n ≤ 6003*(1+c)*Fintype.card V := by
  have base := P.linear label target good
  rw [count] at base
  have times := Nat.mul_le_mul_left (1+c) base
  by_cases hm : 32 ≤ m
  · have hi := P.size (price hm) (by have := budget hm; omega) hm rfl
      (by omega) (spacing hm hu hs).1 count fill good
    linarith only [hi,times]
  linarith only [times,Nat.mul_le_mul_right (2^n) (show m ≤ 32 by omega),
    base,Nat.zero_le (c*Fintype.card V)]

theorem public (P : Paths n L s I V)
    (hu : u+m = n) (hs : s+1 < 2^(u+1))
    (count : Fintype.card I = 2^n) (fill : 2^n ≤ L)
    (label : V → Option I) (target : ∀ x i, P.live x i → ∃ v, label v = some i)
    (good : (2:ℝ)/3 * Fintype.card I ≤ 𝔼 x, P.correct x)
    (enough : n ≤ 2^c*max 1 m) (least : ∀ j, n ≤ 2^j*max 1 m → c ≤ j) :
    (1+c+m)*2^n ≤ 6003*(1+c)*Fintype.card V := by
  refine P.uniform hu hs count fill label target good (fun h => P.publicPrices _ _ _ ?_) ?_
  · rwa [max_eq_right (by omega : 1 ≤ m)] at enough
  intro h
  apply least
  rw [max_eq_right (by omega : 1 ≤ m)]
  exact (spacing h hu hs).2

theorem deterministic (P : Paths n L s (Addr n) V)
    (hu : u+m = n) (hs : s+1 < 2^(u+1)) (fill : 2^n ≤ L)
    (label : V → Option (Addr n)) (target : ∀ x i, P.live x i → ∃ v, label v = some i)
    (correctly : ∀ x i, x i = P.answer x i) (B : P.Prefixes) :
    (1+m)*2^n ≤ 6003*Fintype.card V := by
  have count : Fintype.card (Addr n) = 2^n := by simp [Addr,Fintype.card_fun]
  have good : (2:ℝ)/3 * Fintype.card (Addr n) ≤ 𝔼 x, P.correct x := by
    have eq (x) : P.correct x = Fintype.card (Addr n) := by
      unfold correct
      rw [sum_congr rfl (g := fun _ => (1:ℝ)) (fun i _ => if_pos (correctly x i))]
      simp
    simp only [eq,Fintype.expect_const]
    linarith [Nat.cast_nonneg (α := ℝ) (Fintype.card (Addr n))]
  simpa using P.uniform (c := 0) hu hs count fill label target good
    (fun _ => P.exactPrices B (by omega)) (fun _ => Nat.zero_le _)

#print axioms public
#print axioms deterministic
end
end PartialRead.Paths
