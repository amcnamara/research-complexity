import Std

namespace ChoiceCost

-- h is least among feasible symbol widths; k is the least number
-- of blocks at that h. Use inequalities to avoid division rounding.
structure Fit (m h k : Nat) : Prop where
  width : 3 ≤ m
  pos : 0 < h
  fits : m ≤ k*h
  enough : 128*k ≤ 2^h
  blocks : ∀ j, m ≤ j*h → k ≤ j
  least : ∀ i j, 0 < i → m ≤ j*i → 128*j ≤ 2^i → h ≤ i

variable {m h k : Nat}

private theorem feasible (m : Nat) (hm : 3 ≤ m) : 128*m ≤ 2^(3*m) := by
  obtain ⟨n,rfl⟩ := Nat.le.dest hm
  induction n with
  | zero => decide
  | succ n ih =>
    rw [show 3*(3+n.succ) = 3*(3+n)+3 by omega, Nat.pow_add]
    change _ ≤ _ * 8
    omega

theorem bounds (a : Fit m h k) :
    0 < k ∧ k ≤ m ∧ h ≤ 3*m ∧ k*h ≤ 4*m ∧ 2^h < 512*k := by
  have hm := a.width
  have hh := a.pos
  have c := a.fits
  have z := a.enough
  have kp : 0 < k := by
    apply Classical.byContradiction
    intro bad
    have ek : k = 0 := by omega
    rw [ek, Nat.zero_mul] at c
    omega
  have h2 : 2 ≤ h := by
    apply Classical.byContradiction
    intro bad
    rw [show h = 1 by omega] at z
    omega
  have km := a.blocks m (Nat.le_mul_of_pos_right _ hh)
  have hm3 := a.least (3*m) m (by omega)
    (Nat.le_mul_of_pos_right _ (by omega)) (feasible m hm)
  have blocks : k*h ≤ 4*m := by
    have e : (k-1)*h + h = k*h := by
      rw [← Nat.succ_mul, Nat.succ_eq_add_one, Nat.sub_add_cancel kp]
    have lt : (k-1)*h < m := by
      apply Classical.byContradiction
      intro bad
      have := a.blocks (k-1) (by omega)
      omega
    omega
  refine ⟨kp,km,hm3,blocks,?_⟩
  have fit : m ≤ (2*k)*(h-1) := by
    rw [Nat.mul_assoc, Nat.mul_left_comm 2 k]
    exact Nat.le_trans c (Nat.mul_le_mul_left k (by omega))
  apply Classical.byContradiction
  intro bad
  have pow : 2^h = 2^(h-1)*2 := by
    rw [← Nat.pow_succ, Nat.succ_eq_add_one, Nat.sub_add_cancel hh]
  have := a.least (h-1) (2*k) (by omega) fit (by omega)
  omega

-- q groups of identical columns, then h output parities and one
-- table tree. Four gates suffice for either one XOR or one switch.
def charge (m h : Nat) := 4*m + 4*(2^h*h) + 4*2^h

theorem linear (a : Fit m h k) :
    256*h*(128*k) ≤ 131072*m ∧ charge m h ≤ 10244*m := by
  obtain ⟨_,km,_,sum,q⟩ := bounds a
  have hq := Nat.mul_le_mul_right h (Nat.le_of_lt q)
  rw [Nat.mul_assoc] at hq
  have calls : 256*h*(128*k) = 32768*(k*h) := by
    rw [Nat.mul_assoc, Nat.mul_left_comm h 128 k, Nat.mul_comm h k, ← Nat.mul_assoc]
  unfold charge
  omega


-- Union bound for q^6 choices: 64^h * (31/32)^(256h) < 1.
theorem unionBound (h : Nat) (hp : 0 < h) :
    (2^h)^6 * 31^(256*h) < (32 : Nat)^(256*h) := by
  have e : (2^h)^6 = (64 : Nat)^h := by
    rw [← Nat.pow_mul, Nat.mul_comm, Nat.pow_mul]
  rw [e, Nat.pow_mul, Nat.pow_mul, ← Nat.mul_pow]
  exact Nat.pow_lt_pow_left (by decide) (by omega)

-- The squared margin suffices for any number of distinct pairs
-- between 128*k and 384*k, including repeated first coordinates.
theorem margin (k p t : Nat) (hk : 0 < k) (hp : p ≤ 384*k)
    (ht : 128*k ≤ 3*t) :
    2*(p+1)*k ≤ (28*k)^2 ∧ 28*k < t ∧ 42*k ≤ t := by
  refine ⟨?_, by omega, by omega⟩
  have he := Nat.mul_le_mul_right k (by omega : 2*(p+1) ≤ 784*k)
  rw [Nat.pow_two, Nat.mul_assoc 28 k, Nat.mul_left_comm k 28, ← Nat.mul_assoc 28 28]
  rwa [Nat.mul_assoc 784 k] at he

-- r is the ceiling of sqrt (2*(p+1)/k). We only need its
-- minimality. The leading degree factor is outside the ceiling.
theorem originalThreshold (k p t r : Nat) (hk : 0 < k)
    (hp : p ≤ 384*k) (ht : 128*k ≤ 3*t)
    (least : ∀ b : Nat, 2*(p+1) ≤ b^2*k → r ≤ b) :
    k*r - k/2 ≤ 28*k ∧ 28*k < t := by
  have h : r ≤ 28 := least 28 (by change 2*(p+1) ≤ 784*k; omega)
  have bound := Nat.mul_le_mul_right k h
  rw [Nat.mul_comm k r]
  omega

theorem roundingControl :
    let k := 10
    let p := 3380
    let t := 427
    128*k ≤ p ∧ p ≤ 384*k ∧ 3*(t-1) < 128*k ∧ 128*k ≤ 3*t ∧
    26^2*k < 2*(p+1) ∧ 2*(p+1) ≤ 27^2*k ∧
    260^2 < 2*(p+1)*k ∧ 2*(p+1)*k ≤ 261^2 ∧
    261 < k*27-k/2 ∧ k*27-k/2 = 265 ∧ 265 ≤ 28*k ∧ 28*k < t := by
  decide

#print axioms originalThreshold
#print axioms roundingControl

#print axioms bounds
#print axioms linear
#print axioms unionBound
#print axioms margin

end ChoiceCost
