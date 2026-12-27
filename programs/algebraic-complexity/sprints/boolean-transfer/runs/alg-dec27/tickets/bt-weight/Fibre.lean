import Mathlib.NumberTheory.Padics.PadicVal.Basic
import Mathlib.Tactic.Ring
open Nat Finset
namespace WeightBit

/- Factorials for the first nonzero contribution to the joint count.
The list holds the smaller block sizes, largest first. -/
def places : List ℕ → Prop
  | [] => True
  | d :: ds => (∃ i : ℕ, d = 2 ^ i) ∧ ds.sum < d ∧ places ds

def denom : List ℕ → ℕ
  | [] => 1
  | d :: ds => d.factorial * denom ds

private theorem denom_ne (ds : List ℕ) : denom ds ≠ 0 := by
  induction ds with
  | nil => exact one_ne_zero
  | cons d ds ih => exact mul_ne_zero (factorial_ne_zero d) ih

private def v (t : ℕ) := padicValNat 2 t.factorial

private theorem step (m r : ℕ) (hr : r < 2) :
    v (2*m + r) = v m + m := by
  unfold v
  rw [padicValNat_factorial_mul_add m hr, padicValNat_factorial_mul]

private theorem blocks (s q a : ℕ) (ha : a < 2 ^ s) :
    v (2 ^ s * q + a) = q * v (2 ^ s) + v q + v a := by
  induction s generalizing a with
  | zero =>
    have he : a = 0 := by rw [pow_zero] at ha; omega
    simp [he, v]
  | succ s ih =>
    rw [pow_succ, ← Nat.div_lt_iff_lt_mul (by decide : 0 < 2)] at ha
    have hm := Nat.mod_lt a (by decide : 0 < 2)
    have h1 := step (2 ^ s * q + a/2) (a%2) hm
    have h2 := step (a/2) (a%2) hm
    have h3 := step (2^s) 0 (by decide)
    rw [Nat.div_add_mod] at h2
    rw [add_zero, mul_comm 2, ← pow_succ] at h3
    rw [mul_add, add_assoc, Nat.div_add_mod,
        ← mul_assoc, mul_comm 2, ← pow_succ, ih (a/2) ha] at h1
    rw [h1, h2, h3]
    ring

private theorem tail (ds : List ℕ) (h : places ds) :
    v ds.sum = padicValNat 2 (denom ds) := by
  induction ds with
  | nil => simp [v, denom]
  | cons d ds ih =>
    obtain ⟨⟨i,rfl⟩, ht, hd⟩ := h
    have hx := blocks i 1 ds.sum ht
    simp only [mul_one, one_mul, v, factorial_one, padicValNat.one, add_zero] at hx
    rw [List.sum_cons, denom, padicValNat.mul (factorial_ne_zero _) (denom_ne _), ← ih hd]
    exact hx

/-- Given the factorial count of partitions, it is odd. The q! factor
is included because the q largest blocks are unordered. -/
theorem partitions_odd (s q c : ℕ) (ds : List ℕ) (hd : places ds)
    (ha : ds.sum < 2 ^ s)
    (hc : c * ((2 ^ s).factorial ^ q * q.factorial * denom ds) =
      (2 ^ s * q + ds.sum).factorial) : ¬ 2 ∣ c := by
  have hn : c ≠ 0 := by
    intro hz
    rw [hz, zero_mul] at hc
    exact factorial_ne_zero _ hc.symm
  have hp : (2 ^ s).factorial ^ q ≠ 0 := pow_ne_zero _ (factorial_ne_zero _)
  have hf := factorial_ne_zero q
  have hm := denom_ne ds
  have hv := blocks s q ds.sum ha
  rw [tail _ hd] at hv
  unfold v at hv
  rw [← hc, padicValNat.mul hn (mul_ne_zero (mul_ne_zero hp hf) hm),
      padicValNat.mul (mul_ne_zero hp hf) hm, padicValNat.mul hp hf,
      padicValNat.pow q (factorial_ne_zero _)] at hv
  have hz : padicValNat 2 c = 0 := by omega
  simpa [hn] using (padicValNat.eq_zero_iff.mp hz)

/-- A summand of the integer XOR expansion has b extra choices and
m variables missing. Here t is one less than the number of large blocks. -/
private theorem contribution (t b m : ℕ) (h : 2*(t-b) ≤ m) :
    (2 : ℤ) ^ (t+1) ∣ (-2 : ℤ) ^ b * 2 ^ m -
        if b = t ∧ m = 0 then (-2 : ℤ) ^ t else 0 := by
  split
  · next he => simp [he.1, he.2]
  · next he =>
    rw [sub_zero, neg_pow, mul_assoc, ← pow_add]
    exact dvd_mul_of_dvd_right (pow_dvd_pow _ (by omega : t+1 ≤ b+m)) _

private theorem leading (c t : ℕ) (h : ¬ 2 ∣ c) :
    ¬ (2 : ℤ) ^ (t+1) ∣ (c : ℤ) * (-2 : ℤ) ^ t := by
  intro hd
  have hmul := dvd_mul_of_dvd_right hd ((-1 : ℤ)^t)
  rw [← mul_assoc, mul_comm ((-1 : ℤ)^t), mul_assoc, ← mul_pow] at hmul
  norm_num at hmul
  rw [pow_succ, mul_comm ((2 : ℤ)^t), mul_dvd_mul_iff_right (pow_ne_zero _ (by decide : (2 : ℤ) ≠ 0))] at hmul
  exact h (Int.natCast_dvd_natCast.mp hmul)

/-- From the expansion, its support bound, the partition enumeration and
the circuit divisibility, obtain the gate price. Here b is the number of
chosen monomials beyond one per output, m counts missing names, and r
includes the large output. -/
theorem joint_bound {ι : Type*} (W : Finset ι) (b m : ι → ℕ) (s q r g : ℕ)
    (ds : List ℕ) (hd : places ds) (ha : ds.sum < 2 ^ s) (hq : 0 < q)
    (hs : ∀ i ∈ W, 2 * (q - 1 - b i) ≤ m i)
    (hc : (W.filter (fun i => b i = q-1 ∧ m i = 0)).card *
      ((2 ^ s).factorial ^ q * q.factorial * denom ds) =
        (2 ^ s * q + ds.sum).factorial)
    (hdiv : (2 : ℤ) ^ (2 ^ s * q + ds.sum - g - r) ∣
      ∑ i ∈ W, (-2 : ℤ) ^ b i * 2 ^ m i) :
    2 ^ s * q + ds.sum + 1 ≤ g + r + q := by
  by_contra h
  have he : (2 : ℤ) ^ (q-1+1) ∣
      (∑ i ∈ W, (-2 : ℤ) ^ b i * 2 ^ m i) -
       ∑ i ∈ W, if b i = q-1 ∧ m i = 0 then (-2 : ℤ) ^ (q-1) else 0 := by
    rw [← sum_sub_distrib]
    exact Finset.dvd_sum (fun i hi => contribution _ _ _ (hs i hi))
  have hj := (dvd_iff_dvd_of_dvd_sub he).mp
      (dvd_trans (pow_dvd_pow _ (by omega)) hdiv)
  rw [← sum_filter, sum_const, nsmul_eq_mul] at hj
  exact leading _ _ (partitions_odd s q _ ds hd ha hc) hj

/-- Use the two hand-supplied counts of the fibre. U lists its nonempty
affine cells of dimensions d, W the choices in the integer expansion.
The union of the names in choice i has size u i. -/
theorem fibre_bound {ι κ : Type*} (W : Finset ι) (b u : ι → ℕ)
    (U : Finset κ) (d : κ → ℕ) (s q r g n : ℕ) (ds : List ℕ)
    (hk : 2 ≤ 2 ^ s) (hn : n = 2 ^ s * q + ds.sum) (hq : 0 < q)
    (hd : places ds) (ha : ds.sum < 2 ^ s)
    (hs : ∀ i ∈ W, u i ≤ 2 ^ s + ds.sum + 2 ^ s * b i ∧ u i ≤ n)
    (hc : (W.filter (fun i => b i = q-1 ∧ u i = n)).card *
      ((2 ^ s).factorial ^ q * q.factorial * denom ds) = n.factorial)
    (hdim : ∀ j ∈ U, n ≤ g + r + d j)
    (heq : (∑ j ∈ U, (2 : ℤ) ^ d j) =
      ∑ i ∈ W, (-2 : ℤ) ^ b i * 2 ^ (n - u i)) :
    n + 1 ≤ g + r + q := by
  subst n
  apply joint_bound W b (fun i => 2 ^ s * q + ds.sum - u i) s q r g ds hd ha hq
  · intro i hi
    have hu := (hs i hi).1
    apply le_trans (Nat.mul_le_mul_right _ hk)
    rw [Nat.mul_sub_left_distrib, Nat.mul_sub_left_distrib, mul_one]
    omega
  · convert hc using 3
    ext i
    simp only [mem_filter]
    have hu := hs i
    constructor
    · rintro ⟨hi,hb,hz⟩
      have := (hu hi).2
      exact ⟨hi,hb,by omega⟩
    · rintro ⟨hi,hb,hz⟩
      exact ⟨hi,hb,by omega⟩
  · rw [← heq]
    apply Finset.dvd_sum
    intro j hj
    have := hdim j hj
    exact pow_dvd_pow _ (by omega)

#print axioms partitions_odd
#print axioms joint_bound
#print axioms fibre_bound
end WeightBit
