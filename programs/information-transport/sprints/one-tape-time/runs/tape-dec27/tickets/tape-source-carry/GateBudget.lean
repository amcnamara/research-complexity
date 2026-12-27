import GrayRows
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-!
Numerical budget for the chunk tables and one per-change term.
f is the integer log threshold. The gate implementations are by hand.
-/
namespace CarryRows
variable {n S f g L b H : ℕ}

def bill (n g L b : ℕ) :=
  7*L*g*2^g + 2*n^2 + 5*n + 12*L*(1+n+b)

theorem sparse (hn : 8 ≤ n) (hg : 0 < g) (gf : f ≤ 3*g)
    (tables : 2^(2*g) ≤ S) (lo : 2097152*n^3 ≤ S) (chunks : L*g ≤ 2*n)
    (few : 144*n*b ≤ S*f) : bill n g L b ≤ S := by
  have lc : L ≤ 2*n := (Nat.le_mul_of_pos_right L hg).trans chunks
  have sq : (2^g)^2 ≤ S := by rw [← pow_mul,mul_comm g]; exact tables
  have tab : 56*n*2^g ≤ S := by
    have spare : 56^2*n^2 ≤ S := by
      have m := Nat.le_mul_of_pos_left (n^2) (show 0 < n by omega)
      linarith
    have diff : 0 ≤ ((56*(n:ℤ))-(2:ℤ)^g)^2 := sq_nonneg _
    have a : (56:ℤ)^2*n^2 ≤ S := by exact_mod_cast spare
    have c : ((2:ℤ)^g)^2 ≤ S := by exact_mod_cast sq
    zify
    linarith
  have base : 4*(7*L*g*2^g + 2*n^2 + 5*n + 12*L*(1+n)) ≤ 2*S := by
    have nn := Nat.le_mul_of_pos_left n (show 0 < n by omega)
    have n3 := Nat.le_mul_of_pos_left (n^2) (show 0 < n by omega)
    linarith only [Nat.mul_le_mul_right (2^g) chunks,tab,nn,n3,lo,lc,Nat.mul_le_mul_right n lc]
  have last : 24*L*b ≤ S := by
    apply Nat.le_of_mul_le_mul_right _ hg
    linarith only [few,Nat.mul_le_mul_left S gf,Nat.mul_le_mul_right b chunks]
  unfold bill
  linarith

theorem mustChange (hn : 8 ≤ n) (hg : 0 < g) (gf : f ≤ 3*g)
    (tables : 2^(2*g) ≤ S) (lo : 2097152*n^3 ≤ S) (chunks : L*g ≤ 2*n)
    (outside : S < bill n g L b) : S*f < 144*n*b :=
  lt_of_not_ge fun few => (not_lt_of_ge (sparse hn hg gf tables lo chunks few)) outside

theorem enoughFree (pos : 0 < n) (large : H ≤ 3*n*S)
    (hi : 64*n*S ≤ 2^n) (low : 1 ≤ S) :
    H < n*(H/n+1) ∧ 2*n*(H/n+2) ≤ 2^n := by
  have aux := Nat.div_mul_le_self H n
  have next : H < H / n * n + n := Nat.lt_div_mul_add pos
  constructor
  · linarith
  linarith only [aux,large,hi,Nat.le_mul_of_pos_right n low]

end CarryRows
#print axioms CarryRows.sparse
#print axioms CarryRows.mustChange
#print axioms CarryRows.enoughFree
