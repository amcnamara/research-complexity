import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.Pi
import Mathlib.Tactic.Linarith

/-! A finite counting check for the review of logic-syntax-rate.
For integer scores on a Boolean cube, raising every coordinate separately
by at least one forces a small proportion in a fixed interval. The proof
sums clipped edge increments and uses the second moment of the sign sum.
All sums and the final bound are integral. -/

namespace RateCheck
open Finset

abbrev Cube (n : ℕ) := Fin n → Bool
variable {n : ℕ}

def flip (i : Fin n) (x : Cube n) : Cube n :=
  fun j => if j = i then !(x j) else x j

def signAt (i : Fin n) (x : Cube n) : ℤ := if x i then 1 else -1

def balance (x : Cube n) : ℤ := ∑ i, signAt i x

theorem twice (i : Fin n) : Function.Involutive (flip i) := by
  intro x
  funext j
  by_cases h : j = i <;> simp [flip, h]

private theorem opposite (i : Fin n) (x : Cube n) :
    signAt i (flip i x) = -signAt i x := by
  cases h : x i <;> simp [signAt, flip, h]

private theorem paired (i : Fin n) (g : Cube n → ℤ) :
    ∑ x, signAt i x * (g x - g (flip i x)) =
      2 * ∑ x, signAt i x * g x := by
  have reindex : (∑ x, signAt i (flip i x) * g (flip i x)) =
      ∑ x, signAt i x * g x :=
    Equiv.sum_comp ((twice i).toPerm (flip i)) (fun x => signAt i x * g x)
  simp only [opposite, neg_mul, sum_neg_distrib] at reindex
  simp only [mul_sub, sum_sub_distrib]
  omega

theorem edgeSum (g : Cube n → ℤ) :
    (∑ x, ∑ i, signAt i x * (g x - g (flip i x))) =
      2 * ∑ x, balance x * g x := by
  rw [sum_comm]
  simp_rw [paired, balance, sum_mul]
  rw [← Finset.mul_sum, sum_comm]

private theorem unitEdge (x : Cube n) (i : Fin n) :
    signAt i x * (balance x - balance (flip i x)) = 2 := by
  have delta (j : Fin n) : signAt j x - signAt j (flip i x) =
      if j = i then 2 * signAt i x else 0 := by
    by_cases h : j = i
    · subst j
      rw [opposite, if_pos rfl]
      omega
    · simp [signAt, flip, h]
  unfold balance
  rw [← sum_sub_distrib]
  simp_rw [delta]
  rw [sum_ite_eq', if_pos (mem_univ i)]
  cases h : x i <;> simp [signAt, h]

theorem secondMoment :
    ∑ x : Cube n, balance x ^ 2 = (n : ℤ) * Fintype.card (Cube n) := by
  have h := edgeSum (@balance n)
  simp only [unitEdge, sum_const, card_univ, Fintype.card_fin, nsmul_eq_mul] at h
  simp only [pow_two]
  linarith

def Rises (f : Cube n → ℤ) : Prop :=
  ∀ i x, x i = false → f x < f (flip i x)

def band (f : Cube n → ℤ) (w : ℤ) : Finset (Cube n) :=
  univ.filter (fun x => -w ≤ f x ∧ f x ≤ w)

def clip (w z : ℤ) : ℤ := min (w + 1) (max (-w - 1) z)

variable {f : Cube n → ℤ} {w : ℤ}

private theorem pays (hf : Rises f) (w : ℤ) (x : Cube n) (i : Fin n) :
    (if -w ≤ f x ∧ f x ≤ w then (1 : ℤ) else 0) ≤
      signAt i x * (clip w (f x) - clip w (f (flip i x))) := by
  cases h : x i with
  | false =>
    have := hf i x h
    simp [signAt, h, clip]
    split <;> omega
  | true =>
    have lt := hf i (flip i x) (by simp [flip, h])
    rw [twice i x] at lt
    simp [signAt, h, clip]
    split <;> omega

theorem incidence (hf : Rises f) (w : ℤ) :
    (n : ℤ) * (band f w).card ≤ 2 * ∑ x, balance x * clip w (f x) := by
  have h := edgeSum (fun x => clip w (f x))
  refine le_trans ?_ h.le
  have bound := sum_le_sum (s := univ) (fun x _ =>
    sum_le_sum (s := univ) (fun i _ => pays hf w x i))
  simp only [sum_const, card_univ, Fintype.card_fin, nsmul_eq_mul] at bound
  rw [← Finset.mul_sum, sum_boole] at bound
  exact bound

/-- The fraction of vertices in [-w,w] is at most 2(w+1)/sqrt(n)
for positive dimension. The score may be a maximum of many paths. -/
theorem thin (hf : Rises f) (hw : 0 ≤ w) (hn : 0 < n) :
    (n : ℤ) * ((band f w).card : ℤ)^2 ≤
      4 * ((w+1) * Fintype.card (Cube n))^2 := by
  have h := incidence hf w
  have hn' : (0 : ℤ) < n := by omega
  have a : (0 : ℤ) ≤ (n : ℤ) * (band f w).card :=
    mul_nonneg hn'.le (by omega)
  have sq := sq_le_sq' (by omega : -(2 * ∑ x, balance x * clip w (f x)) ≤
    (n : ℤ) * (band f w).card) h
  have cs := sum_mul_sq_le_sq_mul_sq univ balance (fun x => clip w (f x))
  rw [secondMoment] at cs
  have b : ∑ x, (clip w (f x)) ^ 2 ≤ (Fintype.card (Cube n) : ℤ) * (w+1)^2 := by
    have bound := sum_le_sum (s := univ) (fun x _ =>
      sq_le_sq' (a := clip w (f x)) (b := w+1) (by unfold clip; omega) (by unfold clip; omega))
    simpa only [sum_const, card_univ, nsmul_eq_mul] using bound
  have c := cs.trans (mul_le_mul_of_nonneg_left b (mul_nonneg hn'.le (by omega)))
  apply le_of_mul_le_mul_left _ hn'
  linarith only [sq, c]

#print axioms edgeSum
#print axioms secondMoment
#print axioms incidence
#print axioms thin

end RateCheck
