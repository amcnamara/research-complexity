import GateBudget

/-!
Dyadic thresholds for the period converse and the independent common
labels. The logarithmic choices and orbit restrictions are by hand.
-/
namespace CarryCuts
variable {d p a n e H S B : ℕ}

theorem perSegment (hn : 256 ≤ n) (pad : 16*p ≤ n) (dim : d+p=n)
    (low : 5 ≤ a) (high : 4*a ≤ n) :
    let e := a*(d-a) - (3*n+3)
    e+(3*n+3) = a*(d-a) ∧ n ≤ e ∧ a*n ≤ 6*e ∧ (a=5 → 3*n ≤ 2*e) := by
  have wide : 11*n ≤ 16*(d-a) := by omega
  by_cases small : a=5
  · subst a
    dsimp
    omega
  have lb : 6*n ≤ a*n := Nat.mul_le_mul_right n (by omega)
  have mid : 11*(a*n) ≤ 16*(a*(d-a)) := by
    linarith only [Nat.mul_le_mul_left a wide]
  dsimp
  omega

theorem capacity (lo : 0 < H) (high : H+1 ≤ 3*n*S) (window : 64*n*S ≤ 2^n)
    (room : n * 2^a * B = 2^n) (low : 5 ≤ a)
    (choice : a=5 ∨ 2^(4*a)*H ≤ 2^n) (budget : n ≤ e) (base : a=5 → 3*n ≤ 2*e) :
    H < B*e := by
  rcases choice with eq|h
  · have cost := Nat.mul_le_mul_left B (base eq)
    subst a
    norm_num at room
    linarith
  have extra := Nat.mul_lt_mul_of_pos_right
    (Nat.pow_lt_pow_right (by decide : 1 < 2) (by omega : a < 4*a)) lo
  have total : 2^a * H < 2^a * (B*n) := by linarith only [extra,h,room]
  exact lt_of_lt_of_le (lt_of_mul_lt_mul_left total (Nat.zero_le _)) (Nat.mul_le_mul_left B budget)

theorem howMany (he : 0 < e) (fits : H < B*e) (budget : a*n ≤ 6*e)
    (spare : a*n ≤ H) :
    let r := H/e+1
    r ≤ B ∧ r*n*a ≤ 7*H ∧ 2*2^H ≤ ((2:ℕ)^e)^r := by
  have low : H < H/e*e+e := Nat.lt_div_mul_add he
  refine ⟨Nat.succ_le_of_lt ((Nat.div_lt_iff_lt_mul he).mpr fits),?_,?_⟩
  · dsimp
    linarith only [Nat.mul_le_mul_left (H/e) budget,spare,Nat.div_mul_le_self H e]
  rw [← pow_mul, mul_comm 2, ← pow_succ]
  apply Nat.pow_le_pow_right (by decide)
  dsimp
  linarith

theorem fiberPrice {r : ℕ} (bound : r ≤ 2^n) :
    4 * (r * ((2:ℕ)^n)^2 * 2^e) < 2^(e+(3*n+3)) := by
  rw [show e+(3*n+3) = n+n*2+e+3 by omega,pow_add,pow_add (m := n+n*2),
    pow_add (m := n),pow_mul]
  have up := Nat.mul_le_mul_right (((2:ℕ)^n)^2 * 2^e) bound
  have pos : 0 < ((2:ℕ)^n) * ((2^n)^2 * 2^e) := by positivity
  linarith only [up,pos]

theorem repetitions {m b z : ℕ} (hm : m+2 < n) (outside : z < 288*n*b) :
    let k := (n-1)/(m+2)
    k*(m+2) < n ∧ z < 1152*(m+2)*(k*b) := by
  let k := (n-1)/(m+2)
  have hk : 1 ≤ k := (Nat.le_div_iff_mul_le (by omega : 0 < m+2)).mpr (by omega)
  have cap : k*(m+2) ≤ n-1 := Nat.div_mul_le_self _ _
  have lo : n-1 < k*(m+2)+(m+2) := Nat.lt_div_mul_add (by omega)
  have many : n ≤ 4*(m+2)*k := by
    have step : n ≤ k*(m+2)+(m+2) := by omega
    linarith only [step,Nat.mul_le_mul_right (m+2) hk]
  refine ⟨lt_of_le_of_lt cap (by omega),?_⟩
  change z < 1152*(m+2)*(k*b)
  linarith only [outside,Nat.mul_le_mul_right b many]

end CarryCuts
#print axioms CarryCuts.perSegment
#print axioms CarryCuts.capacity
#print axioms CarryCuts.howMany
#print axioms CarryCuts.fiberPrice
#print axioms CarryCuts.repetitions
