import Mathlib.Tactic

namespace WidthReview

/-- For two independent nonzero words, multiply the two counts of words
with the required zero prefix and suffix, then clear the denominators. -/
theorem mixedCount {q h : ℕ} (hh : h ≤ q) :
    (2^h-1)*(2^(q-h)-1)*2^q ≤ (2^q-1)^2 := by
  have byPair (x y : ℕ) : (2^x-1)*2^y ≤ 2^(x+y)-1 := by
    rw [Nat.sub_mul, one_mul, ← pow_add]
    have : 0 < 2^y := by positivity
    omega
  have a := byPair h (q-h)
  have b := byPair (q-h) h
  rw [Nat.add_sub_of_le hh] at a
  rw [Nat.sub_add_cancel hh] at b
  have eq : (2:ℕ)^q = 2^(q-h)*2^h := by rw [← pow_add, Nat.sub_add_cancel hh]
  calc
    _ = (2^h-1)*2^(q-h)*((2^(q-h)-1)*2^h) := by
      conv => lhs; rhs; rw [eq]
      ring
    _ ≤ _ := by rw [sq]; exact Nat.mul_le_mul a b

theorem slack (a : ℕ) (ha : 4 ≤ a) :
    4*a ≤ 2^(Nat.clog 2 (4*a)) ∧ Nat.clog 2 (4*a) ≤ a := by
  have large : 4*a ≤ 2^a := by
    induction a, ha using Nat.le_induction with
    | base => decide
    | succ n hn ih =>
      rw [pow_succ]
      omega
  exact ⟨Nat.le_pow_clog (by decide) _, (Nat.le_pow_iff_clog_le (by decide)).mp large⟩

/-- With t the dimension of the common difference space and a the
unextended length, q times 2^t times the per-word bound is at most 1/256. -/
theorem routeFraction {t a : ℕ} (bound : t+7 ≤ a) :
    let q := a + Nat.clog 2 (4*a)
    256*q*2^t ≤ 2^q := by
  obtain ⟨pow,log⟩ := slack a (by omega)
  dsimp
  calc
    _ ≤ 128*(4*a)*2^t := Nat.mul_le_mul_right _ (by omega)
    _ = (2:ℕ)^(t+7)*(4*a) := by rw [pow_add]; ring
    _ ≤ 2^a*2^(Nat.clog 2 (4*a)) :=
      Nat.mul_le_mul (Nat.pow_le_pow_right (by decide) bound) pow
    _ = _ := (pow_add _ _ _).symm

def width (n k : ℕ) := 1 + n / 2^k
def leaves (n k : ℕ) := 1 + n / width n k

theorem allBudgets (n k : ℕ) :
    1 ≤ width n k ∧ width n k ≤ n+1 ∧
    leaves n k ≤ n+1 ∧ Nat.clog 2 (leaves n k) ≤ k := by
  have h : 0 < (2:ℕ)^k := by positivity
  have w : 0 < width n k := Nat.add_pos_left (by decide : 0 < 1) _
  have lt : n / 2^k < width n k := by unfold width; omega
  have lt' : n < width n k * 2^k := (Nat.div_lt_iff_lt_mul h).mp lt
  rw [mul_comm] at lt'
  have : n / width n k < 2^k := (Nat.div_lt_iff_lt_mul w).mpr lt'
  have d := Nat.div_le_self n (2^k)
  have e := Nat.div_le_self n (width n k)
  refine ⟨w, ?_, ?_, (Nat.le_pow_iff_clog_le (by decide)).mp ?_⟩
  · unfold width
    omega
  · unfold leaves
    omega
  · unfold leaves
    omega

theorem boundaries (n k : ℕ) (high : n < 2^k) :
    width n 0 = n+1 ∧ leaves n 0 = 1 ∧
    width n k = 1 ∧ leaves n k = n+1 := by
  have low : width n 0 = n+1 := by simp [width,add_comm]
  have top : width n k = 1 := by simp [width,Nat.div_eq_of_lt high]
  simp [leaves,low,top,Nat.div_eq_of_lt (Nat.lt_succ_self n),add_comm]

#print axioms mixedCount
#print axioms slack
#print axioms routeFraction
#print axioms allBudgets
#print axioms boundaries
end WidthReview
