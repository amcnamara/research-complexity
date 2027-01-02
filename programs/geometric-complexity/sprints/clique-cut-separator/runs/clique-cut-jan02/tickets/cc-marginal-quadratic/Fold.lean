import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SharedSquare

def Bit (u : ℝ) := u = 0 ∨ u = 1

def Binary : List ℝ → Prop
  | [] => True
  | v :: bs => Bit v ∧ Binary bs

def value : List ℝ → ℝ
  | [] => 0
  | v :: bs => 2^bs.length * v + value bs

def Side (bs : List ℝ) (u x : ℝ) :=
  (u = 0 ∧ x = value bs) ∨ (u = 1 ∧ x = 2^bs.length-1-value bs)

/-- Every variable in this chain is real. Each absolute value costs two rows. -/
def Chain : List ℝ → ℝ → ℝ → ℝ → Prop
  | [], _, x, y => x = 0 ∧ y = 0
  | v :: bs, u, x, y =>
    ∃ t : ℝ, |u-v| ≤ x-t ∧ |u+v-1| ≤ 2^(bs.length+1)-1-x-t ∧
      Chain bs v t (y-(2^(bs.length+1)-1)*(x-t))

theorem lower (bs : List ℝ) (u x y : ℝ) (hc : Chain bs u x y) : x^2 ≤ y := by
  induction bs generalizing u x y with
  | nil =>
    obtain ⟨rfl, rfl⟩ := hc
    simp
  | cons v bs ih =>
    obtain ⟨t, h1, h2, ht⟩ := hc
    have hp := mul_nonneg ((abs_nonneg _).trans h1) ((abs_nonneg _).trans h2)
    linarith [ih v t _ ht]

theorem force (bs : List ℝ) (u x y : ℝ) (hu : Bit u) (hc : Chain bs u x y)
    (hy : y ≤ x^2) : Binary bs ∧ Side bs u x := by
  induction bs generalizing u x y with
  | nil =>
    obtain ⟨rfl, rfl⟩ := hc
    simpa [Binary, Side, value, Bit] using hu
  | cons v bs ih =>
    obtain ⟨t, h1, h2, ht⟩ := hc
    have hp := mul_nonneg ((abs_nonneg _).trans h1) ((abs_nonneg _).trans h2)
    have hn := lower bs v t _ ht
    have he : (x-t)*(2^(bs.length+1)-1-x-t) = 0 := by linarith
    have ht' : y-(2^(bs.length+1)-1)*(x-t) ≤ t^2 := by linarith
    have step : (v = u ∧ x = t) ∨ (v = 1-u ∧ x = 2^(bs.length+1)-1-t) := by
      rcases mul_eq_zero.mp he with a|a
      · obtain ⟨p,q⟩ := abs_le.mp h1
        exact Or.inl ⟨by linarith, by linarith⟩
      · obtain ⟨p,q⟩ := abs_le.mp h2
        exact Or.inr ⟨by linarith, by linarith⟩
    have hv : Bit v := by
      rcases step with ⟨s,_⟩|⟨s,_⟩
      · rwa [s]
      · rcases hu with h|h <;> simp [Bit, s, h]
    obtain ⟨hb, hs⟩ := ih v t _ hv ht ht'
    refine ⟨⟨hv,hb⟩, ?_⟩
    simp only [Side, value, List.length_cons, pow_succ]
    simp only [pow_succ] at step
    rcases step with ⟨s, w⟩|⟨s, w⟩ <;> rcases hs with ⟨h,k⟩|⟨h,k⟩
    · exact Or.inl ⟨by linarith, by rw [h]; linarith⟩
    · exact Or.inr ⟨by linarith, by rw [h]; linarith⟩
    · exact Or.inr ⟨by linarith, by rw [h]; linarith⟩
    · exact Or.inl ⟨by linarith, by rw [h]; linarith⟩

theorem bounds (bs : List ℝ) (hb : Binary bs) :
    0 ≤ value bs ∧ value bs ≤ 2^bs.length-1 := by
  induction bs with
  | nil => simp [value]
  | cons v bs ih =>
    obtain ⟨hv,h⟩ := hb
    obtain ⟨h0,h1⟩ := ih h
    rcases hv with h|h <;>
      simp only [value, h, List.length_cons, pow_succ] <;> constructor <;> linarith

theorem build (bs : List ℝ) (u x : ℝ) (hb : Binary bs) (hs : Side bs u x) :
    Chain bs u x (x^2) := by
  induction bs generalizing u x with
  | nil =>
    rcases hs with ⟨_, hx⟩|⟨_, hx⟩ <;> simp [Chain, hx, value]
  | cons v bs ih =>
    obtain ⟨hv,h⟩ := hb
    obtain ⟨h0,h1⟩ := bounds bs h
    let t := if v = 0 then value bs else 2^bs.length-1-value bs
    have ht : Side bs v t := by
      rcases hv with s|s <;> simp [Side, t, s]
    refine ⟨t, ?_, ?_, ?_⟩
    · rcases hs with ⟨rfl, hx⟩|⟨rfl, hx⟩ <;> rcases hv with rfl|rfl <;>
        simp [t, hx, value, pow_succ, abs_le] <;> linarith
    · rcases hs with ⟨rfl, hx⟩|⟨rfl, hx⟩ <;> rcases hv with rfl|rfl <;>
        simp [t, hx, value, pow_succ, abs_le] <;> linarith
    · have hsquare : x^2-(2^(bs.length+1)-1)*(x-t) = t^2 := by
        rcases hs with ⟨_, hx⟩|⟨_, hx⟩ <;> rcases hv with rfl|rfl <;>
          simp [t, hx, value, pow_succ] <;> ring
      rw [hsquare]
      exact ih v t h ht

/-- At an upper bound on the square, the purely linear system pins every bit. -/
theorem readout (bs : List ℝ) (x y : ℝ) (h : y ≤ x^2) :
    Chain bs 0 x y ↔ Binary bs ∧ x = value bs ∧ y = x^2 := by
  constructor
  · intro hc
    obtain ⟨hb, hs⟩ := force bs 0 x y (Or.inl rfl) hc h
    exact ⟨hb, by simpa [Side] using hs, le_antisymm h (lower bs 0 x y hc)⟩
  · rintro ⟨hb, hx, rfl⟩
    exact build bs 0 x hb (Or.inl ⟨rfl, hx⟩)

theorem products (x H p n a b : ℝ) (hp : Bit p) (hn : Bit n)
    (hp0 : a ≤ x) (hp1 : a ≤ H*p) (hn0 : 0 ≤ b) (hn1 : x-H*(1-n) ≤ b) :
    a-b ≤ x*(p-n) := by
  rcases hp with rfl|rfl <;> rcases hn with rfl|rfl <;> linarith

theorem total {I : Type*} [Fintype I] (x : ℝ) (w c z : I → ℝ)
    (hw : ∀ i, 0 ≤ w i) (hx : x = ∑ i, w i * c i)
    (hz : ∀ i, z i ≤ x*c i) :
    ∑ i, w i * z i ≤ x^2 := by
  calc
    _ ≤ ∑ i, w i * (x*c i) :=
      Finset.sum_le_sum (fun i _ => mul_le_mul_of_nonneg_left (hz i) (hw i))
    _ = x^2 := by
      simp_rw [mul_left_comm _ x, ← Finset.mul_sum]
      rw [← hx, sq]

#print axioms lower
#print axioms force
#print axioms bounds
#print axioms build
#print axioms readout
#print axioms products
#print axioms total
end SharedSquare
