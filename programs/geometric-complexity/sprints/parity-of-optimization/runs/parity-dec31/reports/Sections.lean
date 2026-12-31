import Mathlib.Topology.Basic
import Mathlib.Topology.Continuous
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Rat.Lemmas
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/- Local facts for the paired sections and the common padding test. -/
namespace Sections

theorem adjacent {R : Type} [Field R] [LinearOrder R] [IsStrictOrderedRing R]
    (u v t k : R) : u + k*t = v + (k+1)*t ↔ u-v = t := by
  constructor <;> intro h <;> linarith

theorem peak {R : Type} [Field R] [LinearOrder R] [IsStrictOrderedRing R]
    (a b c p q : R) (h : a = b) (hr : 0 < q)
    (hs : p + q = 1) (hc : p * a + q * c ≤ b) : c ≤ a := by
  have hx : p*a + q*a = a := by rw [← add_mul, hs, one_mul]
  exact le_of_mul_le_mul_left (by linarith : q*c ≤ q*a) hr

theorem center (m b : ℤ) (hb : 2*(b+1) = m*(m-1)) :
    m*(2*m-1) + b*(-2) + (-2) = m*m := by linarith

theorem paired (m b : ℤ) (hm : 0 < m) :
    m*(-1)+b*0 < m ∧ m*1+b*0 = m := by constructor <;> linarith

theorem discarded (m b z L : ℚ) (hm : 1 ≤ m) (hb : 0 ≤ b)
    (hz : z ≤ 2) (hL : 2*b < L) : m*(-L)+b*z < 0 := by
  have hp : 0 < L := by linarith
  have h := mul_le_mul_of_nonneg_left hz hb
  have h' := mul_le_mul_of_nonneg_right hm hp.le
  linarith

theorem switch (e : ℚ) (he : 0 < e) :
    1-e < 1 ∧ 1 < 1+e ∧ (0 : ℚ) < 1 := by
  exact ⟨by linarith, by linarith, by norm_num⟩

/-- The least significant bit differs or cancels from both codes. -/
theorem digit (x y a b : ℤ) (ha : 0 ≤ a) (ha' : a ≤ 1)
    (hb : 0 ≤ b) (hb' : b ≤ 1) (he : 2*x+a = 2*y+b) :
    x=y ∧ a=b := by omega

theorem separate {R : Type} [Field R] [LinearOrder R] [IsStrictOrderedRing R]
    (u v scale width x y : R) (hs : 0 < scale) (hw : width < scale)
    (hu : u+1 ≤ v) (hx : x ≤ scale*u + width) (hy : scale*v ≤ y) :
    x < y := by
  have h := mul_le_mul_of_nonneg_left hu hs.le
  linarith

theorem budget (s e : ℕ) (h : 0 < e) :
    s*2^s + e < 2^(2*s+e+1) := by
  have hs : s < 2^s := Nat.lt_two_pow_self
  have he : e < 2^e := Nat.lt_two_pow_self
  rw [pow_succ, pow_add, two_mul s, pow_add]
  have ha : s*2^s < 2^s*2^s := Nat.mul_lt_mul_of_pos_right hs (by positivity)
  have hb : 1 ≤ 2^s*2^s := Nat.succ_le_of_lt (by positivity)
  have hc : 1 ≤ 2^e := by omega
  have hd := Nat.mul_le_mul_right (2^e) hb
  have hf := Nat.mul_le_mul_left (2^s*2^s) hc
  omega

/-- Two after-the-price degree sums cannot mask different codes. -/
theorem tags (A c d u v : ℕ) (hc : 0 < c) (hca : c < A) (hda : d < A)
    (eq : c*(1+A*u) = d*(1+A*v)) : u = v := by
  have hl : c*(1+A*u) = c + A*(c*u) := by ring
  have hr : d*(1+A*v) = d + A*(d*v) := by ring
  have hm := congrArg (fun t => t % A) eq
  dsimp only at hm
  rw [hl, hr, Nat.add_mul_mod_self_left, Nat.add_mul_mod_self_left,
    Nat.mod_eq_of_lt hca, Nat.mod_eq_of_lt hda] at hm
  subst d
  have hx := Nat.eq_of_mul_eq_mul_left hc eq
  exact Nat.eq_of_mul_eq_mul_left (lt_trans hc hca) (Nat.add_left_cancel hx)

theorem lift (x y a b : ℤ) :
    max ((x+a)+b) ((y+b)+a) = max x y + (a+b) := by
  rw [add_assoc x, add_assoc y, add_comm b a, max_add_add_right]

/-- All the patches meet at one limit. Disjoint closed height ranges
force distinct continuous witnesses there, even if choices vary by price. -/
theorem patches {X Y I J : Type} [TopologicalSpace X] [TopologicalSpace Y]
    [Fintype I] [Fintype J] (x : X) (a : I → Set X) (b : I → Set Y)
    (f : J → X → Y) (cf : ∀ j, Continuous (f j))
    (lim : ∀ i, x ∈ closure (a i)) (cl : ∀ i, IsClosed (b i))
    (diff : ∀ i k y, y ∈ b i → y ∈ b k → i = k)
    (hits : ∀ i z, z ∈ a i → ∃ j, f j z ∈ b i) :
    Fintype.card I ≤ Fintype.card J := by
  have atx (i : I) : ∃ j, f j x ∈ b i := by
    have sub : a i ⊆ ⋃ j, (f j) ⁻¹' (b i) := by
      intro z hz
      obtain ⟨j,hj⟩ := hits i z hz
      exact Set.mem_iUnion.mpr ⟨j,hj⟩
    have closed := isClosed_iUnion_of_finite (fun j => (cl i).preimage (cf j))
    exact Set.mem_iUnion.mp (closure_minimal sub closed (lim i))
  choose g hg using atx
  apply Fintype.card_le_of_injective g
  intro i k h
  apply diff i k _ (hg i)
  rw [h]
  exact hg k

#print axioms tags
#print axioms lift
#print axioms patches
#print axioms adjacent
#print axioms peak
#print axioms center
#print axioms paired
#print axioms discarded
#print axioms switch
#print axioms digit
#print axioms separate
#print axioms budget
end Sections
