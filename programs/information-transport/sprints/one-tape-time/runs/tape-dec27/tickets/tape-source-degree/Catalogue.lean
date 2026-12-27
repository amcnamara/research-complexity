import Initials
import Mathlib.Tactic.Ring

/-!
B is the number of multilinear monomials. The wiring of their common
products and the lane selector is by hand. The bill includes NOT gates.
-/
namespace DegreeRows
open Finset

def gates (n p d k : ℕ) := (4*n+1)*dim d k + 2*n*p + 2*n

theorem dimFirst (d : ℕ) : dim d 1 = 1+d := by
  simp [dim,sum_range_succ]

theorem dimUpper (d : ℕ) : dim d 2 ≤ (d+1)^2 := by
  induction d with
  | zero => simp [dim,sum_range_succ']
  | succ d ih =>
    rw [pascal d 1,dimFirst]
    norm_num
    linarith

variable {p d k n S H : ℕ}

theorem bill (hn : 0 < n) (hp : p ≤ d) (hk : 1 ≤ k) :
    gates n p d k ≤ 7*n*dim d k := by
  have low : p+1 ≤ dim d k := by
    apply le_trans _ (show dim d 1 ≤ dim d k from
      sum_le_sum_of_subset (range_mono (by omega)))
    rw [dimFirst]
    omega
  unfold gates
  linarith only [Nat.mul_le_mul_left n low,Nat.le_mul_of_pos_left (dim d k) hn]

theorem degreeTwo (hn : 0 < n) (hp : p ≤ d) (hd : d < n) :
    gates n p d 2 ≤ 2097152*n^3 := by
  have bound : dim d 2 ≤ n^2 := (dimUpper d).trans (Nat.pow_le_pow_left hd 2)
  linarith only [bill (k := 2) hn hp (by decide),Nat.mul_le_mul_left n bound,
    Nat.zero_le (n^3)]

theorem tooMany {K r : ℕ} (hn : 0 < n) (rk : r ≤ K)
    (hS : S < 64*n^2*(r+1)) (log : K < 2^(k+1))
    (price : H ≤ 3*n*S) (mass : 768*n^2*2^k ≤ dim d k) :
    H < n*dim d k := by
  rw [pow_succ] at log
  have cap : 3*S < dim d k := by
    have size : r+1 ≤ 4*2^k := by omega
    linarith only [hS,Nat.mul_le_mul_left (n^2) size,mass]
  linarith only [price,Nat.mul_lt_mul_of_pos_left cap hn]

end DegreeRows
#print axioms DegreeRows.dimFirst
#print axioms DegreeRows.dimUpper
#print axioms DegreeRows.bill
#print axioms DegreeRows.degreeTwo
#print axioms DegreeRows.tooMany
